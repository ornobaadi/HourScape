"""Tripoli (Libya): the Red Castle on Martyrs' Square.

Reference: Wikipedia (Red Castle of Tripoli; 6 Dec 2026) and general
knowledge of published photos, shapes and colours only: a large
fortress complex on the old waterfront, high plain battered walls of
ochre-red rendered stone with small windows and a crenellated parapet,
a squarer keep at one corner and whitewashed buildings with arched
loggias rising inside the walls; palms on the paved square in front
with its fountain. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "tripoli",
    "national_of": "LY",
    "title": "Red Castle",
    "places": ["tripoli-ly"],
    "lat": 32.8960, "lon": 13.1806, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (1.0, 0, 8),
}


def crenels(kit, x0, x1, y, z, mat, along_x=True):
    n = int(abs(x1 - x0) / 1.4)
    for i in range(n):
        p = x0 + (i + 0.5) * (x1 - x0) / n
        c = (p, y, z) if along_x else (y, p, z)
        kit.box("merlon", c, (0.8, 0.8, 0.9), mat, base=True)


def build(kit):
    M = kit.M
    red = kit.mat("castle_red", "#C4825A", 0.9)
    red_dark = kit.mat("castle_red_dark", "#A86A47", 0.9)
    lime = kit.mat("castle_whitewash", "#F1ECE1", 0.85)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("martyrs_square", (0, -10.5, 0), (52, 15, 0.06), kit.mat("square_paving", "#D6CBB6", 0.9), base=True)
    kit.box("sea_behind", (0, 23.5, 0.0), (52, 5, 0.08), M.water, base=True)

    # the outer walls, battered (tapering) and crenellated
    cx, cy = 0.0, 7.0
    W, D, H = 34.0, 20.0, 9.0
    kit.prism("castle_wall", [(-W / 2, -D / 2), (W / 2, -D / 2), (W / 2, D / 2), (-W / 2, D / 2)], H, red,
              loc=(cx, cy, 0.06), top_scale=0.96)
    kit.box("wall_walk", (cx, cy, H + 0.06), (W * 0.96 - 0.2, D * 0.96 - 0.2, 0.3), red_dark, base=True)
    crenels(kit, cx - W * 0.48, cx + W * 0.48, cy - D * 0.48 + 0.3, H + 0.3, red)
    crenels(kit, cy - D * 0.48, cy + D * 0.48, cx + W * 0.48 - 0.3, H + 0.3, red, along_x=False)
    for x in (-12, -6, 3, 9):
        kit.box("small_window", (cx + x, cy - D / 2 + 0.3, 5.5), (0.8, 0.3, 1.2), M.window_glow, base=True)
    kit.opening("castle_gate", (cx - 1.0, cy - D / 2 + 0.1, 0.06), 3.0, 4.6, 0.2, M.dark, pointed=False)
    # the keep at the right front corner
    kx, ky = cx + 13.5, cy - 6.0
    kit.prism("keep", [(-4, -4), (4, -4), (4, 4), (-4, 4)], 14.0, red, loc=(kx, ky, 0.06), top_scale=0.94)
    crenels(kit, kx - 3.5, kx + 3.5, ky - 3.5, 14.06, red)
    crenels(kit, ky - 3.5, ky + 3.5, kx + 3.5, 14.06, red, along_x=False)
    kit.box("keep_top", (kx, ky, 14.0), (7.4, 7.4, 0.2), red_dark, base=True)
    # whitewashed buildings rising inside
    for (x, y, w, d, h) in ((-9, 9, 10, 8, 13.0), (1, 11, 8, 6, 15.0), (-2, 4, 7, 5, 11.5)):
        kit.box("inner_house", (cx + x, y, 0.06), (w, d, h), lime, base=True)
        for i in range(3):
            kit.opening("loggia", (cx + x - w / 3 + i * w / 3, y - d / 2 + 0.05, h - 3.6), 1.4, 2.6, 0.12,
                        M.window_glow, pointed=False)
    kit.cyl("castle_flagpole", (cx + 1, 11, 15.0 + 2.5), 0.08, 5.0, M.pole, 6)
    wash(kit, (cx, cy, 0), 15.0, 17.0, energy=0.55)
    # the fountain and palms on the square
    kit.cyl("fountain", (-8, -11, 0.4), 3.0, 0.8, M.stone, 24)
    kit.cyl("fountain_water", (-8, -11, 0.75), 2.6, 0.12, M.water, 24)
    kit.cyl("fountain_column", (-8, -11, 2.0), 0.4, 2.6, M.marble, 10)
    for x in (-20, -14, 2, 8, 20):
        kit.palm(x, -6, 1.0)
    lamps(kit, ((-2, -16.5), (14, -16.5), (-18, -14)))
    traffic(kit, [(-15, 0, "#F2F0EA"), (2, 1, "#2B2D33"), (16, 0, "#C9C2B0", "van")])
