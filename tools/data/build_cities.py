"""
Build assets/catalog/cities.json from GeoNames (CC BY 4.0 — credit GeoNames
in the app's About screen).

Get the GeoNames files first (into tools/data/geonames/):
    python tools/data/fetch_geonames.py

Then, for the full catalogue (PRD F2, task P1-04):
    python tools/data/build_cities.py --min-pop 15000 --merge assets/catalog/cities.json --out assets/catalog/cities.json

--merge keeps every place already in the given catalogue: the same place in
GeoNames (same country, within 25 km) takes the old id and display name, so
saved places and scene links (keyed by id) never break; places GeoNames
lacks are kept as they are.

Output format v2 (compact, ~31k places at 15k+): countries, time zones and
regions are stored once and referenced by index.
    {"v": 2, "countries": {"BD": "Bangladesh", ...}, "tz": [...], "admin": [...],
     "cities": [[id, name, cc, lat, lon, tzIndex, pop, adminIndex or -1], ...]}
lib/data/cities/catalog_format.dart reads it (and the older list format).
"""
import math
import argparse
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "geonames")


def slug(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def load_countries():
    names = {}
    with open(os.path.join(SRC, "countryInfo.txt"), encoding="utf-8") as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            p = line.rstrip("\n").split("\t")
            names[p[0]] = p[4]
    return names


def load_admin1():
    names = {}
    with open(os.path.join(SRC, "admin1CodesASCII.txt"), encoding="utf-8") as f:
        for line in f:
            p = line.rstrip("\n").split("\t")
            names[p[0]] = p[1]
    return names


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-pop", type=int, default=100_000)
    ap.add_argument("--merge", help="existing catalogue whose ids and names to keep")
    ap.add_argument("--out", help="write UTF-8 JSON here (use this on Windows; shell redirection may not be UTF-8)")
    args = ap.parse_args()

    countries, admin1 = load_countries(), load_admin1()
    out, seen = [], set()
    with open(os.path.join(SRC, "cities15000.txt"), encoding="utf-8") as f:
        for line in f:
            p = line.rstrip("\n").split("\t")
            pop = int(p[14] or 0)
            # PPLX = city sections/neighbourhoods; skip them
            if pop < args.min_pop or p[7] == "PPLX":
                continue
            cc, name = p[8], p[1]
            cid = f"{slug(name)}-{cc.lower()}"
            if cid in seen:  # same name twice in a country: add admin region
                cid = f"{slug(name)}-{slug(admin1.get(f'{cc}.{p[10]}', p[10]))}-{cc.lower()}"
            if cid in seen:
                cid = f"{cid}-{p[0]}"
            seen.add(cid)
            row = {
                "id": cid,
                "name": name,
                "country": countries.get(cc, cc),
                "cc": cc,
                "lat": round(float(p[4]), 4),
                "lon": round(float(p[5]), 4),
                "tz": p[17],
                "pop": pop,
            }
            adm = admin1.get(f"{cc}.{p[10]}")
            if adm:
                row["admin"] = adm
            out.append(row)
    if args.merge:
        out = merge(out, read_catalog(args.merge))
    out.sort(key=lambda r: -r["pop"])
    data = json.dumps(compact(out), ensure_ascii=False, separators=(",", ":"))
    if args.out:
        with open(args.out, "w", encoding="utf-8", newline="\n") as f:
            f.write(data)
    else:
        sys.stdout.write(data)
    print(f"{len(out)} cities, {len(data.encode()) / 1e6:.2f} MB", file=sys.stderr)


def read_catalog(path):
    """Rows from a v1 (list of objects) or v2 (compact) catalogue."""
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, list):
        return data
    rows = []
    for c in data["cities"]:
        row = {"id": c[0], "name": c[1], "cc": c[2], "country": data["countries"].get(c[2], c[2]),
               "lat": c[3], "lon": c[4], "tz": data["tz"][c[5]], "pop": c[6]}
        if c[7] >= 0:
            row["admin"] = data["admin"][c[7]]
        rows.append(row)
    return rows


def _km(a, b):
    return math.hypot(a["lat"] - b["lat"], (a["lon"] - b["lon"]) * math.cos(math.radians(a["lat"]))) * 111


def merge(rows, old):
    """Keeps every place of `old`: the same place in `rows` (same country,
    within 25 km, most populous) takes the old id and display name; places
    missing from `rows` are kept unchanged."""
    by_id = {r["id"]: r for r in rows}
    kept = set()
    for o in old:
        hit = by_id.get(o["id"])
        if hit is None:
            near = [r for r in by_id.values() if r["cc"] == o["cc"] and r["id"] not in kept and _km(r, o) < 25]
            hit = max(near, key=lambda r: r["pop"], default=None)
            if hit is not None:
                del by_id[hit["id"]]
                hit["id"] = o["id"]
                by_id[o["id"]] = hit
        if hit is None:
            by_id[o["id"]] = dict(o)
        else:
            hit["name"] = o["name"]  # hand-curated display names win
        kept.add(o["id"])
    return list(by_id.values())


def compact(rows):
    countries = {r["cc"]: r["country"] for r in rows}
    tzs = sorted({r["tz"] for r in rows})
    admins = sorted({r["admin"] for r in rows if r.get("admin")})
    ti = {t: i for i, t in enumerate(tzs)}
    ai = {a: i for i, a in enumerate(admins)}
    return {
        "v": 2,
        "countries": dict(sorted(countries.items())),
        "tz": tzs,
        "admin": admins,
        "cities": [
            [r["id"], r["name"], r["cc"], round(r["lat"], 3), round(r["lon"], 3), ti[r["tz"]], r["pop"],
             ai[r["admin"]] if r.get("admin") else -1]
            for r in rows
        ],
    }


if __name__ == "__main__":
    main()
