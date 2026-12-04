"""
HourScape app icon, drawn from code (like the scenes): the "Clock island".

A diorama tile shaped like a clock dial, at dusk, with five real landmarks
standing on its rim: Shaheed Minar (Dhaka), the Taj Mahal (Agra), the Eiffel
Tower (Paris), the Elizabeth Tower / Big Ben (London) and the Sydney Opera
House. Chosen by the user from the 4 Dec 2026 review (concept "Clock island").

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
def background():
    img = gradient([(0, "#1B2154"), (0.55, "#5B4C8C"), (1, "#F2A27C")])
    glow = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([30 * SS, 40 * SS, 78 * SS, 88 * SS], fill=hexc("#FFC878", 90))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(10 * SS)))
    d = ImageDraw.Draw(img)
    for x, y, r in [(30, 26, .5), (40, 18, .4), (74, 20, .5), (82, 30, .4), (24, 38, .35), (62, 14, .35), (88, 44, .3)]:
        d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=hexc("#FFFFFF", 220))
    # crescent moon, upper left
    d.ellipse([22 * SS, 22 * SS, 30 * SS, 30 * SS], fill=hexc("#F4F1E4"))
    d.ellipse([24.4 * SS, 20.6 * SS, 32.4 * SS, 28.6 * SS], fill=(0, 0, 0, 0))
    return img


def background_fixed():
    """The crescent above punches a hole; repaint it with the sky."""
    sky = gradient([(0, "#1B2154"), (0.55, "#5B4C8C"), (1, "#F2A27C")])
    bg = background()
    sky.alpha_composite(bg)
    return sky


# --------------------------------------------------------------- foreground
CX, CY, RX, RY, THICK = 54.0, 69.0, 24.0, 11.0, 4.5


def rim(a_deg):
    a = math.radians(a_deg)
    return CX + RX * math.cos(a), CY - RY * math.sin(a)


def island(d):
    # side (soil), grass lip, dial face
    d.ellipse([(CX - RX) * SS, (CY - RY + THICK) * SS, (CX + RX) * SS, (CY + RY + THICK) * SS], fill=hexc("#7A4A2E"))
    d.rectangle([(CX - RX) * SS, CY * SS, (CX + RX) * SS, (CY + THICK) * SS], fill=hexc("#7A4A2E"))
    d.ellipse([(CX - RX) * SS, (CY - RY + 1.4) * SS, (CX + RX) * SS, (CY + RY + 1.4) * SS], fill=hexc("#5E9A4C"))
    d.ellipse([(CX - RX) * SS, (CY - RY) * SS, (CX + RX) * SS, (CY + RY) * SS], fill=hexc("#F6F1E6"))
    d.ellipse([(CX - RX * .88) * SS, (CY - RY * .88) * SS, (CX + RX * .88) * SS, (CY + RY * .88) * SS],
              outline=hexc("#D8CCB4"), width=int(.5 * SS))
    for k in range(12):  # hour marks
        a = math.radians(k * 30)
        x0, y0 = CX + RX * .78 * math.sin(a), CY - RY * .78 * math.cos(a)
        x1, y1 = CX + RX * .66 * math.sin(a), CY - RY * .66 * math.cos(a)
        d.line([x0 * SS, y0 * SS, x1 * SS, y1 * SS], fill=hexc("#3A3328"), width=int((.9 if k % 3 == 0 else .5) * SS))


def hands(d):
    def hand(angle_deg, length, width):
        a = math.radians(angle_deg)
        x, y = CX + RX * length * math.sin(a), CY - RY * length * math.cos(a)
        d.line([CX * SS, CY * SS, x * SS, y * SS], fill=hexc("#1B1D22"), width=int(width * SS))
    hand(300, .42, 1.3)   # hour hand at ten
    hand(60, .62, .9)     # minute hand at ten past
    d.ellipse([(CX - 1.1) * SS, (CY - 1.1) * SS, (CX + 1.1) * SS, (CY + 1.1) * SS], fill=hexc("#C4161C"))


def shaheed_minar(d, x, y):
    """Central Shaheed Minar, Dhaka: a red sun behind a tall frame whose top
    bows forward, flanked by two pairs of shorter frames on a stepped base."""
    white, steel = hexc("#F4F1E8"), hexc("#A7ADB8")
    d.ellipse([(x - 3.3) * SS, (y - 12.0) * SS, (x + 3.3) * SS, (y - 5.4) * SS], fill=hexc("#D8262C"))
    d.rectangle([(x - 5.6) * SS, (y - .9) * SS, (x + 5.6) * SS, y * SS], fill=hexc("#DDD6C6"))

    def frame(cx, h, w, lean=0.0):
        base = y - .9
        for sx in (-1, 1):
            d.polygon(P([(cx + sx * w / 2 - .34, base), (cx + sx * w / 2 + .34, base),
                         (cx + sx * w / 2 + .34 + lean, base - h), (cx + sx * w / 2 - .34 + lean, base - h)]), fill=white)
        if lean:
            d.rectangle([(cx - w / 2 - .34 + lean) * SS, (base - h - .5) * SS, (cx + w / 2 + .34 + lean) * SS,
                         (base - h + .1) * SS], fill=white)
        for k in range(1, 4):
            bx = cx - w / 2 + w * k / 4
            d.line([bx * SS, base * SS, (bx + lean) * SS, (base - h) * SS], fill=steel, width=max(1, int(.12 * SS)))
    frame(x, 9.0, 3.2)
    # the bowed head of the mother column
    for sx in (-1, 1):  # the head leans forward: posts tilt, a beam across the top
        px = x + sx * 1.6
        d.polygon(P([(px - .34, y - 9.9), (px + .34, y - 9.9), (px + .34 - 1.0, y - 13.4), (px - .34 - 1.0, y - 13.4)]),
                  fill=white)
    d.rectangle([(x - 2.94) * SS, (y - 13.9) * SS, (x + .94) * SS, (y - 13.2) * SS], fill=white)
    for k in (-.8, 0, .8):
        d.line([(x + k) * SS, (y - 9.9) * SS, (x + k - 1.0) * SS, (y - 13.3) * SS], fill=steel,
               width=max(1, int(.12 * SS)))
    for sx in (-1, 1):
        frame(x + sx * 3.9, 6.2, 1.7, lean=sx * .5)


def taj_mahal(d, x, y):
    """Taj Mahal: plinth, iwan facade, drum and onion dome with finial,
    two of the four minarets and the side chhatris."""
    marble, shade, dark = hexc("#F7F3EA"), hexc("#D9D0BE"), hexc("#B9AE98")
    d.rectangle([(x - 8) * SS, (y - 1.5) * SS, (x + 8) * SS, y * SS], fill=shade)
    for sx in (-1, 1):  # minarets
        mx = x + sx * 7.1
        d.polygon(P([(mx - .55, y - 1.5), (mx + .55, y - 1.5), (mx + .4, y - 12), (mx - .4, y - 12)]), fill=marble)
        for t in (5, 8.5):
            d.rectangle([(mx - .75) * SS, (y - 1.5 - t) * SS, (mx + .75) * SS, (y - 1.5 - t + .4) * SS], fill=shade)
        d.ellipse([(mx - .75) * SS, (y - 13.2) * SS, (mx + .75) * SS, (y - 11.7) * SS], fill=marble)
    d.rectangle([(x - 4.6) * SS, (y - 7.8) * SS, (x + 4.6) * SS, (y - 1.5) * SS], fill=marble)
    d.rectangle([(x + 1.6) * SS, (y - 7.8) * SS, (x + 4.6) * SS, (y - 1.5) * SS], fill=shade)
    # central iwan: pointed arch
    d.polygon(P([(x - 1.5, y - 1.5), (x - 1.5, y - 5), (x, y - 6.6), (x + 1.5, y - 5), (x + 1.5, y - 1.5)]), fill=dark)
    for sx in (-1, 1):  # chhatris
        d.rectangle([(x + sx * 3.4 - .7) * SS, (y - 8.8) * SS, (x + sx * 3.4 + .7) * SS, (y - 7.8) * SS], fill=marble)
        d.ellipse([(x + sx * 3.4 - .9) * SS, (y - 10.2) * SS, (x + sx * 3.4 + .9) * SS, (y - 8.4) * SS], fill=marble)
    d.rectangle([(x - 2.2) * SS, (y - 9.2) * SS, (x + 2.2) * SS, (y - 7.8) * SS], fill=marble)  # drum
    # onion dome: swells past the drum, then narrows to the finial
    prof = [(2.2, 0), (3.0, 1.0), (3.25, 2.2), (3.0, 3.5), (2.2, 4.6), (1.1, 5.6), (.35, 6.2), (0, 6.4)]
    pts = [(x - r, y - 9.2 - h) for r, h in prof] + [(x + r, y - 9.2 - h) for r, h in reversed(prof)]
    d.polygon(P(pts), fill=marble)
    d.polygon(P([(x, y - 9.2 - h) for r, h in prof[:1]] + [(x + r, y - 9.2 - h) for r, h in prof]), fill=shade)
    d.line([x * SS, (y - 15.6) * SS, x * SS, (y - 17.2) * SS], fill=hexc("#D7A93B"), width=int(.35 * SS))


def eiffel(d, x, y, h=37.0):
    """Eiffel Tower: four splayed legs meeting under the first platform, the
    great arch between them, two platforms, the taper to the top."""
    bronze, dark = hexc("#B8783F"), hexc("#7A4A24")

    def half(z):  # half-width of the tower at height z (0..1), the famous curve
        return .28 + 5.9 * (1 - z) ** 2.6

    left = [(x - half(z), y - z * h) for z in [i / 20 for i in range(21)]]
    right = [(x + half(z), y - z * h) for z in [i / 20 for i in range(20, -1, -1)]]
    d.polygon(P(left + right), fill=bronze)
    d.polygon(P([(x, y - h)] + [(x + half(z), y - z * h) for z in [i / 20 for i in range(20, -1, -1)]] + [(x, y)]),
              fill=hexc("#9C6232"))
    # the arch: erase the sky-shaped opening between the legs
    arch = [(x - 3.1, y)] + [(x - 3.1 * math.cos(math.pi * k / 12), y - 4.8 * math.sin(math.pi * k / 12))
                             for k in range(13)] + [(x + 3.1, y)]
    d.polygon(P(arch), fill=(0, 0, 0, 0))
    for z, w in ((.17, 1.25), (.43, 1.15), (.8, 1.0)):
        hw = half(z) * w + .5
        d.rectangle([(x - hw) * SS, (y - z * h - .45) * SS, (x + hw) * SS, (y - z * h + .45) * SS], fill=dark)
    d.line([x * SS, (y - h) * SS, x * SS, (y - h - 1.4) * SS], fill=dark, width=int(.35 * SS))


def big_ben(d, x, y, h=33.0):
    """Elizabeth Tower (Big Ben): sand-coloured shaft, clock stage with a
    white dial, belfry, and the slate-and-gilt spire with corner pinnacles."""
    stone, shade, slate, gilt = hexc("#E2C48A"), hexc("#C3A46B"), hexc("#4A4F5E"), hexc("#D7A93B")
    w = 4.4
    d.rectangle([(x - w / 2) * SS, (y - h * .64) * SS, (x + w / 2) * SS, y * SS], fill=stone)
    d.rectangle([x * SS + .7 * SS, (y - h * .64) * SS, (x + w / 2) * SS, y * SS], fill=shade)
    for k in range(1, 7):  # stone courses / windows
        d.rectangle([(x - 1.2) * SS, (y - k * h * .09 - .9) * SS, (x - .4) * SS, (y - k * h * .09) * SS], fill=shade)
    top = y - h * .64
    d.rectangle([(x - w / 2 - .5) * SS, (top - 5.6) * SS, (x + w / 2 + .5) * SS, top * SS], fill=stone)
    d.ellipse([(x - 1.9) * SS, (top - 4.8) * SS, (x + 1.9) * SS, (top - 1.0) * SS], fill=hexc("#FFF8E6"))
    d.ellipse([(x - 1.9) * SS, (top - 4.8) * SS, (x + 1.9) * SS, (top - 1.0) * SS], outline=gilt, width=int(.3 * SS))
    d.line([x * SS, (top - 2.9) * SS, x * SS, (top - 4.2) * SS], fill=hexc("#1B1D22"), width=int(.25 * SS))
    d.line([x * SS, (top - 2.9) * SS, (x + 1.0) * SS, (top - 2.6) * SS], fill=hexc("#1B1D22"), width=int(.25 * SS))
    d.rectangle([(x - w / 2) * SS, (top - 8.0) * SS, (x + w / 2) * SS, (top - 5.6) * SS], fill=shade)  # belfry
    for k in range(3):
        d.rectangle([(x - 1.6 + k * 1.2) * SS, (top - 7.6) * SS, (x - 1.0 + k * 1.2) * SS, (top - 6.0) * SS],
                    fill=hexc("#6A5A40"))
    d.polygon(P([(x - w / 2 - .2, top - 8.0), (x + w / 2 + .2, top - 8.0), (x, top - h * .36 - 8.0)]), fill=slate)
    for sx in (-1, 1):
        d.polygon(P([(x + sx * (w / 2) - .4, top - 8.0), (x + sx * (w / 2) + .4, top - 8.0),
                     (x + sx * (w / 2), top - 10.6)]), fill=gilt)
    d.line([x * SS, (top - h * .36 - 8.0) * SS, x * SS, (top - h * .36 - 9.4) * SS], fill=gilt, width=int(.3 * SS))


def opera_house(d, x, y):
    """Sydney Opera House: stepped podium and the interlocking white shells,
    the tallest at the harbour end."""
    white, shade = hexc("#FBFAF6"), hexc("#D9DCE2")
    d.rectangle([(x - 7.5) * SS, (y - 1.4) * SS, (x + 7.5) * SS, y * SS], fill=hexc("#C99F72"))

    def shell(cx, w, h, lean):
        pts = [(cx - w / 2, y - 1.4)]
        for k in range(1, 12):
            t = k / 12
            pts.append((cx - w / 2 + w * t * .55 + lean * t, y - 1.4 - h * math.sin(t * math.pi / 2)))
        pts += [(cx + lean + w * .05, y - 1.4 - h), (cx + w / 2, y - 1.4)]
        d.polygon(P(pts), fill=white)
        d.line([(cx + lean * .6) * SS, (y - 1.4 - h * .92) * SS, (cx + w * .32) * SS, (y - 1.4) * SS],
               fill=shade, width=int(.3 * SS))
    for cx, w, h, lean in [(x + 4.6, 4.4, 4.0, -1.2), (x + 1.4, 5.2, 5.8, -1.6), (x - 2.4, 5.8, 7.6, -2.0)]:
        shell(cx, w, h, lean)


def foreground():
    img = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    island(d)
    hands(d)
    # back rim, left to right; painted far to near so nearer ones overlap
    order = [("minar", 124), ("eiffel", 86), ("bigben", 44), ("taj", 162), ("opera", 10)]
    for name, a in order:
        x, y = rim(a)
        y += 1.2  # stand on the face, just inside the rim
        {"eiffel": lambda: eiffel(d, x, y), "taj": lambda: taj_mahal(d, x, y), "bigben": lambda: big_ben(d, x, y),
         "minar": lambda: shaheed_minar(d, x, y), "opera": lambda: opera_house(d, x, y)}[name]()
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
