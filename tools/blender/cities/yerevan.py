"""Yerevan: the Cascade.

Drawn from general knowledge of published photos, shapes and colours
only: a giant stairway of pale limestone climbing the hillside from the
city centre in broad terraces, each landing with fountains and flower
beds down the middle and flights of steps either side, a garden at the
foot; the hill above with the unfinished upper flight and greenery.
Scaled down for the tile. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "yerevan",
    "national_of": "AM",
    "title": "The Cascade",
    "places": ["yerevan-am"],
    "lat": 40.1915, "lon": 44.5155, "tz_hours": 4,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (1.0, 2, 9),
}


def build(kit):
    M = kit.M
    lime = kit.mat("cascade_limestone", "#E8DFCB", 0.85)
    edge = kit.mat("cascade_edge", "#D2C6AC", 0.85)
    water = kit.mat("cascade_water", "#5F9FC4", 0.15)
    flowers = kit.mat("flower_bed", "#C8463E", 0.8)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("garden_paving", (0, -12.5, 0), (30, 10, 0.06), M.plaza, base=True)
    for sx in (-1, 1):
        kit.box("garden_lawn", (sx * 10, -12.5, 0.06), (8, 7, 0.1), M.grass, base=True)
    # the hillside, rising to the back
    hill = [(-26, -2, 0), (26, -2, 0), (26, 26, 0), (-26, 26, 0), (-26, 26, 22), (26, 26, 22)]
    kit.mesh("hillside", hill, [[0, 3, 2, 1], [0, 1, 5, 4], [3, 4, 5, 2], [0, 4, 3], [1, 2, 5]], M.grass)
    # the terraces: each a block with a fountain channel and side steps
    n, depth, rise, W = 6, 5.0, 3.6, 20.0
    for i in range(n):
        y = -7.0 + i * depth
        z = i * rise
        kit.box("terrace", (0, y + depth / 2, 0), (W, depth + 0.02, z + rise), lime, base=True)
        kit.box("terrace_lip", (0, y + 0.2, z + rise), (W + 0.4, 0.5, 0.35), edge, base=True)
        kit.box("fountain_basin", (0, y + depth / 2 + 0.4, z + rise), (6.0, 3.0, 0.5), edge, base=True)
        kit.box("fountain_water", (0, y + depth / 2 + 0.4, z + rise + 0.05), (5.4, 2.4, 0.5), water, base=True)
        kit.box("cascade_fall", (0, y - 0.05, z + 0.4), (3.0, 0.2, rise - 0.4), water, base=True)
        for sx in (-1, 1):
            kit.box("flower_bed", (sx * 5.5, y + depth / 2, z + rise), (3.0, 2.4, 0.4), flowers, base=True)
            for k in range(6):   # side flights of steps
                kit.box("side_steps", (sx * 11.5, y + (k + 0.5) * (depth / 6), z), (3.0, depth / 6 + 0.02, (k + 1) * rise / 6 - 0.03),
                        edge, base=True)
    top_y = -7.0 + n * depth
    kit.box("upper_landing", (0, top_y + 1.45, 0), (W, 2.9, n * rise + 0.4), lime, base=True)
    wash(kit, (0, 5.0, 0), 22.0, 14.0, energy=1.0)
    # buildings either side at the foot
    for sx in (-1, 1):
        for k in range(2):
            kit.building(sx * 20.5, -13 + k * 7.0, 8, 6.4, kit.rnd.uniform(8, 13), rooftop_tank=0.2, stair_room=0.2)
    for x in (-15.5, 15.5):
        for y in (-14, -9, -4):
            kit.tree(x, y, 0.9)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-14, -12), (14, -12)))
    traffic(kit, [(-12, 0, "#E7E2D6"), (2, 1, "#F2C31B", "taxi"), (16, 0, "#2E3A55")])
