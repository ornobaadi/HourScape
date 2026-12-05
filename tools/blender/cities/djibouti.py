"""Djibouti City: the Hamoudi Mosque.

Checked against Wikipedia (Hamoudi Mosque; 6 Dec 2026) and its photo,
shapes and colours only: a low whitewashed mosque with a crenellated
parapet and green trim, and one stout white minaret rising in stages,
square below, then round with a balcony, ending in a small round lantern
and a white cap, a green band round its foot; it stands on a busy sandy
square among arcaded colonial blocks of the old town, with palms.
1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "djibouti",
    "national_of": "DJ",
    "title": "Hamoudi Mosque",
    "places": ["djibouti-dj"],
    "lat": 11.5935, "lon": 43.1474, "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 92,
    "target": (0.0, 3, 8),
}


def crenels(kit, cx, cy, w, d, z, mat):
    for k in range(int(w / 1.2)):
        kit.box("crenel", (cx - w / 2 + 0.6 + k * 1.2, cy - d / 2, z), (0.6, 0.4, 0.6), mat, base=True)
    for k in range(int(d / 1.2)):
        kit.box("crenel", (cx + w / 2, cy - d / 2 + 0.6 + k * 1.2, z), (0.4, 0.6, 0.6), mat, base=True)


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("mosque_white", "#F4F2EC", 0.7)
    green = kit.mat("mosque_green", "#2E8B6A", 0.6)
    sand = kit.mat("square_sand", "#D9C7A2", 0.95)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("square", (0, -3.0, 0), (52, 30.0, 0.06), sand, base=True)

    # the prayer hall
    cx, cy = 2.0, 7.0
    W, D = 18.0, 12.0
    kit.box("hall", (cx, cy, 0.06), (W, D, 6.0), white, base=True)
    kit.box("hall_band", (cx, cy, 0.06), (W + 0.12, D + 0.12, 1.2), green, base=True)
    crenels(kit, cx, cy, W, D, 6.06, white)
    for k in range(6):
        x = cx - W / 2 + 1.5 + k * 3.0
        kit.opening("hall_window", (x, cy - D / 2 + 0.05, 1.8), 1.3, 3.0, 0.2, M.window_glow, pointed=True)
    for k in range(3):
        y = cy - D / 2 + 2.0 + k * 3.6
        kit.opening("hall_window", (cx + W / 2 - 0.05, y, 1.8), 1.3, 3.0, 0.2, M.window_glow, pointed=True,
                    rot=(0, 0, math.pi / 2))
    kit.box("porch", (cx - 3.0, cy - D / 2 - 1.2, 0.06), (5.0, 2.4, 4.4), white, base=True)
    kit.opening("porch_door", (cx - 3.0, cy - D / 2 - 2.35, 0.06), 2.0, 3.4, 0.2, green, pointed=True)

    # the minaret at the front left corner
    tx, ty = cx - W / 2 - 1.0, cy - D / 2 + 1.0
    kit.box("minaret_square", (tx, ty, 0.06), (4.0, 4.0, 7.0), white, base=True)
    kit.box("minaret_band", (tx, ty, 0.06), (4.12, 4.12, 1.6), green, base=True)
    kit.cyl("minaret_round", (tx, ty, 7.06 + 4.0), 1.6, 8.0, white, 14)
    kit.cyl("minaret_balcony", (tx, ty, 15.3), 2.2, 0.5, white, 14)
    for k in range(10):
        a = 2 * math.pi * k / 10
        kit.box("balcony_post", (tx + 2.0 * math.cos(a), ty + 2.0 * math.sin(a), 15.55), (0.2, 0.2, 0.8), green,
                base=True)
    kit.cyl("minaret_lantern", (tx, ty, 15.55 + 1.6), 1.1, 3.2, white, 12)
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        kit.box("lantern_window", (tx + 1.05 * math.cos(a), ty + 1.05 * math.sin(a), 16.2), (0.5, 0.5, 1.4),
                M.window_glow, base=True, rot=(0, 0, a))
    kit.dome("minaret_cap", (tx, ty, 18.75), 1.25, white, h=1.6, segs=12)
    kit.cyl("minaret_crescent", (tx, ty, 20.8), 0.08, 0.9, M.gold, 6)

    # arcaded colonial blocks of the old town
    kit.set_walls(["#EFE6D2", "#E5D3B3", "#F2EEE4", "#D9C2A0"])
    for (x, y, w, d, h) in ((-19.0, -10.0, 10, 7, 8.0), (19.0, -10.0, 10, 7, 9.0), (-20.0, 20.0, 9, 8, 9.0),
                            (-8.0, 21.0, 10, 7, 8.0), (9.0, 21.0, 10, 7, 10.0), (20.5, 12.0, 8, 10, 8.0)):
        kit.building(x, y, w, d, h, rooftop_tank=0.2, stair_room=0.2)
        for k in range(int(w / 2.4)):
            kit.opening("arcade", (x - w / 2 + 1.2 + k * 2.4, y - d / 2 + 0.05, 0.06), 1.6, 2.8, 0.2, M.dark,
                        pointed=False)
    for (x, y) in ((-12, -12), (12, -13), (-20, 4), (14, -4)):
        kit.palm(x, y, rnd.uniform(0.85, 1.0))
    wash(kit, (cx - 4.0, cy, 0.06), 20.0, 10.0, energy=0.35)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-14, -4), (21, 2)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#3E9E5B", "bus"), (10, 0, "#E8C547"), (21, 1, "#2B2D33")])
    kit.vehicle(-4.0, -7.0, 0.3, "#C9C2B0", "van")
