"""Tehran: Azadi Tower (1971, 45 m).

Checked against a Wikipedia photo (4 Dec 2026): white marble, two great
legs splaying out to a wide base and sweeping up in concave curves, a tall
pointed arch running through the middle, smaller pointed openings through
the sides, the legs merging into a compact top block; a long plaza with
pools in front. Built here as two lofted halves around the arch and a
lofted crown. 1 unit = ~1.2 m. Rights: modern building, see PROVENANCE."""
import math

from cities._common import lamps, loft, wash

CITY = {
    "id": "tehran",
    "national_of": "IR",
    "title": "Azadi Tower",
    "places": ["tehran-ir"],
    "lat": 35.6997, "lon": 51.3380, "tz_hours": 3.5,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 16),
}

HT, HA = 32.0, 19.0   # top of the legs, apex of the great arch


def x_out(z):
    return 4.2 + 9.0 * (1 - z / HT) ** 2


def depth(z):
    return 3.6 + 4.6 * (1 - z / HT) ** 2


def gap(z):
    return 0.0 if z >= HA else 5.2 * (1 - (z / HA) ** 1.8) ** 0.55


def build(kit):
    M, rnd = kit.M, kit.rnd
    marble = kit.mat("azadi_marble", "#F1EEE6", 0.55)
    shade = kit.mat("azadi_shade", "#D9D4C8", 0.6)
    kit.diorama(52)
    kit.box("plaza", (0, 0, 0), (52, 52, 0.07), M.plaza, base=True)
    t = kit.empty("Azadi", (0, 6.0, 0.07))
    zs = [HA * i / 10 for i in range(11)]
    for sx in (-1, 1):  # the two legs either side of the great arch
        levels = []
        for z in zs:
            gi, xo, d = max(gap(z), 0.02), x_out(z), depth(z)
            pts = [(gi, -d), (xo, -d), (xo, d), (gi, d)]
            if sx < 0:
                pts = [(-x, y) for x, y in reversed(pts)]
            levels.append((z, pts))
        loft(kit, "leg", levels, marble, t)
    zs2 = [HA + (HT - HA) * i / 6 for i in range(7)]
    loft(kit, "crown", [(z, [(-x_out(z), -depth(z)), (x_out(z), -depth(z)), (x_out(z), depth(z)),
                             (-x_out(z), depth(z))]) for z in zs2], marble, t)
    kit.box("top_block", (0, 0, HT), (7.0, 6.0, 4.2), marble, t, base=True)
    for k in range(5):  # the ribbed top
        kit.box("top_rib", (-2.8 + k * 1.4, -3.05, HT + 0.4), (0.5, 0.2, 3.4), shade, t, base=True)
    for sx in (-1, 1):  # side openings through the legs
        kit.opening("side_arch", (sx * (x_out(4) - 0.2), 0, 0.2), 3.0, 9.0, 0.6, kit.M.dark, t,
                    rot=(0, 0, math.pi / 2 * sx))
    # pools and the long plaza
    kit.box("pool", (0, -14.0, 0.07), (6, 14, 0.3), M.stone, base=True)
    kit.water(0, -14.0, 5.2, 13.2, z=0.38)
    for sx in (-1, 1):
        for k in range(4):
            kit.box("bench", (sx * 7, -20 + k * 4, 0.07), (1.2, 2.4, 0.5), M.stone, base=True)
    for x, y in [(-20, -18), (20, -18), (-21, 4), (21, 4), (-16, 20), (16, 20)]:
        kit.tree(x, y, rnd.uniform(0.9, 1.2))
    lamps(kit, ((-10, -18), (10, -18), (-14, -4), (14, -4)), height=4.5)
    wash(kit, (0, 6, 0), 34, 12, energy=1.1)
