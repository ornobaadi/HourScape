"""
Small landmark icons for list rows: thumb_day.webp and thumb_night.webp in
each assets/scenes/<id>/ folder, cut from the rendered layers (never drawn
by hand). The landmark's opaque area is cropped, padded to a square and
scaled to SIZE px, keeping transparency so the row's sky shows through.

    python tools/blender/make_thumbs.py            # every scene
    python tools/blender/make_thumbs.py paris rome # some scenes

register_scene.py calls this for each scene it installs.
"""
import os
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCENES = os.path.join(ROOT, "assets", "scenes")
SIZE = 192


def make(cid):
    folder = os.path.join(SCENES, cid)
    for key in ("day", "night"):
        im = Image.open(os.path.join(folder, f"{key}.webp")).convert("RGBA")
        # Ignore faint glow and shadows when finding the landmark's bounds.
        box = im.getchannel("A").point(lambda a: 255 if a > 40 else 0).getbbox()
        if box:
            im = im.crop(box)
        side = int(max(im.size) * 1.04)
        sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
        sq.paste(im, ((side - im.width) // 2, (side - im.height) // 2))
        sq = sq.resize((SIZE, SIZE), Image.LANCZOS)
        sq.save(os.path.join(folder, f"thumb_{key}.webp"), "WEBP", quality=82, method=6)


def main(ids):
    ids = ids or sorted(d for d in os.listdir(SCENES) if os.path.isdir(os.path.join(SCENES, d)))
    for cid in ids:
        make(cid)
    print(f"thumbnails: {len(ids)} scenes")


if __name__ == "__main__":
    main(sys.argv[1:])
