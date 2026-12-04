"""
HourScape app icon, drawn from code (like the scenes): "Skybridge H".

Two towers joined by a skybridge make the H of HourScape, with the sun at
the right tower's top-right corner, against a real clear-day sky (deep blue
overhead, hazy at the horizon). Chosen by the user on 4 Dec 2026 (it
replaced the "Clock island" from the same day; see git history).

    python tools/icon/make_icon.py            # writes everything below
    python tools/icon/make_icon.py --preview out.png

Writes (into platform/android/res, then run scripts/install_widget.py):
  mipmap-*/ic_launcher_background.png, ic_launcher_foreground.png,
  ic_launcher_monochrome.png  (adaptive layers, 108 dp)
  mipmap-*/ic_launcher.png, ic_launcher_round.png  (legacy, 48 dp)
  mipmap-anydpi-v26/ic_launcher.xml, ic_launcher_round.xml
and docs/store/icon-512.png for the Play listing.

Geometry is in adaptive-icon units: a 108 x 108 canvas whose central circle
of radius 33 is always visible. Everything is drawn at 16x and downsampled.
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RES = os.path.join(ROOT, "platform", "android", "res")
SS = 16                      # supersampling: units -> pixels at master size
N = 108 * SS                 # master size in pixels
DENS = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}


def hexc(h, a=255):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)


def P(pts):
    return [(x * SS, y * SS) for x, y in pts]


def gradient(stops):
    """Vertical gradient over the master canvas. stops: [(t, '#hex'), ...]."""
    col = Image.new("RGBA", (1, N))
    px = col.load()
    for y in range(N):
        t = y / (N - 1)
        for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
            if t0 <= t <= t1:
                k = (t - t0) / (t1 - t0)
                a, b = hexc(c0), hexc(c1)
                px[0, y] = tuple(round(a[i] + (b[i] - a[i]) * k) for i in range(4))
                break
    return col.resize((N, N))


# --------------------------------------------------------------- background
# A clear midday sky as it really looks: deep blue overhead fading to a
# hazy pale blue at the horizon (no artificial colour shifts).
SKY = [(0, "#2F6DB5"), (0.55, "#5C97D3"), (1, "#B9D7EE")]


def background_fixed():
    return gradient(SKY)


# --------------------------------------------------------------- foreground
WALL, WALL_SHADE, GLASS, GLASS_DARK = "#F5F3EE", "#D3DAE3", "#7FA6CF", "#5E86B3"
# Kept inside the always-visible circle (centre 54, radius 33) so round and
# squircle launchers both show the sun whole.
# A small, whole building standing on its base, with open sky around it.
LT = (36.0, 45.0)          # left tower x range
RT = (57.0, 66.0)          # right tower x range
TOP_L, TOP_R = 42.0, 38.5  # roof lines (the right tower is a little taller)
FOOT = 75.0                # where the towers stand
BRIDGE = (55.0, 60.0)      # skybridge y range


def tower(d, x0, x1, top):
    """A slab tower: lit face, a shaded right return, ribbon windows."""
    shade_w = 2.0
    d.rectangle([x0 * SS, top * SS, x1 * SS, FOOT * SS], fill=hexc(WALL))
    d.rectangle([(x1 - shade_w) * SS, top * SS, x1 * SS, FOOT * SS], fill=hexc(WALL_SHADE))
    d.rectangle([(x0 - .5) * SS, (top - 1.2) * SS, (x1 + .5) * SS, top * SS], fill=hexc(WALL))  # parapet
    d.rectangle([(x1 - shade_w + .2) * SS, (top - 1.2) * SS, (x1 + .5) * SS, top * SS], fill=hexc(WALL_SHADE))
    y = top + 2.2
    while y < FOOT - 3.0:
        d.rectangle([(x0 + 1.3) * SS, y * SS, (x1 - shade_w - 1.0) * SS, (y + 1.2) * SS], fill=hexc(GLASS))
        d.rectangle([(x1 - shade_w + .4) * SS, y * SS, (x1 - .4) * SS, (y + 1.2) * SS], fill=hexc(GLASS_DARK))
        y += 2.8
    d.rectangle([(x0 + 2.6) * SS, (FOOT - 2.6) * SS, (x1 - shade_w - 2.4) * SS, FOOT * SS], fill=hexc(GLASS_DARK))


def foreground():
    img = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # the sun, peeking out at the right tower's top-right corner
    # the sun in the open sky to the top right of the building
    sx, sy, r = 71.0, 33.5, 6.0
    # soft glow: blur only the mask, so the edge fades to sky, not to grey
    mask = Image.new("L", (N, N), 0)
    ImageDraw.Draw(mask).ellipse([(sx - r * 1.9) * SS, (sy - r * 1.9) * SS, (sx + r * 1.9) * SS, (sy + r * 1.9) * SS],
                                 fill=120)
    halo = Image.new("RGBA", (N, N), hexc("#FFF4D6"))
    halo.putalpha(mask.filter(ImageFilter.GaussianBlur(4 * SS)))
    img.alpha_composite(halo)
    d.ellipse([(sx - r) * SS, (sy - r) * SS, (sx + r) * SS, (sy + r) * SS], fill=hexc("#FFD36E"))
    d.ellipse([(sx - r * .72) * SS, (sy - r * .72) * SS, (sx + r * .72) * SS, (sy + r * .72) * SS],
              fill=hexc("#FFE6A3"))
    # the plaza the towers stand on
    d.rounded_rectangle([31.0 * SS, FOOT * SS, 71.0 * SS, (FOOT + 2.4) * SS], radius=int(1.2 * SS),
                        fill=hexc(WALL_SHADE))
    tower(d, *LT, TOP_L)
    tower(d, *RT, TOP_R)
    # the skybridge between them: the H's crossbar
    b0, b1 = BRIDGE
    d.rectangle([LT[1] * SS, b0 * SS, RT[0] * SS, b1 * SS], fill=hexc(WALL))
    d.rectangle([LT[1] * SS, (b1 - 1.0) * SS, RT[0] * SS, b1 * SS], fill=hexc(WALL_SHADE))
    d.rectangle([(LT[1] + .9) * SS, (b0 + 1.2) * SS, (RT[0] - .9) * SS, (b1 - 1.9) * SS], fill=hexc(GLASS))
    for k in range(1, 4):
        x = LT[1] + (RT[0] - LT[1]) * k / 4
        d.rectangle([(x - .25) * SS, (b0 + 1.2) * SS, (x + .25) * SS, (b1 - 1.9) * SS], fill=hexc(WALL))
    # a few warm windows: someone is home
    for x, y in [(37.3, 49.0), (58.3, 66.0)]:
        d.rectangle([x * SS, y * SS, (x + 2.6) * SS, (y + 1.2) * SS], fill=hexc("#FFC878"))
    return img


def monochrome(fg):
    alpha = fg.getchannel("A")
    out = Image.new("RGBA", fg.size, (255, 255, 255, 0))
    out.putalpha(alpha)
    return out


def squircle_mask(size, rf=0.22):
    m = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, size * 4 - 1, size * 4 - 1], radius=int(size * 4 * rf), fill=255)
    return m.resize((size, size), Image.LANCZOS)


def legacy(bg, fg, round_=False):
    """48 dp legacy icon: the central 72 units of the adaptive canvas."""
    full = bg.copy()
    full.alpha_composite(fg)
    c = 18 * SS
    crop = full.crop((c, c, N - c, N - c))
    return crop, round_


def main():
    bg, fg = background_fixed(), foreground()
    mono = monochrome(fg)
    if "--preview" in sys.argv:
        out = sys.argv[sys.argv.index("--preview") + 1]
        full = bg.copy()
        full.alpha_composite(fg)
        prev = full.crop((18 * SS, 18 * SS, 90 * SS, 90 * SS)).resize((512, 512), Image.LANCZOS)
        m = squircle_mask(512, .3)
        tile = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
        tile.paste(prev, (0, 0), m)
        sheet = Image.new("RGBA", (512 * 3 + 80, 600), hexc("#22303A"))
        sheet.alpha_composite(tile, (20, 20))
        for i, s in enumerate((96, 48)):
            t = full.crop((18 * SS, 18 * SS, 90 * SS, 90 * SS)).resize((s, s), Image.LANCZOS)
            cm = Image.new("L", (s, s), 0)
            ImageDraw.Draw(cm).ellipse([0, 0, s - 1, s - 1], fill=255)
            sheet.paste(t, (580 + i * 140, 40), cm)
        mm = Image.new("RGBA", (N, N), hexc("#2E3A5C"))
        tint = Image.new("RGBA", (N, N), hexc("#C9D3FF"))
        mm.paste(tint, (0, 0), mono.getchannel("A"))
        mm = mm.crop((18 * SS, 18 * SS, 90 * SS, 90 * SS)).resize((256, 256), Image.LANCZOS)
        cm = Image.new("L", (256, 256), 0)
        ImageDraw.Draw(cm).ellipse([0, 0, 255, 255], fill=255)
        sheet.paste(mm, (580, 200), cm)
        sheet.convert("RGB").save(out)
        print("preview", out)
        return

    for dens, k in DENS.items():
        folder = os.path.join(RES, f"mipmap-{dens}")
        os.makedirs(folder, exist_ok=True)
        s = round(108 * k)
        for name, im in (("background", bg), ("foreground", fg), ("monochrome", mono)):
            im.resize((s, s), Image.LANCZOS).save(os.path.join(folder, f"ic_launcher_{name}.png"))
        ls = round(48 * k)
        full = bg.copy()
        full.alpha_composite(fg)
        crop = full.crop((18 * SS, 18 * SS, 90 * SS, 90 * SS)).resize((ls, ls), Image.LANCZOS)
        sq = Image.new("RGBA", (ls, ls), (0, 0, 0, 0))
        sq.paste(crop, (0, 0), squircle_mask(ls))
        sq.save(os.path.join(folder, "ic_launcher.png"))
        rd = Image.new("RGBA", (ls, ls), (0, 0, 0, 0))
        cm = Image.new("L", (ls * 4, ls * 4), 0)
        ImageDraw.Draw(cm).ellipse([0, 0, ls * 4 - 1, ls * 4 - 1], fill=255)
        rd.paste(crop, (0, 0), cm.resize((ls, ls), Image.LANCZOS))
        rd.save(os.path.join(folder, "ic_launcher_round.png"))
    any_ = os.path.join(RES, "mipmap-anydpi-v26")
    os.makedirs(any_, exist_ok=True)
    xml = """<?xml version="1.0" encoding="utf-8"?>
<!-- Generated by tools/icon/make_icon.py: do not edit. -->
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@mipmap/ic_launcher_background" />
    <foreground android:drawable="@mipmap/ic_launcher_foreground" />
    <monochrome android:drawable="@mipmap/ic_launcher_monochrome" />
</adaptive-icon>
"""
    for n in ("ic_launcher.xml", "ic_launcher_round.xml"):
        with open(os.path.join(any_, n), "w", encoding="utf-8", newline="\n") as f:
            f.write(xml)
    store = os.path.join(ROOT, "docs", "store")
    os.makedirs(store, exist_ok=True)
    full = bg.copy()
    full.alpha_composite(fg)
    full.crop((18 * SS, 18 * SS, 90 * SS, 90 * SS)).resize((512, 512), Image.LANCZOS).convert("RGB").save(
        os.path.join(store, "icon-512.png"))
    print("icon written to", RES, "and docs/store/icon-512.png")


if __name__ == "__main__":
    main()
