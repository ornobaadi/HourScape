"""Vilnius: Vilnius Cathedral and its bell tower on Cathedral Square.

Drawn from general knowledge of published photos, shapes and colours
only: a white neoclassical cathedral, a deep portico of six Doric
columns under a pediment carrying three statues, long colonnaded side
walls, and the free-standing white bell tower in front of it rising in
round tiers to a small spire; the wide paved square. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "vilnius",
    "national_of": "LT",
    "title": "Vilnius Cathedral",
    "places": ["vilnius-lt"],
    "lat": 54.6858, "lon": 25.2877, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (1.0, 0, 11),
}


def statue(kit, x, y, z, s, mat):
    kit.cyl("statue_body", (x, y, z + 1.1 * s), 0.45 * s, 2.2 * s, mat, 8, r2=0.3 * s)
    kit.ico("statue_head", (x, y, z + 2.5 * s), 0.3 * s, mat)


def build(kit):
    M = kit.M
    white = kit.mat("cathedral_white", "#F4F2EC", 0.6)
    trim = kit.mat("cathedral_trim", "#DAD5CA", 0.7)
    roof = kit.mat("cathedral_roof", "#6E7378", 0.6)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("cathedral_square", (0, -3, 0), (52, 30, 0.06), kit.mat("square_paving", "#C9C2B6", 0.9), base=True)

    cx, cy = 3.0, 8.0
    kit.box("cathedral", (cx, cy, 0.06), (18, 22, 11.0), white, base=True)
    kit.prism("cathedral_roof", [(-9.2, -11.2), (9.2, -11.2), (9.2, 11.2), (-9.2, 11.2)], 3.0, roof,
              loc=(cx, cy, 11.06), top_scale=0.55)
    kit.box("plinth", (cx, cy - 12.2, 0.06), (14, 3.0, 1.2), trim, base=True)
    for i in range(6):
        x = cx - 5.5 + i * 2.2
        kit.cyl("portico_column", (x, cy - 12.6, 1.26 + 4.6), 0.55, 9.2, white, 14)
    kit.box("portico_entab", (cx, cy - 11.9, 10.46), (13.4, 3.4, 1.4), white, base=True)
    kit.prism("portico_pediment", [(-6.7, 0), (6.7, 0), (0, 2.8)], 3.4, white, loc=(cx, cy - 10.2, 11.86),
              rot=(math.pi / 2, 0, 0))
    bronze = kit.mat("saint_statue", "#E9E4D8", 0.6)
    statue(kit, cx, cy - 11.9, 14.66, 0.9, bronze)
    for sx in (-1, 1):
        statue(kit, cx + sx * 6.2, cy - 11.9, 11.86, 0.9, bronze)
    for k in range(6):   # colonnade along the long side
        kit.cyl("side_column", (cx + 9.2, cy - 8 + k * 3.2, 0.06 + 5.0), 0.45, 10.0, white, 12)
    for k in range(5):
        kit.opening("side_window", (cx + 8.95, cy - 6.4 + k * 3.2, 4.0), 1.0, 3.0, 0.12, M.window_glow,
                    pointed=False, rot=(0, 0, math.pi / 2))
    kit.opening("main_door", (cx, cy - 10.95, 1.26), 2.4, 5.0, 0.12, M.dark, pointed=False)
    wash(kit, (cx, cy, 0), 16.0, 14.0, energy=1.0)
    # the bell tower, front left
    bx, by = -14.0, -4.0
    kit.box("belfry_base", (bx, by, 0.06), (5.4, 5.4, 9.0), white, base=True)
    kit.box("belfry_band", (bx, by, 9.06), (5.8, 5.8, 0.5), trim, base=True)
    kit.cyl("belfry_tier", (bx, by, 9.56 + 3.0), 2.4, 6.0, white, 16)
    kit.cyl("belfry_band2", (bx, by, 15.76), 2.7, 0.4, trim, 16)
    kit.cyl("belfry_tier2", (bx, by, 15.96 + 2.4), 1.9, 4.8, white, 16)
    for z in (11.5, 17.2):
        r = 2.38 if z < 15 else 1.88
        for i in range(4):
            a = math.pi / 2 * i + math.pi / 4
            kit.opening("belfry_arch", (bx + math.cos(a) * r, by + math.sin(a) * r, z), 0.9, 2.2, 0.16, M.dark,
                        pointed=False, rot=(0, 0, a + math.pi / 2))
    kit.cyl("belfry_clock", (bx, by - 2.74, 6.8), 1.0, 0.12, kit.mat("clock_face", "#F7F3E8", 0.4), 16,
            rot=(math.pi / 2, 0, 0))
    kit.cyl("belfry_spire", (bx, by, 20.76 + 1.6), 1.2, 3.2, kit.mat("spire_green", "#4F8C7A", 0.5), 12, r2=0.1)
    kit.cyl("belfry_cross", (bx, by, 24.0 + 0.6), 0.07, 1.2, M.gold, 6)
    for x in (-21, 22):
        for y in (6, 14, 20):
            kit.tree(x, y, 1.0)
    lamps(kit, ((-6, -16.5), (10, -16.5), (-6, -8), (14, -8)))
    traffic(kit, [(-15, 0, "#E7E2D6"), (3, 1, "#2B2D33"), (17, 0, "#C23A2E", "bus")])
