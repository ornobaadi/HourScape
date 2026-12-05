"""Paramaribo: the Cathedral Basilica of Saints Peter and Paul.

Checked against Wikipedia (Saint Peter and Paul Cathedral, Paramaribo;
6 Dec 2026) and its photo, shapes and colours only: a large wooden
Gothic-revival cathedral painted pale yellow with darker trim, a west
front between two tall square towers that end in slim pointed spires,
a rose window over the door, long lancet windows and a steep grey roof;
white wooden colonial houses and tall palms on the streets around.
1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "paramaribo",
    "national_of": "SR",
    "title": "Saints Peter and Paul Cathedral",
    "places": ["paramaribo-sr"],
    "lat": 5.8264, "lon": -55.1530, "tz_hours": -3,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (0.0, 4, 12),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    yellow = kit.mat("cathedral_yellow", "#E3C77E", 0.8)
    trim = kit.mat("cathedral_trim", "#A8743E", 0.8)
    roof = kit.mat("cathedral_roof", "#6F757C", 0.6)
    white = kit.mat("colonial_white", "#F5F3EC", 0.7)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("forecourt", (0, -9.0, 0), (24.0, 14.0, 0.06), M.plaza, base=True)

    fy = -2.0
    W, L = 12.0, 24.0
    kit.box("nave", (0, fy + L / 2, 0.06), (W, L, 11.0), yellow, base=True)
    kit.gable("nave_roof", (0, fy + L / 2, 11.06), L + 0.4, W + 0.8, 6.0, roof, rot=(0, 0, math.pi / 2))
    kit.box("transept", (0, fy + 16.0, 0.06), (20.0, 6.0, 10.0), yellow, base=True)
    kit.gable("transept_roof", (0, fy + 16.0, 10.06), 20.4, 6.6, 4.6, roof)
    for k in range(4):   # lancets down the camera-side wall, with trim buttresses
        y = fy + 3.0 + k * 2.6
        kit.opening("lancet", (W / 2 - 0.05, y, 2.4), 1.2, 6.0, 0.2, M.window_glow, rot=(0, 0, math.pi / 2))
        kit.box("wall_pier", (W / 2 + 0.15, y + 1.3, 0.06), (0.4, 0.5, 10.6), trim, base=True)

    # the west front between two towers
    kit.box("front", (0, fy - 0.3, 0.06), (W, 0.6, 12.0), yellow, base=True)
    kit.gable("front_gable", (0, fy - 0.3, 12.06), 0.6, W - 1.0, 4.0, yellow, rot=(0, 0, math.pi / 2))
    kit.opening("front_door", (0, fy - 0.55, 0.06), 2.6, 5.0, 0.2, M.window_glow)
    kit.cyl("rose_window", (0, fy - 0.62, 8.4), 1.9, 0.14, M.window_glow, 20, rot=(math.pi / 2, 0, 0))
    kit.cyl("rose_ring", (0, fy - 0.63, 8.4), 2.2, 0.06, trim, 20, rot=(math.pi / 2, 0, 0))
    for sx in (-1, 1):
        tx = sx * (W / 2 + 1.2)
        kit.box("tower", (tx, fy + 0.8, 0.06), (3.6, 3.6, 17.0), yellow, base=True)
        for z in (5.6, 11.4, 17.0):
            kit.box("tower_band", (tx, fy + 0.8, z), (3.9, 3.9, 0.35), trim, base=True)
        for z in (2.0, 7.6, 12.8):
            kit.opening("tower_lancet", (tx, fy - 0.95, z), 0.9, 3.0, 0.2, M.window_glow)
        kit.cyl("spire", (tx, fy + 0.8, 17.35 + 4.6), 2.2, 9.2, roof, 8, r2=0.0, rot=(0, 0, math.pi / 8))
        kit.cyl("spire_cross", (tx, fy + 0.8, 27.2), 0.08, 1.2, M.gold, 6)
        for ox in (-1, 1):
            kit.cyl("pinnacle", (tx + ox * 1.6, fy - 0.9, 17.35 + 0.8), 0.25, 1.6, roof, 6, r2=0.0)

    # white wooden colonial houses with grey roofs and green shutters
    for sx in (-1, 1):
        for (y, h) in ((-12.0, 6.5), (-3.0, 7.0), (6.0, 6.0), (15.0, 7.5)):
            x = sx * 20.5
            kit.box("colonial_house", (x, y, 0.06), (8.0, 7.0, h), white, base=True)
            kit.gable("colonial_roof", (x, y, h + 0.06), 7.4, 8.6, 2.8, roof, rot=(0, 0, math.pi / 2))
            for r in range(2):
                kit.box("house_windows", (x, y - 3.55, 1.2 + r * 2.8), (6.0, 0.12, 1.3), M.window_glow,
                        base=True)
    for (x, y) in ((-14, -14), (14, -14), (-14, 12), (14, 22)):
        kit.palm(x, y, rnd.uniform(1.0, 1.15))
    wash(kit, (0, fy, 0.06), 22.0, 9.0, energy=0.4)
    lamps(kit, ((-9, -16.5), (9, -16.5), (-11, -6), (11, -6)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#C9302C"), (11, 0, "#2B2D33"), (20, 1, "#3E9E5B", "bus")])
