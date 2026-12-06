"""Oranjestad: Fort Zoutman and the Willem III Tower.

Drawn from general knowledge of published photos, shapes and colours
only: Aruba's oldest building, the low 18th-century fort of pale yellow
walls with white trim, and the square Willem III Tower (1868) rising
from its corner in pale yellow with white pilasters, a clock face and a
red pyramid roof with a little lantern; around it Dutch colonial shop
houses in pastel colours with white gables, palms and divi-divi trees.
1 unit = 1.2 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "oranjestad",
    "national_of": "AW",
    "title": "Willem III Tower",
    "places": ["oranjestad-aw"],
    "lat": 12.5196, "lon": -70.0333, "tz_hours": -4,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 3, 9),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    yellow = kit.mat("zoutman_yellow", "#EBCB7C", 0.8)
    white = kit.mat("zoutman_white", "#F4F1EA", 0.6)
    red = kit.mat("zoutman_roof", "#B5442E", 0.75)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("forecourt", (0, -8.0, 0), (30.0, 18.0, 0.06), kit.mat("forecourt", "#D7CBB2", 0.9), base=True)

    # the fort: low walls round a courtyard, a red-roofed range inside
    fx, fy = -2.0, 6.0
    for (cx, cy, w, d) in ((fx, fy - 6.0, 20.0, 1.2), (fx, fy + 6.0, 20.0, 1.2), (fx - 10.0, fy, 1.2, 13.2),
                           (fx + 10.0, fy, 1.2, 13.2)):
        kit.box("fort_wall", (cx, cy, 0.06), (w, d, 4.0), yellow, base=True)
        kit.box("wall_coping", (cx, cy, 4.06), (w + 0.2, d + 0.2, 0.3), white, base=True)
    kit.box("fort_range", (fx + 1.0, fy + 3.0, 0.06), (14.0, 5.0, 5.0), yellow, base=True)
    kit.prism("range_roof", [(-7.2, -2.7), (7.2, -2.7), (7.2, 2.7), (-7.2, 2.7)], 2.2, red,
              loc=(fx + 1.0, fy + 3.0, 5.06), top_scale=0.3)
    kit.opening("fort_gate", (fx + 3.0, fy - 6.65, 0.06), 2.4, 3.2, 0.2, M.dark, pointed=False)
    for k in range(5):
        kit.box("cannon", (fx - 7.0 + k * 3.0, fy - 6.9, 2.4), (0.35, 1.2, 0.35), M.iron, base=True)

    # the Willem III Tower on the front-left corner
    tx, ty = fx - 9.0, fy - 5.0
    kit.box("tower", (tx, ty, 0.06), (4.6, 4.6, 14.0), yellow, base=True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.box("pilaster", (tx + sx * 2.2, ty + sy * 2.2, 0.06), (0.6, 0.6, 14.0), white, base=True)
    for z in (4.6, 9.4, 14.0):
        kit.box("tower_band", (tx, ty, z), (5.0, 5.0, 0.4), white, base=True)
    kit.cyl("clock", (tx, ty - 2.33, 11.8), 1.0, 0.1, kit.mat("clock_face", "#F4EFE2", 0.4), 20,
            rot=(math.pi / 2, 0, 0))
    kit.opening("tower_window", (tx, ty - 2.25, 5.6), 1.2, 2.6, 0.15, M.window_glow, pointed=False)
    kit.opening("tower_door", (tx, ty - 2.25, 0.06), 1.4, 3.0, 0.15, M.dark, pointed=False)
    kit.prism("tower_roof", [(-2.6, -2.6), (2.6, -2.6), (2.6, 2.6), (-2.6, 2.6)], 4.0, red,
              loc=(tx, ty, 14.4), top_scale=0.12)
    kit.box("lantern", (tx, ty, 18.2), (0.8, 0.8, 1.2), white, base=True)
    kit.cyl("lantern_tip", (tx, ty, 19.4 + 0.5), 0.5, 1.0, red, 4, r2=0.0, rot=(0, 0, math.pi / 4))

    # Dutch colonial shop houses in pastel colours
    kit.set_walls(["#F4B6C2", "#A8D8E8", "#F7E08C", "#B8E0C0", "#F6C49A"])
    for (x, y, w) in ((-21.0, -11.0, 6.0), (21.0, -11.0, 6.0), (-21.0, -3.0, 6.0), (21.0, -2.0, 6.0),
                      (19.0, 8.0, 7.0), (-6.0, 20.0, 8.0), (6.0, 20.0, 8.0), (18.0, 19.0, 8.0), (-18.0, 19.0, 8.0)):
        h = 5.5 if y < 0 else rnd.uniform(6.0, 8.0)
        kit.roofed(x, y, w, 6.0, h, roof="gable", roof_h=2.0, roof_mat=red)
        kit.box("door_trim", (x, y - 3.04, 0.06), (1.6, 0.08, 2.6), white, base=True)
    for (x, y) in ((-14, -14), (-6, -14), (6, -14), (14, -14), (14, -5), (-15, 1)):
        kit.palm(x, y, rnd.uniform(0.9, 1.1))
    wash(kit, (tx, ty, 0.06), 18.0, 4.0, energy=0.25)
    lamps(kit, ((-10, -16.5), (2, -16.5), (12, -16.5), (8, -4)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-2, 1, "#3E78B8"), (10, 0, "#E8C547", "bus"), (21, 1, "#2B2D33")])
