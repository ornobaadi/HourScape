"""Harare: National Heroes' Acre.

Reference: Wikipedia (National Heroes' Acre; 6 Dec 2026) and general
knowledge of published photos, shapes and colours only: a burial ground
and national monument on a ridge outside the city, terraces of black
granite graves stepping up the hill, a bronze statue of three
guerrilla fighters on a plinth, the tomb of the unknown soldier and a
tall tapering obelisk with the eternal flame at the top; dry grass and
msasa trees around. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "harare",
    "national_of": "ZW",
    "title": "National Heroes' Acre",
    "places": ["harare-zw"],
    "lat": -17.8441, "lon": 30.9606, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (1.0, 2, 12),
}


def build(kit):
    M = kit.M
    stone = kit.mat("acre_stone", "#B9AE9A", 0.85)
    black = kit.mat("black_granite", "#22232A", 0.3)
    bronze = kit.mat("fighters_bronze", "#4F4232", 0.4)
    dry = kit.mat("dry_grass", "#B2A464", 0.95)
    flame = kit.mat("eternal_flame", "#F2A13A", 0.5, "#FFB04A", 8.0)
    kit.diorama(52)
    kit.box("dry_grass", (0, 0, 0.0), (52, 52, 0.04), dry, base=True)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("parade_ground", (0, -11.5, 0.04), (30, 10, 0.1), stone, base=True)
    # terraces of graves climbing the ridge
    for i in range(5):
        y = -5.0 + i * 4.4
        z = i * 1.6
        kit.box("terrace", (0, y + 2.2, 0.04), (36 - i * 2.0, 4.4 + 0.02, z + 1.6), stone, base=True)
        n = 7 - (i // 2)
        for k in range(n):
            x = -(n - 1) * 2.4 + k * 4.8
            if abs(x) < 3.0 and i >= 2:
                continue
            kit.box("grave", (x, y + 2.2, z + 1.64), (2.0, 3.0, 0.5), black, base=True)
            kit.box("headstone", (x, y + 3.5, z + 1.64), (2.0, 0.3, 1.4), black, base=True)
    # the obelisk at the top of the ridge with the flame
    ox, oy, oz = 0.0, 16.0, 8.04
    kit.box("summit", (ox, 17.6, 0.04), (14, 5.0, 7.98), stone, base=True)
    kit.box("obelisk_base", (ox, oy, oz), (6.0, 6.0, 2.0), stone, base=True)
    kit.prism("obelisk", [(-1.8, -1.8), (1.8, -1.8), (1.8, 1.8), (-1.8, 1.8)], 24.0, stone, loc=(ox, oy, oz + 2.0),
              top_scale=0.45)
    kit.box("obelisk_cap", (ox, oy, oz + 26.0), (2.2, 2.2, 0.6), black, base=True)
    kit.cyl("flame", (ox, oy, oz + 26.6 + 0.9), 0.7, 1.8, flame, 8, r2=0.05)
    # the three fighters and the tomb of the unknown soldier, below
    kit.box("statue_plinth", (0, -6.6, 0.14), (7.0, 3.0, 2.4), black, base=True)
    for i, x in enumerate((-1.8, 0.0, 1.8)):
        h = 3.2 if i != 1 else 3.5
        kit.cyl("fighter", (x, -6.6, 2.54 + h / 2), 0.55, h, bronze, 8, r2=0.4)
        kit.ico("fighter_head", (x, -6.6, 2.54 + h + 0.4), 0.42, bronze)
    kit.beam("fighter_flag", (1.9, -6.6, 4.2), (2.6, -6.8, 7.8), 0.14, bronze)
    kit.box("unknown_soldier_tomb", (0, -12.0, 0.14), (5.0, 2.6, 0.9), black, base=True)
    wash(kit, (ox, oy, oz), 28.0, 6.0, energy=0.9)
    # msasa trees on the ridge
    for x, y in ((-22, 0), (-21, 9), (-19, 17), (21, 0), (22, 9), (19, 17), (-12, 21), (12, 21)):
        kit.tree(x, y, 1.05)
    lamps(kit, ((-10, -16.5), (10, -16.5), (-12, -8), (12, -8)))
    traffic(kit, [(-12, 0, "#E7E2D6"), (12, 1, "#2B2D33")])
