"""Casablanca: Hassan II Mosque (1993), on a platform over the Atlantic.

Checked against a Wikipedia photo (5 Dec 2026), shapes and colours only:
a square minaret (published 210 m, among the tallest in the world) in
pale stone with panels of green zellige tilework and a small lantern
tower on top with a gilded finial of three spheres; a long low prayer
hall with green-tiled pitched roofs and Moorish arcades of horseshoe
arches; a vast marble esplanade in front; the ocean behind.
Minaret shortened (1 unit = 4 m for it, ~3 m for the rest) so it fits.
"""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "casablanca",
    "title": "Hassan II Mosque",
    "places": ["casablanca-ma"],
    "lat": 33.6086, "lon": -7.6328, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 104,
    "target": (2.5, 0, 17),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    stone = kit.mat("hassan_stone", "#E9E0CF", 0.7)
    green = kit.mat("hassan_green_tile", "#2E7D5B", 0.45)
    zellige = kit.mat("hassan_zellige", "#3F8F77", 0.5)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    ocean = kit.mat("atlantic", "#3E6F93", 0.1)
    kit.box("ocean", (0, 20.0, 0.07), (52, 12, 0.06), ocean, base=True)
    kit.box("esplanade", (0, -6, 0), (52, 24, 0.12), kit.mat("hassan_esplanade", "#DCD3C2"), base=True)
    for x in range(-20, 21, 5):  # marble paving lines
        kit.box("paving", (x, -6, 0.12), (0.15, 24, 0.02), M.stone, base=True)

    hall(kit, 2.0, 8.0, stone, green, zellige)
    minaret(kit, -14.0, 7.0, stone, green, zellige)
    wash(kit, (-14.0, 7.0, 0.0), 30.0, 4.0, energy=0.35)
    for x in (-6, 6, 16):
        kit.cyl("fountain", (x, -10.0, 0.3), 1.6, 0.6, stone, 16)
        kit.cyl("fountain_water", (x, -10.0, 0.62), 1.3, 0.05, M.water, 16)
    for x in (-22, -18, 20, 23):
        kit.palm(x, -15.0, 0.8)
    lamps(kit, ((-14, -16.5), (0, -16.5), (14, -16.5)))
    traffic(kit, [(-14, 0, "#C8322A", "taxi"), (0, 1, "#E8E4DA"), (14, 0, "#3D6E9E", "bus")])


def hall(kit, x, y, stone, green, zellige):
    e = kit.empty("PrayerHall", (x, y, 0.12))
    W, D, H = 30.0, 14.0, 6.0
    kit.box("hall", (0, 0, 0), (W, D, H), stone, e, base=True)
    kit.box("zellige_band", (0, -D / 2 - 0.02, H - 1.2), (W, 0.06, 0.6), zellige, e, base=True)
    for k in range(12):  # horseshoe arcade along the front
        bx = -W / 2 + 1.3 + k * (W - 2.6) / 11
        kit.opening("arch", (bx, -D / 2 + 0.3, 0.2), 1.6, 3.8, 0.38, kit.M.dark, e, pointed=False)
    # green-tiled hipped roofs: the long hall and a raised central section
    kit.prism("roof", [(-W / 2 - 0.4, -D / 2 - 0.4), (W / 2 + 0.4, -D / 2 - 0.4), (W / 2 + 0.4, D / 2 + 0.4),
                       (-W / 2 - 0.4, D / 2 + 0.4)], 2.4, green, z=H, parent=e, top_scale=0.55)
    kit.box("clerestory", (0, 0, H + 1.4), (10.0, 8.0, 2.4), stone, e, base=True)
    kit.prism("roof_centre", [(-5.5, -4.5), (5.5, -4.5), (5.5, 4.5), (-5.5, 4.5)], 2.6, green, z=H + 3.8, parent=e,
              top_scale=0.2)


def minaret(kit, x, y, stone, green, zellige):
    """Square shaft with zellige panels, a crown of merlons, the lantern."""
    e = kit.empty("Minaret", (x, y, 0.12))
    w, h = 4.6, 34.0
    kit.box("shaft", (0, 0, 0), (w, w, h), stone, e, base=True)
    for z0, z1 in ((6.0, 14.0), (17.0, 25.0), (28.0, 32.5)):  # zellige panels, front and right faces
        kit.box("panel", (0, -w / 2 - 0.03, z0), (w * 0.62, 0.06, z1 - z0), zellige, e, base=True)
        kit.box("panel", (w / 2 + 0.03, 0, z0), (0.06, w * 0.62, z1 - z0), zellige, e, base=True)
        kit.opening("window", (0, -w / 2 + 0.2, z0 + (z1 - z0) * 0.35), 0.8, 2.0, 0.26, kit.M.dark, e,
                    pointed=False)
    kit.box("crown_band", (0, 0, h), (w + 0.3, w + 0.3, 0.8), green, e, base=True)
    for k in range(4):
        t = -w / 2 + 0.55 + k * (w - 1.1) / 3
        for mx, my in ((t, -w / 2), (t, w / 2), (-w / 2, t), (w / 2, t)):
            kit.box("merlon", (mx, my, h + 0.8), (0.6, 0.6, 0.9), stone, e, base=True)
    lw, lh = 2.4, 6.0
    kit.box("lantern", (0, 0, h + 0.8), (lw, lw, lh), stone, e, base=True)
    kit.box("lantern_panel", (0, -lw / 2 - 0.03, h + 2.0), (lw * 0.6, 0.06, 3.4), zellige, e, base=True)
    kit.dome("lantern_dome", (0, 0, h + 0.8 + lh), 1.2, green, segs=16, parent=e)
    kit.cyl("finial_rod", (0, 0, h + lh + 3.2), 0.06, 2.4, kit.M.gold, 6, e)
    for k, r in enumerate((0.42, 0.34, 0.26)):
        kit.ico("finial_ball", (0, 0, h + lh + 2.6 + k * 0.9), r, kit.M.gold, e)
