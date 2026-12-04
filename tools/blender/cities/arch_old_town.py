"""Archetype: temperate old town (P1-07). Generic, imitates no real city.

A cobbled market square with a town hall and its clock tower, a fountain,
gabled and hipped houses in warm plaster, café umbrellas and lime trees.
Used for temperate towns and for European towns without a landmark."""
import math

from cities._common import lamps, traffic, wash

EUROPE = ["AL", "AT", "BA", "BE", "BG", "BY", "CH", "CY", "CZ", "DE", "ES", "FR", "GB", "GR", "HR", "HU", "IE",
          "IT", "LU", "MD", "ME", "MK", "MT", "NL", "PL", "PT", "RO", "RS", "SI", "SK", "UA", "XK"]

CITY = {
    "id": "arch_old_town",
    "title": "Old town square",
    "places": [],
    "archetype": True,
    "match": {"anyOf": [{"countries": EUROPE}, {"climate": ["temperate"]}]},
    "lat": 50.0, "lon": 10.0, "tz_hours": 1, "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 16),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    kit.set_walls(["#F1E3C6", "#E7C7A1", "#D9E2D0", "#F2D5C9", "#E9DDB6", "#CFD9E4"])
    cobble = kit.mat("cobbles", "#B9AE9C", 0.9)
    plaster = kit.mat("hall_plaster", "#EFE4CC", 0.8)
    trim = kit.mat("hall_trim", "#C9B48E", 0.8)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("square", (0, -3, 0), (40, 28, 0.08), cobble, base=True)

    # town hall with a clock tower (hero)
    hall = kit.empty("TownHall", (0, 8.0, 0))
    kit.box("hall", (0, 0, 0), (18, 8, 9), plaster, hall, base=True)
    kit.box("plinth", (0, 0, 0), (18.3, 8.3, 1.2), trim, hall, base=True)
    kit.gable("hall_roof", (0, 0, 9), 18.6, 8.6, 4.5, M.terracotta, hall)
    for k in range(5):
        kit.arch("arcade", (-6 + k * 3, -4.05, 1.2), 2.2, 0.3, 0.3, trim, hall, segs=8)
        kit.opening("window", (-6 + k * 3, -4.05, 5.2), 1.2, 2.0, 0.3, M.window_glow, hall)
    tw = kit.empty("ClockTower", (0, 0, 0), parent=hall)
    kit.box("tower", (0, -1.0, 0), (5, 5, 21), plaster, tw, base=True)
    for z in (9, 15):
        kit.box("tower_band", (0, -1.0, z), (5.3, 5.3, 0.4), trim, tw, base=True)
    face = kit.mat("clock_face", "#F7F1DF", 0.4, "#FFE2A6", 2.5, night=True)
    kit.cyl("clock", (0, -3.55, 17.5), 1.6, 0.2, face, 24, tw, (math.pi / 2, 0, 0))
    for a, l in ((math.radians(-60), 1.1), (math.radians(30), 1.4)):
        kit.box("hand", (math.sin(a) * l / 2, -3.7, 17.5 + math.cos(a) * l / 2), (0.15, 0.08, l), M.iron, tw,
                rot=(0, a, 0))
    kit.box("belfry", (0, -1.0, 21), (4.2, 4.2, 3.0), trim, tw, base=True)
    kit.prism("spire", [(-2.6, -3.6), (2.6, -3.6), (2.6, 1.6), (-2.6, 1.6)], 7.5, M.verdigris, z=24, parent=tw,
              top_scale=0.05)

    # fountain
    kit.cyl("basin", (0, -7, 0.4), 3.0, 0.8, M.stone, 24)
    kit.cyl("water", (0, -7, 0.82), 2.6, 0.1, M.water, 24)  # top above the rim: coplanar faces render black
    kit.cyl("column", (0, -7, 1.8), 0.35, 2.6, M.stone, 10)
    kit.ico("finial", (0, -7, 3.3), 0.5, M.gold)

    # houses around the square
    kit.roofed_row(-25.5, -10, 21.0, 7.0, (8, 11), "gable", roof_mat=M.terracotta)
    kit.roofed_row(10, 25.8, 21.0, 7.0, (8, 11), "gable", roof_mat=M.roof)
    for sx in (-1, 1):
        y = -16.0
        while y < 16.0:
            d = rnd.uniform(4.5, 6)
            kit.roofed(sx * 22.6, y + d / 2, 5.4, d - 0.3, rnd.uniform(7, 10), rnd.choice(["gable", "hip"]),
                       roof_mat=rnd.choice([M.terracotta, M.roof]), rot_z=math.pi / 2)
            y += d
    # café umbrellas
    for x, y, c in [(-12, -9, "#C8483A"), (-12, -2, "#F2EDE2"), (12, -9, "#2E6A8F"), (12, -2, "#C8483A")]:
        kit.cyl("pole", (x, y, 1.2), 0.06, 2.4, M.pole, 6)
        kit.cyl("umbrella", (x, y, 2.6), 1.8, 0.6, kit.mat(f"umb_{c}", c, 0.7), 10, r2=0.1)
    for x in (-17, -6, 6, 17):
        kit.tree(x, -15.5, 0.8)
    lamps(kit, ((-8, -13), (8, -13), (-8, 2), (8, 2)), height=4.0)
    wash(kit, (0, 7, 0), 26, 9, energy=0.9)
    traffic(kit, [(-12, 0, "#2E62B5", "car"), (14, 1, "#F2C200", "tram")])
