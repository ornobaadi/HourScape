"""
Check a rendered scene folder against the delivery contract and make a
contact sheet for review (needs Pillow: pip install pillow).

    python tools/blender/check_assets.py assets/scenes/paris --sheet out/paris_sheet.png

Contract (docs/design.md, "Art style guide"):
  - dawn/day/dusk/night .webp, 1440x1800, RGBA with a transparent background
  - <= 400 KB each
  - the art doesn't touch the top or the sides of the frame

The sheet shows each key composited over the app's sky for that key, a black
silhouette (is it recognisable?) and a 120 px thumbnail (widget size).
Exit code 1 if a hard rule fails (missing file, wrong size, no alpha).
"""
import argparse
import os
import sys

from PIL import Image, ImageDraw

KEYS = ["dawn", "day", "dusk", "night"]
SIZE = (1440, 1800)   # 2x: decoded at screen width on device
MAX_KB = 400
# sky top/bottom per key, matching lib/engine/scene_look.dart at the key's elevation
SKY = {
    "dawn": ("#7393CB", "#FDC79C"),
    "day": ("#5C9CEB", "#CFE4F8"),
    "dusk": ("#7393CB", "#FDC79C"),
    "night": ("#0B1030", "#1C2550"),
}


def gradient(size, top, bottom):
    w, h = size
    t, b = Image.new("RGB", (1, 1), top).getpixel((0, 0)), Image.new("RGB", (1, 1), bottom).getpixel((0, 0))
    img = Image.new("RGB", size)
    d = ImageDraw.Draw(img)
    for y in range(h):
        k = y / (h - 1)
        d.line([(0, y), (w, y)], fill=tuple(round(t[i] + (b[i] - t[i]) * k) for i in range(3)))
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--sheet")
    ap.add_argument("--ext", default="webp")
    args = ap.parse_args()

    errors, warnings, layers = [], [], {}
    for k in KEYS:
        p = os.path.join(args.folder, f"{k}.{args.ext}")
        if not os.path.exists(p):
            errors.append(f"{k}: missing {p}")
            continue
        im = Image.open(p)
        kb = os.path.getsize(p) / 1024
        if im.size != SIZE:
            errors.append(f"{k}: size {im.size}, want {SIZE}")
        if im.mode != "RGBA":
            errors.append(f"{k}: mode {im.mode}, want RGBA")
            continue
        a = im.getchannel("A")
        if a.getextrema()[0] > 0:
            errors.append(f"{k}: no transparent pixels")
        bbox = a.point(lambda v: 255 if v > 8 else 0).getbbox()
        if bbox:
            l, t, r, _ = bbox
            if t < SIZE[1] * 0.02:
                warnings.append(f"{k}: art touches the top (y={t})")
            if l < 2 or r > SIZE[0] - 2:
                warnings.append(f"{k}: art touches a side (x={l}..{r})")
        if kb > MAX_KB:
            warnings.append(f"{k}: {kb:.0f} KB > {MAX_KB} KB")
        print(f"  {k:5s} {im.size[0]}x{im.size[1]} {im.mode} {kb:5.1f} KB bbox={bbox}")
        layers[k] = im

    if args.sheet and layers:
        cell = (360, 450)
        sheet = Image.new("RGB", (cell[0] * 5 + 20, cell[1] + 40), "#20242C")
        d = ImageDraw.Draw(sheet)
        for i, k in enumerate(KEYS):
            if k not in layers:
                continue
            bg = gradient(SIZE, *SKY[k])
            bg.paste(layers[k], (0, 0), layers[k])
            sheet.paste(bg.resize(cell, Image.LANCZOS), (i * cell[0], 30))
            d.text((i * cell[0] + 8, 8), k, fill="#FFFFFF")
        ref = layers.get("day") or next(iter(layers.values()))
        sil = Image.new("RGB", SIZE, "#FFFFFF")
        sil.paste(Image.new("RGB", SIZE, "#000000"), (0, 0), ref.getchannel("A"))
        sheet.paste(sil.resize(cell, Image.LANCZOS), (4 * cell[0] + 20, 30))
        d.text((4 * cell[0] + 28, 8), "silhouette / 120px", fill="#FFFFFF")
        bg = gradient(SIZE, *SKY["day"])
        bg.paste(ref, (0, 0), ref)
        thumb = bg.resize((120, 150), Image.LANCZOS)
        sheet.paste(thumb, (5 * cell[0] + 20 - 128, cell[1] + 30 - 158))
        os.makedirs(os.path.dirname(os.path.abspath(args.sheet)), exist_ok=True)
        sheet.save(args.sheet)
        print(f"  sheet -> {args.sheet}")

    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    total = sum(os.path.getsize(os.path.join(args.folder, f"{k}.{args.ext}")) for k in layers) / 1024
    print(f"  total {total:.0f} KB")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
