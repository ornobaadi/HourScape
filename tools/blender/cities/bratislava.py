"""Bratislava: Bratislava Castle above the Danube.

Drawn from general knowledge of published photos, shapes and colours
only: a massive rectangular four-winged palace with plain white walls
and rows of windows, a red hipped roof and a square tower with a
pyramid cap at each of its four corners, standing on a green hill
with terraced gardens and walls; the Danube and its embankment in
front. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "bratislava",
    "national_of": "SK",
    "title": "Bratislava Castle",
    "places": ["bratislava-sk"],
    "lat": 48.1423, "lon": 17.1000, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (1.0, 2, 12),
}


def build(kit):
    M = kit.M
    white = kit.mat("castle_white", "#F3F1EA", 0.75)
    roof = kit.mat("castle_roof", "#B04A34", 0.7)
    wall = kit.mat("castle_wall", "#CFC7B6", 0.85)
    kit.diorama(52)
    # the Danube along the front
    kit.box("danube", (0, -21.0, 0.0), (52, 10, 0.1), kit.mat("danube", "#4D7F96", 0.12), base=True)
    kit.box("embankment", (0, -15.4, 0.0), (52, 1.2, 0.6), M.stone, base=True)
    kit.road(-12.6, 4.4, 52)
    # the castle hill: two stepped mounds with retaining walls
    kit.box("hill_low", (0, 3.0, 0.0), (48, 26, 4.0), M.grass, base=True)
    kit.box("hill_wall", (0, -9.9, 0.0), (48, 0.6, 4.2), wall, base=True)
    kit.box("hill_high", (0, 7.0, 4.0), (38, 20, 4.0), M.grass, base=True)
    kit.box("hill_wall_high", (0, -2.9, 4.0), (38, 0.6, 4.2), wall, base=True)
    kit.box("courtyard", (0, 7.5, 8.0), (30, 18, 0.1), M.plaza, base=True)
    for i in range(6):   # the path zigzagging up
        kit.box("garden_terrace", (-16 + i * 6.4, -6.5, 4.0), (5.6, 5.0, 0.12), M.leaves[1], base=True)

    cx, cy, z0 = 0.0, 8.0, 8.1
    W, D, H = 24.0, 14.0, 11.0
    kit.box("palace", (cx, cy, z0), (W, D, H), white, base=True)
    for r in range(3):
        for c in range(9):
            kit.box("palace_window", (cx - 10 + c * 2.5, cy - D / 2 - 0.02, z0 + 1.8 + r * 3.2), (1.0, 0.12, 1.7),
                    M.window_glow, base=True)
    kit.prism("palace_roof", [(-W / 2 - 0.3, -D / 2 - 0.3), (W / 2 + 0.3, -D / 2 - 0.3), (W / 2 + 0.3, D / 2 + 0.3),
                              (-W / 2 - 0.3, D / 2 + 0.3)], 4.0, roof, loc=(cx, cy, z0 + H), top_scale=0.45)
    for sx in (-1, 1):
        for sy in (-1, 1):
            tx, ty = cx + sx * (W / 2 - 1.2), cy + sy * (D / 2 - 1.2)
            kit.box("corner_tower", (tx, ty, z0), (4.4, 4.4, H + 4.0), white, base=True)
            kit.cyl("tower_cap", (tx, ty, z0 + H + 4.0 + 2.0), 3.5, 4.0, roof, 4, r2=0.0, rot=(0, 0, math.pi / 4))
            for r in range(4):
                kit.box("tower_window", (tx, ty - 2.22, z0 + 1.8 + r * 3.2), (0.9, 0.12, 1.6), M.window_glow,
                        base=True)
    wash(kit, (cx, cy, z0), 18.0, 14.0, energy=0.4)
    for x, y, z in ((-22, -6, 4.0), (-21, 2, 4.0), (22, -6, 4.0), (21, 2, 4.0), (-17, 14, 8.0), (17, 14, 8.0),
                    (-23, 12, 4.0), (23, 12, 4.0)):   # trees on the hill terraces
        kit.cyl("trunk", (x, y, z + 1.0), 0.22, 2.0, M.trunk, 6)
        kit.ico("leaves", (x, y, z + 3.0), 1.8, kit.M.leaves[(int(x) + int(y)) % 4], squash=1.1)
    for x in (-14, 0, 14):
        kit.lamp(x, -14.6, height=4.0)
    for x, lane, col, kind in ((-12, 0, "#E7E2D6", "car"), (6, 1, "#2B2D33", "car"), (18, 0, "#C23A2E", "bus")):
        kit.vehicle(x, -11.6 if lane == 0 else -13.6, 0 if lane == 0 else math.pi, col, kind)
    kit.boat(-10, -21, 0.0, 9.0)
