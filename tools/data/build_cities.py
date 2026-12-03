"""
Build assets/catalog/cities.json from GeoNames (CC BY 4.0 — credit GeoNames
in the app's About screen).

Get the GeoNames files first (into tools/data/geonames/):
    python tools/data/fetch_geonames.py

Then, for the full catalogue (PRD F2):
    python tools/data/build_cities.py --min-pop 15000 --out assets/catalog/cities.json

~4,500 cities at 100k+ is about 600 KB of JSON; at 15k+ it's ~25k cities
(~3.5 MB) — fine to ship gzipped, or move search to a SQLite asset later.
"""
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
    out.sort(key=lambda r: -r["pop"])
    if args.out:
        with open(args.out, "w", encoding="utf-8", newline="\n") as f:
            json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    else:
        json.dump(out, sys.stdout, ensure_ascii=False, separators=(",", ":"))
    print(f"{len(out)} cities", file=sys.stderr)


if __name__ == "__main__":
    main()
