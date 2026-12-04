"""
Small landmark icons for list rows: thumb_day.webp and thumb_night.webp in
each assets/scenes/<id>/ folder, cut from the rendered layers (never drawn
by hand). The landmark's opaque area is cropped, padded to a square and
scaled to SIZE px, keeping transparency so the row's sky shows through.

    python tools/blender/make_thumbs.py            # every scene
    python tools/blender/make_thumbs.py paris rome # some scenes

It also records each landmark's opaque bounds (0..1 of the layer, from the
day render) as "bounds" in assets/catalog/scenes.json, so the widgets can fit
the landmark itself rather than the padded render.

register_scene.py calls this for each scene it installs.
"""
import json
import os
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCENES = os.path.join(ROOT, "assets", "scenes")
SIZE = 192


CATALOG = os.path.join(ROOT, "assets", "catalog", "scenes.json")


def make(cid):
    """Writes the thumbnails; returns the day layer's bounds (0..1)."""
    folder = os.path.join(SCENES, cid)
    bounds = None
    for key in ("day", "night"):
        im = Image.open(os.path.join(folder, f"{key}.webp")).convert("RGBA")
        # Ignore faint glow and shadows when finding the landmark's bounds.
        box = im.getchannel("A").point(lambda a: 255 if a > 40 else 0).getbbox()
        if box and key == "day":
            bounds = [round(box[0] / im.width, 4), round(box[1] / im.height, 4),
                      round(box[2] / im.width, 4), round(box[3] / im.height, 4)]
        if box:
            im = im.crop(box)
        side = int(max(im.size) * 1.04)
        sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
        sq.paste(im, ((side - im.width) // 2, (side - im.height) // 2))
        sq = sq.resize((SIZE, SIZE), Image.LANCZOS)
        sq.save(os.path.join(folder, f"thumb_{key}.webp"), "WEBP", quality=82, method=6)
    return bounds


def record_bounds(found):
    with open(CATALOG, encoding="utf-8") as f:
        cat = json.load(f)
    for entry in cat.get("landmarks", []) + cat.get("archetypes", []):
        if entry["path"] in found and found[entry["path"]]:
            entry["bounds"] = found[entry["path"]]
    with open(CATALOG, "w", encoding="utf-8", newline="\n") as f:
        json.dump(cat, f, indent=2, ensure_ascii=False)
        f.write("\n")


def main(ids):
    ids = ids or sorted(d for d in os.listdir(SCENES) if os.path.isdir(os.path.join(SCENES, d)))
    record_bounds({cid: make(cid) for cid in ids})
    print(f"thumbnails: {len(ids)} scenes")


if __name__ == "__main__":
    main(sys.argv[1:])
