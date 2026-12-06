"""Nuku'alofa: the Royal Palace.

Drawn from general knowledge of published photos, shapes and colours
only: the white wooden Victorian palace (1867) on the waterfront, two
storeys wrapped in deep verandas on slender posts with fretwork rails,
a red corrugated-iron roof of steep gables, a square tower with a
cupola-like top over the entrance; tall Norfolk Island pines in the
grounds, a white picket fence, the lagoon in front. 1 unit = 1.4 m."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "nukualofa",
    "national_of": "TO",
    "title": "Royal Palace",
    "places": ["nukualofa-to"],
    "lat": -21.1323, "lon": -175.2035, "tz_hours": 13,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 3, 8),
}


def veranda(kit, cx, fy, w, z, h, white):
    kit.box("veranda_floor", (cx, fy - 1.3, z), (w, 2.6, 0.3), white, base=True)
    for k in range(int(w / 1.6) + 1):
        x = cx - w / 2 + k * (w / int(w / 1.6))
        kit.cyl("veranda_post", (x, fy - 2.45, z + 0.3 + h / 2), 0.12, h, white, 6)
    kit.box("veranda_rail", (cx, fy - 2.45, z + 1.2), (w, 0.1, 0.12), white, base=True)
    for k in range(int(w / 0.6)):
        kit.box("baluster", (cx - w / 2 + 0.3 + k * 0.6, fy - 2.45, z + 0.3), (0.05, 0.05, 0.9), white, base=True)


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("palace_white", "#EEEBE3", 0.65)
    red = kit.mat("palace_roof", "#B23A2E", 0.65)
    lagoon = kit.mat("tonga_lagoon", "#35A7B5", 0.12)
    kit.diorama(52)
    kit.box("lagoon", (0, -21.5, 0), (52, 9.0, 0.07), lagoon, base=True)
    kit.box("sea_wall", (0, -16.8, 0), (52, 0.6, 0.6), M.stone, base=True)
    kit.road(-13.5, 5.0, 52)
    kit.box("footpath", (0, -10.3, 0), (52, 1.2, 0.16), M.stone, base=True)

    fy = 0.0
    W, D = 20.0, 9.0
    kit.box("palace", (0, fy + D / 2, 0.4), (W, D, 7.6), white, base=True)
    kit.box("palace_plinth", (0, fy + D / 2 - 1.2, 0.0), (W + 1.0, D + 3.4, 0.4), white, base=True)
    veranda(kit, 0, fy, W, 0.4, 3.4, white)
    veranda(kit, 0, fy, W, 4.1, 3.0, white)
    kit.box("veranda_roof", (0, fy - 1.3, 7.4), (W + 0.4, 3.0, 0.2), red, base=True)
    kit.gable("palace_roof", (0, fy + D / 2, 8.0), W + 0.4, D + 0.6, 3.6, red)
    for sx in (-1, 1):   # the cross gables at either end
        kit.gable("end_gable", (sx * 7.5, fy + D / 2 - 0.5, 8.0), D + 2.0, 4.0, 4.2, red, rot=(0, 0, math.pi / 2))
    for row, z in enumerate((1.2, 4.9)):
        for k in range(6):
            x = -8.0 + k * 3.2
            kit.box("window", (x, fy - 0.05, z), (1.1, 0.1, 2.0), M.window_glow, base=True)
    # the entrance tower
    kit.box("tower", (0, fy + 0.5, 0.4), (3.6, 3.6, 11.0), white, base=True)
    kit.prism("tower_roof", [(-2.0, -2.0), (2.0, -2.0), (2.0, 2.0), (-2.0, 2.0)], 1.6, red, loc=(0, fy + 0.5, 11.4),
              top_scale=0.55)
    kit.box("cupola", (0, fy + 0.5, 13.0), (1.6, 1.6, 1.4), white, base=True)
    kit.cyl("cupola_cap", (0, fy + 0.5, 14.4 + 0.7), 1.1, 1.4, red, 4, r2=0.0, rot=(0, 0, math.pi / 4))
    kit.box("flagpole", (0, fy + 0.5, 15.8), (0.1, 0.1, 2.4), M.pole, base=True)
    kit.box("flag", (0.6, fy + 0.5, 17.4), (1.2, 0.05, 0.8), kit.mat("to_flag", "#C10E21", 0.7), base=True)

    # picket fence, Norfolk pines, the lagoon
    for k in range(40):
        x = -19.5 + k * 1.0
        if abs(x) < 2.0:
            continue
        kit.box("picket", (x, -8.8, 0.0), (0.12, 0.12, 1.0), white, base=True)
    kit.box("fence_rail", (-10.8, -8.8, 0.7), (17.4, 0.08, 0.1), white, base=True)
    kit.box("fence_rail", (10.8, -8.8, 0.7), (17.4, 0.08, 0.1), white, base=True)
    for (x, y, s) in ((-16, -4, 1.6), (16, -4, 1.7), (-20, 8, 1.5), (20, 9, 1.6), (-12, 15, 1.4), (12, 15, 1.5)):
        kit.conifer(x, y, s)
    for (x, y) in ((-6, -6), (6, -6)):
        kit.palm(x, y, 0.9)
    kit.boat(-12.0, -21.5, 0.1, 6.0, "#F2F0EA")
    kit.boat(10.0, -22.5, -0.2, 5.0, "#C9302C")
    lamps(kit, ((-3, -10.0), (3, -10.0), (-14, -10.0), (14, -10.0)))
    for ang in (-120, -60):
        a = math.radians(ang)
        kit.floodlight((math.cos(a) * 18, 4 + math.sin(a) * 18, 3.0), (0, 4, 5), energy=3500, cone_deg=50)
    for x, lane, col in ((-15, 0, "#F2F0EA"), (2, 1, "#3E78B8"), (16, 0, "#2B2D33")):
        kit.vehicle(x, -12.3 if lane == 0 else -14.7, 0 if lane == 0 else math.pi, col)
