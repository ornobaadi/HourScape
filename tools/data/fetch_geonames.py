"""
Downloads the three GeoNames files build_cities.py needs into
tools/data/geonames/ (about 3 MB; GeoNames data is CC BY 4.0).

    python tools/data/fetch_geonames.py
    python tools/data/build_cities.py --min-pop 15000 --out assets/catalog/cities.json

The second command writes ~25k places (~3.5 MB JSON, ~1 MB compressed in
the app). The app parses it off the UI thread and searches it in memory.
"""
import io
import os
import urllib.request
import zipfile

BASE = "https://download.geonames.org/export/dump/"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "geonames")


def get(name: str) -> bytes:
    print("downloading", BASE + name)
    req = urllib.request.Request(BASE + name, headers={"User-Agent": "hourscape-catalogue-builder"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def main():
    os.makedirs(OUT, exist_ok=True)
    with zipfile.ZipFile(io.BytesIO(get("cities15000.zip"))) as z:
        z.extract("cities15000.txt", OUT)
    for name in ("countryInfo.txt", "admin1CodesASCII.txt"):
        with open(os.path.join(OUT, name), "wb") as f:
            f.write(get(name))
    print("done:", OUT)


if __name__ == "__main__":
    main()
