"""Conakry: the Grand Mosque (Faycal Mosque).

Drawn from general knowledge of published photos, shapes and colours
only: the Grand Mosque of Conakry (1982), one of the largest in West
Africa, a broad white prayer hall under a big shallow central dome
with smaller domes around, a deep arcaded portico across the front,
and four tall slender white minarets with balconies and pointed tops
at the corners; a paved esplanade with palms and gardens in the
Camayenne botanical park. 1 unit = 2 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "conakry",
    "national_of": "GN",
    "title": "Grand Mosque of Conakry",
    "places": ["conakry-gn"],
    "lat": 9.5370, "lon": -13.6770, "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 4, 11),
}


def minaret(kit, x, y, white, accent):
    kit.box("minaret_base", (x, y, 0.06), (2.6, 2.6, 5.0), white, base=True)
    kit.cyl("minaret_shaft", (x, y, 5.06 + 9.0), 0.95, 18.0, white, 12)
    for z in (11.0, 19.0):
        kit.cyl("minaret_balcony", (x, y, 5.06 + z), 1.45, 0.5, accent, 12)
    kit.cyl("minaret_top", (x, y, 23.06 + 1.6), 0.75, 3.2, white, 12)
    kit.cyl("minaret_cone", (x, y, 26.26 + 1.4), 0.85, 2.8, accent, 12, r2=0.0)
    kit.cyl("crescent_pole", (x, y, 29.6), 0.06, 1.0, kit.M.gold, 6)


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("mosque_white", "#EEEBE4", 0.6)
    dome = kit.mat("mosque_dome", "#D9DCD6", 0.4)
    accent = kit.mat("mosque_green", "#3F8A5E", 0.55)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("esplanade", (0, -8.0, 0), (40.0, 16.0, 0.06), kit.mat("esplanade", "#D8CFBF", 0.9), base=True)

    # the prayer hall, its portico facing the camera
    fy, W, D, H = -1.0, 26.0, 20.0, 7.0
    kit.box("prayer_hall", (0, fy + D / 2, 0.06), (W, D, H), white, base=True)
    kit.box("parapet", (0, fy + D / 2, H + 0.06), (W + 0.3, D + 0.3, 0.6), white, base=True)
    kit.dome("drum", (0, fy + D / 2, H + 0.06), 8.0, white, h=1.4, segs=28)
    kit.dome("main_dome", (0, fy + D / 2, H + 1.2), 7.4, dome, h=5.6, segs=28)
    kit.cyl("dome_finial", (0, fy + D / 2, H + 7.6), 0.12, 2.0, M.gold, 6)
    for sx in (-1, 1):
        for y in (fy + 3.5, fy + D - 3.5):
            kit.dome("small_dome", (sx * 9.5, y, H + 0.66), 2.2, dome, h=1.8, segs=16)
    # the portico: a run of pointed arches on piers
    kit.box("portico_roof", (0, fy - 2.4, 4.8), (W, 4.8, 0.8), white, base=True)
    for k in range(10):
        x = -W / 2 + 1.3 + k * (W - 2.6) / 9
        kit.box("pier", (x, fy - 4.4, 0.06), (0.8, 0.8, 4.74), white, base=True)
    for k in range(9):
        x = -W / 2 + 1.3 + (k + 0.5) * (W - 2.6) / 9
        kit.arch("portico_arch", (x, fy - 4.4, 2.6), 2.0, 0.35, 0.8, white, pointed=True)
    for k in range(8):
        kit.opening("hall_door", (-9.6 + k * 2.75, fy + 0.05, 0.06), 1.4, 3.4, 0.15, M.window_glow)
    kit.box("frieze", (0, fy - 4.85, 5.1), (W, 0.1, 0.4), accent, base=True)
    # the four minarets at the corners
    for (x, y) in ((-W / 2 - 1.6, fy - 3.4), (W / 2 + 1.6, fy - 3.4), (-W / 2 - 1.6, fy + D + 0.6),
                   (W / 2 + 1.6, fy + D + 0.6)):
        minaret(kit, x, y, white, accent)

    for (x, y) in ((-17, -14), (-9, -14), (9, -14), (17, -14), (-21, -6), (21, -6), (-22, 8), (22, 8)):
        kit.palm(x, y, rnd.uniform(0.95, 1.1))
    for (x, y) in ((-20, 22), (-10, 23), (10, 23), (20, 22)):
        kit.tree(x, y, rnd.uniform(1.2, 1.4))
    kit.box("fountain", (0, -11.0, 0.06), (6.0, 3.0, 0.5), M.stone, base=True)
    kit.box("fountain_water", (0, -11.0, 0.56), (5.4, 2.4, 0.05), M.water, base=True)
    wash(kit, (0, fy + 4.0, 0.06), 14.0, 14.0, energy=0.25)
    lamps(kit, ((-12, -16.5), (12, -16.5), (-6, -8), (6, -8)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#E8C547"), (10, 0, "#2B2D33", "van"), (21, 1, "#3E78B8")])
