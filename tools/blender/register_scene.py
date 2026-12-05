"""
Install rendered layers into the app: copies dawn/day/dusk/night.webp into
assets/scenes/<id>/, adds/updates the landmark in assets/catalog/scenes.json
and lists the folder in pubspec.yaml.

    python tools/blender/register_scene.py paris --src path/to/scene-paris
    python tools/blender/register_scene.py --all --src-root path/to/downloaded/artifacts

The title and place ids come from CITY["title"] and CITY["places"] in
tools/blender/cities/<id>.py (city files don't import bpy, so this runs in
plain Python). Run tools/blender/check_assets.py on --src first.
"""
import argparse
import importlib
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
KEYS = ["dawn", "day", "dusk", "night"]


def register(cid, src, remote=None):
    """remote: True = layers download on demand (only thumbnails bundled),
    False = bundled, None = keep the current setting (new landmarks: remote)."""
    cfg = importlib.import_module(f"cities.{cid}").CITY
    dst = os.path.join(ROOT, "assets", "scenes", cid)
    os.makedirs(dst, exist_ok=True)
    for k in KEYS:
        shutil.copyfile(os.path.join(src, f"{k}.webp"), os.path.join(dst, f"{k}.webp"))

    path = os.path.join(ROOT, "assets", "catalog", "scenes.json")
    with open(path, encoding="utf-8") as f:
        cat = json.load(f)
    entry = {
        "id": cid,
        "title": cfg["title"],
        "path": cid,
        "cities": cfg["places"],
        "files": {k: f"{k}.webp" for k in ["night", "dawn", "day", "dusk"]},
        "heightFraction": cfg.get("height_fraction", 0.72),
    }
    # The country this landmark stands in for (places there without a scene
    # of their own show it), usually set on the capital's scene.
    if cfg.get("national_of"):
        entry["nationalOf"] = cfg["national_of"]
    # Archetypes (P1-07) are matched by rules instead of listing places.
    section = "archetypes" if cfg.get("archetype") else "landmarks"
    # P1-08: landmarks download on demand unless bundled; archetypes always ship.
    prev = next((m for m in cat.get("landmarks", []) if m["id"] == cid), None)
    if remote is None:
        remote = prev.get("bundled", True) is False if prev else True
    remote = remote and section == "landmarks"
    if remote:
        entry["bundled"] = False
        # Re-rendered: phones that cached the old layers fetch these.
        if prev:
            entry["rev"] = prev.get("rev", 1) + 1
    if section == "archetypes":
        entry.pop("cities")
        entry["match"] = cfg["match"]
    for sec in ("landmarks", "archetypes"):
        cat[sec] = [m for m in cat.get(sec, []) if m["id"] != cid]
    cat[section] = sorted(cat[section] + [entry], key=lambda m: m["id"])
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(cat, f, ensure_ascii=False, indent=2)
        f.write("\n")

    pub = os.path.join(ROOT, "pubspec.yaml")
    with open(pub, encoding="utf-8") as f:
        lines = f.read().split("\n")
    # Remote scenes ship only their row thumbnails.
    want = ([f"    - assets/scenes/{cid}/thumb_day.webp", f"    - assets/scenes/{cid}/thumb_night.webp"]
            if remote else [f"    - assets/scenes/{cid}/"])
    lines = [l for l in lines if not l.startswith(f"    - assets/scenes/{cid}/")]
    last = max(i for i, l in enumerate(lines) if l.startswith("    - assets/"))
    lines[last + 1:last + 1] = want
    with open(pub, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    if remote:
        print(f"  {cid} downloads on demand: push a new scenes-vN tag and point remoteRoots at it (docs/HANDOFF.md)")
    import make_thumbs  # thumbnails + landmark bounds in scenes.json
    make_thumbs.record_bounds({cid: make_thumbs.make(cid)})
    print(f"registered {cid}: {cfg['title']} -> {', '.join(cfg['places']) or 'archetype'}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--src", help="folder with the four .webp files (single id)")
    ap.add_argument("--src-root", help="folder holding scene-<id>/ artifact folders")
    ap.add_argument("--all", action="store_true", help="every scene-<id> folder under --src-root")
    ap.add_argument("--bundle", action="store_true", help="ship the layers in the app (default for new landmarks: download)")
    a = ap.parse_args()
    ids = a.ids
    if a.all:
        ids = sorted(d[len("scene-"):] for d in os.listdir(a.src_root) if d.startswith("scene-"))
    for cid in ids:
        src = a.src or os.path.join(a.src_root, f"scene-{cid}")
        register(cid, src, remote=False if a.bundle else None)


if __name__ == "__main__":
    main()
