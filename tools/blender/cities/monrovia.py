"""Monrovia: the Capitol Building on Capitol Hill.

Drawn from general knowledge of published photos, shapes and colours
only: the seat of the Liberian legislature (1950s) on Capitol Hill, a
white modernist building, a raised central block under a low dome
with tall slim columns across its front, broad wings to either side
with long bands of windows, a wide flight of steps and a flagpole with
the Lone Star flag in front; palms and lawns round it, the Atlantic
glinting at Mamba Point behind. 1 unit = 2 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "monrovia",
    "national_of": "LR",
    "title": "Capitol Building",
    "places": ["monrovia-lr"],
    "lat": 6.3005, "lon": -10.7969, "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 3, 8),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("capitol_white", "#ECEAE4", 0.7)
    grey = kit.mat("capitol_grey", "#B8B9B6", 0.6)
    sea = kit.mat("mamba_sea", "#2D86AE", 0.12)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("lawn", (0, -9.0, 0), (40.0, 14.0, 0.06), kit.mat("lawn", "#6FAE5A", 0.95), base=True)
    kit.box("sea", (0, 22.5, 0), (52, 7.0, 0.07), sea, base=True)
    kit.box("podium", (0, 5.0, 0), (36.0, 14.0, 1.6), grey, base=True)
    for k in range(8):   # the broad steps
        kit.box("step", (0, -2.6 - k * 0.5 + 0.25, 0.0), (12.0, 0.5, 1.6 - k * 0.2), grey, base=True)
    P = 1.6

    fy = 0.0
    # the central block with its colonnade and dome
    kit.box("centre", (0, fy + 5.0, P), (12.0, 10.0, 9.0), white, base=True)
    kit.box("centre_cornice", (0, fy + 5.0, P + 9.0), (12.8, 10.8, 0.6), white, base=True)
    kit.box("entrance_glass", (0, fy + 0.05, P), (9.0, 0.1, 7.5), M.window_glow, base=True)
    for k in range(8):
        x = -5.25 + k * 1.5
        kit.cyl("column", (x, fy - 1.4, P + 4.5), 0.32, 9.0, white, 10)
    kit.box("portico_roof", (0, fy - 0.6, P + 9.0), (12.4, 2.4, 0.6), white, base=True)
    kit.cyl("drum", (0, fy + 5.0, P + 9.6 + 1.0), 4.0, 2.0, white, 24)
    kit.dome("dome", (0, fy + 5.0, P + 11.6), 4.2, kit.mat("capitol_dome", "#D7D9D6", 0.4), h=2.8, segs=24)
    kit.cyl("dome_lantern", (0, fy + 5.0, P + 14.4 + 0.5), 0.6, 1.0, white, 10)
    # the wings
    for sx in (-1, 1):
        x = sx * 12.0
        kit.box("wing", (x, fy + 5.5, P), (12.0, 9.0, 6.0), white, base=True)
        kit.box("wing_cornice", (x, fy + 5.5, P + 6.0), (12.4, 9.4, 0.5), white, base=True)
        for row, z in enumerate((1.0, 3.6)):
            kit.box("window_band", (x, fy + 0.98, P + z), (10.6, 0.1, 1.6), M.window_glow, base=True)
        for k in range(8):
            kit.box("fin", (x - 5.25 + k * 1.5, fy + 0.85, P), (0.25, 0.4, 6.0), white, base=True)
    # flag, lawns, palms
    kit.cyl("flagpole", (0, -11.0, 6.0), 0.1, 12.0, M.pole, 8)
    flag = kit.empty("lone_star", (1.2, -11.0, 10.6))
    for k in range(11):
        kit.box("stripe", (0, 0, k * 0.15), (2.4, 0.05, 0.15),
                kit.mat("lr_red", "#BF0A30", 0.7) if k % 2 == 0 else kit.mat("lr_white", "#F4F1EA", 0.7), flag,
                base=True)
    kit.box("canton", (-0.7, -0.03, 0.9), (1.0, 0.05, 0.75), kit.mat("lr_blue", "#002868", 0.7), flag, base=True)
    for (x, y) in ((-18, -12), (-11, -13), (11, -13), (18, -12), (-21, 3), (21, 3), (-20, 15), (20, 15)):
        kit.palm(x, y, rnd.uniform(1.0, 1.2))
    wash(kit, (0, fy, P), 16.0, 14.0, energy=0.22)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-8, -7), (8, -7)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#E8C547"), (10, 0, "#2B2D33", "van"), (21, 1, "#3E78B8")])
