"""Archetype: tropical megacity (P1-07). Generic, imitates no real city.

A cluster of glass and concrete towers around a small park, an elevated
metro line on pillars, colourful mid-rise blocks, palms, buses and
three-wheelers. Used for large tropical and subtropical cities without a
bespoke landmark."""
import math

from cities._common import lamps, three_wheeler, traffic, wash

CITY = {
    "id": "arch_tropical_city",
    "title": "City centre",
    "places": [],
    "archetype": True,
    # Large cities in hot climates.
    "match": {"anyOf": [
        {"climate": ["tropical"], "minPopulation": 1000000},
        {"climate": ["subtropical"], "minPopulation": 2000000},
    ]},
    "lat": 10.0, "lon": 100.0, "tz_hours": 7, "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.5, 0, 20),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    kit.set_walls(["#F2D7A0", "#E9B8A6", "#A8D5C8", "#F4EEDD", "#C9D8EC", "#F0C987"])
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plaza", (0, -6, 0), (34, 22, 0.06), M.plaza, base=True)
    kit.box("lawn", (0, -9.5, 0.06), (16, 9, 0.05), M.grass, base=True)

    glass_a = kit.mat("tower_glass_a", "#7FA7C9", 0.2)
    glass_b = kit.mat("tower_glass_b", "#9CC6C0", 0.2)
    concrete = kit.mat("tower_concrete", "#E7E3DA", 0.7)
    lit = M.window_glow

    def tower(x, y, w, d, h, glass, crown=None):
        e = kit.empty("tower", (x, y, 0))
        kit.box("core", (0, 0, 0), (w, d, h), glass, e, base=True)
        for z in range(3, int(h), 3):  # floor bands that glow at night
            kit.box("band", (0, 0, z), (w + 0.12, d + 0.12, 0.35), concrete if z % 6 else lit, e, base=True)
        kit.box("cap", (0, 0, h), (w * 0.8, d * 0.8, 1.2), concrete, e, base=True)
        if crown == "spire":
            kit.cyl("spire", (0, 0, h + 1.2 + 4), 0.3, 8, M.steel, 8, e, r2=0.05)
        elif crown == "slant":
            kit.prism("slant", [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)],
                      4.0, glass, loc=(0, 0, h + 1.2), parent=e, top_scale=0.3)
        return e

    tower(-4.0, 6.0, 7, 7, 40, glass_a, "spire")
    tower(5.5, 9.0, 6, 6, 32, glass_b, "slant")
    tower(-12.0, 11.0, 6, 5.5, 26, concrete)
    tower(13.0, 3.0, 5.5, 5.5, 22, glass_a)
    tower(4.0, -0.5, 5, 5, 16, concrete)
    kit.building_row(-25.5, 25.8, 21.5, 7.0, (8, 14))
    y = -16.0
    while y < 15.0:
        d = rnd.uniform(5, 7)
        kit.building(-22.8, y + d / 2, 5.5, d - 0.6, rnd.uniform(6, 11))
        y += d

    # elevated metro on pillars, a train on it
    deck_y, deck_z = -15.0, 7.0
    for x in range(-24, 25, 8):
        kit.box("pier", (x, deck_y, 0), (0.9, 0.9, deck_z), concrete, base=True)
    kit.box("deck", (0, deck_y, deck_z), (52, 3.2, 0.8), concrete, base=True)
    train = kit.empty("metro", (6, deck_y, deck_z + 0.8))
    kit.box("car", (0, 0, 0), (16, 2.6, 2.4), kit.mat("metro_body", "#F4F4F0", 0.4), train, base=True)
    kit.box("stripe", (0, 0, 0.9), (16.05, 2.65, 0.8), kit.mat("metro_stripe", "#1FA37A", 0.5), train, base=True)
    kit.box("glass", (0, 0, 1.55), (15.5, 2.66, 0.55), lit, train, base=True)

    for x, y in [(-14, -10), (-14, -3), (14, -10), (14, -4), (-6, -14), (6, -14), (18, 12), (-18, -16)]:
        kit.palm(x, y, rnd.uniform(0.8, 1.0))
    for x in (-5, 0, 5):
        kit.tree(x, -9.5, 0.8)
    lamps(kit, ((-16, -16.5), (0, -16.5), (16, -16.5)), height=4.5)
    wash(kit, (0, 6, 0), 30, 10, energy=0.8)
    traffic(kit, [(-15, 0, "#E8B12E", "bus"), (12, 1, "#D8343A", "car"), (3, 1, "#F4F1E6", "taxi")])
    three_wheeler(kit, -4, -21.2, 0, "#2F9A62")
    three_wheeler(kit, 20, -23.8, math.pi, "#E7A321")
