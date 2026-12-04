"""Xi'an: the Bell Tower (1384), in the middle of the city's main crossroads.

Checked against a Wikipedia photo (4 Dec 2026): a big square grey-brick
base with an arched tunnel through each side and a balustraded terrace on
top, carrying a wooden tower of red columns and lattice walls under three
tiers of green-glazed roofs with upturned eaves (the top one a pyramid
with a gilded finial). Published: base 35.5 m square, 8.6 m high; total
36 m. 1 unit = 1.2 m."""
import math

from cities._common import eave_roof, lamps, traffic, wash

CITY = {
    "id": "xian",
    "title": "Bell Tower of Xi'an",
    "places": ["xian-cn"],
    "lat": 34.2611, "lon": 108.9423, "tz_hours": 8,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (2.5, 0, 15),
}

S = 1 / 1.2


def build(kit):
    M, rnd = kit.M, kit.rnd
    brick = kit.mat("xian_brick", "#9C9C98", 0.9)
    red = kit.mat("xian_red", "#A3262A", 0.7)
    green = kit.mat("xian_green_tile", "#2E7A5E", 0.5)
    gold = kit.mat("xian_gold", "#D7A93B", 0.35)
    kit.set_walls(["#E6DECE", "#D9D3C6", "#EFE7D6", "#CFCAC0"])
    kit.diorama(52)
    kit.box("roundabout", (0, 0, 0), (52, 52, 0.06), M.road, base=True)
    kit.cyl("island", (0, 0, 0.15), 17.0, 0.3, M.grass, 40)
    b = kit.empty("BellTower", (0, 0, 0.3))
    W, Hb = 30 * S * 0.8, 8.6 * S
    kit.box("base", (0, 0, 0), (W, W, Hb), brick, b, base=True)
    for k in range(4):
        e = kit.empty("tunnel", (0, 0, 0), (0, 0, k * math.pi / 2), b)
        kit.opening("tunnel", (0, -W / 2 + 0.15, 0), 3.4, 5.0, 0.4, M.dark, e, pointed=False)
    kit.box("parapet", (0, 0, Hb), (W + 0.3, W + 0.3, 0.8), brick, b, base=True)
    kit.box("terrace_rail", (0, 0, Hb + 0.8), (W - 1, W - 1, 0.5), kit.mat("rail_stone", "#D9D3C6", 0.8), b, base=True)
    z = Hb + 0.8
    kit.box("hall", (0, 0, z), (12, 12, 4.5), red, b, base=True)
    for k in range(4):  # lattice walls glow at night
        e = kit.empty("hall_face", (0, 0, z), (0, 0, k * math.pi / 2), b)
        kit.box("lattice", (0, -6.05, 0.6), (9, 0.1, 3.0), M.window_glow, e, base=True)
    eave_roof(kit, (0, 0, z + 4.5), 17, 17, 2.4, green, b, flare=1.8, top_scale=0.62)
    kit.box("upper", (0, 0, z + 6.9), (10, 10, 3.2), red, b, base=True)
    eave_roof(kit, (0, 0, z + 10.1), 15, 15, 2.2, green, b, flare=1.6, top_scale=0.6)
    kit.box("top_room", (0, 0, z + 12.3), (8, 8, 2.4), red, b, base=True)
    eave_roof(kit, (0, 0, z + 14.7), 13, 13, 6.0, green, b, flare=1.6, top_scale=0.04)
    kit.cyl("finial", (0, 0, z + 21.5), 0.4, 1.6, gold, 10, b)
    kit.ico("finial_ball", (0, 0, z + 22.6), 0.55, gold, b)
    for sx in (-1, 1):  # city blocks at the corners of the crossroads
        for sy in (-1, 1):
            kit.building(sx * 21.5, sy * 21.5, 8, 8, rnd.uniform(8, 14), rooftop_tank=0.2)
    traffic(kit, [(-14, 0, "#2E62B5", "car"), (12, 1, "#F2C200", "taxi"), (0, 0, "#C8343A", "bus")])
    lamps(kit, ((-18, -15), (18, -15), (-18, 15), (18, 15)), height=5.0)
    wash(kit, (0, 0, 0.3), 30, 14, energy=1.1)
