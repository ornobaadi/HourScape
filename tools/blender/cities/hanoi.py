"""Hanoi: the One Pillar Pagoda (Chua Mot Cot, 1049, rebuilt 1955).

Checked against a Wikipedia photo (4 Dec 2026): a small square wooden
shrine with a dark curved tile roof and upturned corners, raised on a
single thick stone pillar out of a square lotus pond, reached by a steep
stair; low ornamental balustrades around the pond, big shade trees.
The shrine is only ~3 m square, so it is shown at 1.6x. 1 unit = 1.2 m."""
import math

from cities._common import eave_roof, lamps, wash

CITY = {
    "id": "hanoi",
    "national_of": "VN",
    "title": "One Pillar Pagoda",
    "places": ["hanoi-vn"],
    "lat": 21.0359, "lon": 105.8336, "tz_hours": 7,
    "north_deg": 0.0,
    "ortho_scale": 84,
    "target": (2.5, 0, 8),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    wood = kit.mat("pagoda_wood", "#7A3A22", 0.7)
    tile = kit.mat("pagoda_tile", "#4A3A34", 0.6)
    stone = kit.mat("pagoda_stone", "#D6CFBF", 0.85)
    lotus = kit.mat("lotus_leaf", "#4E9A50", 0.8)
    kit.diorama(52)
    kit.box("courtyard", (0, 0, 0), (40, 40, 0.07), kit.mat("courtyard_brick", "#B9785A", 0.9), base=True)
    # square pond with balustrade
    kit.box("pond_wall", (0, 0, 0), (17, 17, 0.9), stone, base=True)
    kit.water(0, 0, 15.6, 15.6, z=0.93)
    for k in range(10):
        kit.cyl("lotus", (rnd.uniform(-6.5, 6.5), rnd.uniform(-6.5, 6.5), 1.02), rnd.uniform(0.5, 0.9), 0.06, lotus, 10)
    for k in range(4):
        e = kit.empty("balustrade", (0, 0, 0.9), (0, 0, k * math.pi / 2))
        for j in range(9):
            kit.box("post", (-8 + j * 2, -8.3, 0), (0.4, 0.4, 1.1), stone, e, base=True)
        kit.box("rail", (0, -8.3, 0.9), (16.6, 0.35, 0.3), stone, e, base=True)
    p = kit.empty("Pagoda", (0, 0, 0))
    kit.cyl("pillar", (0, 0, 3.6), 1.1, 7.2, stone, 16, p)
    kit.prism("bracket", [(-1.2, -1.2), (1.2, -1.2), (1.2, 1.2), (-1.2, 1.2)], 1.2, wood, z=6.2, parent=p,
              top_scale=2.6)
    kit.box("floor", (0, 0, 7.4), (6.0, 6.0, 0.4), wood, p, base=True)
    kit.box("shrine", (0, 0, 7.8), (4.6, 4.6, 3.2), wood, p, base=True)
    for k in range(4):
        e = kit.empty("shrine_face", (0, 0, 7.8), (0, 0, k * math.pi / 2), p)
        kit.box("lattice", (0, -2.32, 0.6), (3.2, 0.1, 2.0), M.window_glow, e, base=True)
    kit.box("rail_low", (0, 0, 7.8), (6.0, 6.0, 0.6), wood, p, base=True)
    eave_roof(kit, (0, 0, 11.0), 7.6, 7.6, 2.8, tile, p, flare=1.4, top_scale=0.25)
    kit.ico("finial", (0, 0, 14.0), 0.4, kit.mat("finial_gold", "#D7A93B", 0.4), p)
    # the stair up from the front edge of the pond
    for k in range(12):
        kit.box("step", (0, -12.0 + k * 0.6, 0), (2.2, 0.6, 0.6 + k * 0.6), stone, base=True)
    # shade trees and a stone gate
    for x, y in [(-15, 14), (15, 14), (-17, -6), (17, -8), (-8, 18), (8, 19)]:
        kit.tree(x, y, rnd.uniform(1.3, 1.6))
    for sx in (-1, 1):
        kit.box("gate_post", (sx * 3.0, -18.0, 0), (1.0, 1.0, 4.0), stone, base=True)
    kit.box("gate_beam", (0, -18.0, 4.0), (8.0, 1.2, 0.6), stone, base=True)
    eave_roof(kit, (0, -18.0, 4.6), 7.0, 2.0, 1.0, tile, flare=0.6, top_scale=0.3)
    lamps(kit, ((-10, -14), (10, -14)), height=3.5)
    wash(kit, (0, 0, 0), 14, 6, energy=1.1)
