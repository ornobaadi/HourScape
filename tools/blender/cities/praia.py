"""Praia, Cabo Verde: the Plateau.

Drawn from general knowledge of published photos, shapes and colours
only: the old town of Praia on its flat-topped plateau above the bay,
steep cliffs of brown volcanic rock below it; on top the white church
of Nossa Senhora da Graca with its pale yellow trim and bell tower, and
the colonial houses of the Plateau in pastel colours with tiled roofs;
the beach of Gamboa and the Atlantic below, palms and dry hills.
1 unit = 2 m."""
import math

from cities._common import lamps

CITY = {
    "id": "praia",
    "national_of": "CV",
    "title": "Plateau of Praia",
    "places": ["praia-cv"],
    "lat": 14.9177, "lon": -23.5092, "tz_hours": -1,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 4, 11),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    cliff = kit.mat("praia_cliff", "#7A6250", 0.95)
    cliff2 = kit.mat("praia_cliff_dark", "#5E4C40", 0.95)
    white = kit.mat("graca_white", "#F1EEE6", 0.7)
    yellow = kit.mat("graca_yellow", "#E9C66A", 0.75)
    sea = kit.mat("cv_sea", "#2B88B5", 0.12)
    sand = kit.mat("gamboa_sand", "#E4D2A8", 0.95)
    kit.diorama(52)
    kit.box("ground", (0, 0, 0), (52, 52, 0.04), kit.mat("dry_ground", "#B99E78", 0.95), base=True)
    kit.box("sea", (0, -21.0, 0), (52, 10.0, 0.07), sea, base=True)
    kit.box("beach", (0, -14.5, 0), (52, 3.0, 0.12), sand, base=True)
    kit.box("beach_road", (0, -11.5, 0), (52, 3.0, 0.1), M.road, base=True)

    # the plateau: a mesa of rock with a ragged cliff face
    P = 8.0
    pts = [(-20, -8.0), (-12, -9.0), (-4, -8.5), (5, -9.2), (13, -8.4), (20, -8.8), (20, 14.0), (-20, 14.0)]
    kit.prism("plateau", pts, P, cliff, top_scale=0.98)
    for k in range(14):   # buttress ribs of darker rock down the cliff
        x = -19.0 + k * 2.9
        kit.prism("cliff_rib", [(x - 0.8, -9.6), (x + 0.8, -9.6), (x + 0.6, -8.0), (x - 0.6, -8.0)], P * 0.95,
                  cliff2, top_scale=0.5)
    kit.box("plateau_top", (0, 3.0, P), (40.0, 22.0, 0.08), M.plaza, base=True)
    kit.box("ramp", (-23.0, -4.0, 0.0), (4.0, 14.0, 0.3), M.road, base=True)
    for k in range(10):
        kit.box("stair", (23.0, -8.0 + k * 1.4, 0.0), (3.0, 1.4, (k + 1) * P / 10), M.stone, base=True)

    # Nossa Senhora da Graca on the square
    fy = 1.0
    kit.box("church", (0, fy + 6.0, P), (9.0, 12.0, 6.0), white, base=True)
    kit.gable("church_roof", (0, fy + 6.0, P + 6.0), 12.4, 9.6, 2.6, M.terracotta, rot=(0, 0, math.pi / 2))
    kit.box("facade", (0, fy - 0.3, P), (9.6, 0.6, 7.2), white, base=True)
    for sx in (-1, 1):
        kit.box("pilaster", (sx * 4.5, fy - 0.65, P), (0.7, 0.2, 7.2), yellow, base=True)
    holder = kit.empty("facade_gable", (0, fy, P + 7.2))
    kit.prism("facade_gable", [(-4.8, 0), (4.8, 0), (0, 2.6)], 0.6, white, parent=holder, rot=(math.pi / 2, 0, 0))
    kit.box("cornice", (0, fy - 0.35, P + 7.0), (10.0, 0.8, 0.3), yellow, base=True)
    kit.opening("door", (0, fy - 0.55, P), 2.0, 3.6, 0.2, M.window_glow, pointed=False)
    kit.opening("choir_window", (0, fy - 0.55, P + 4.6), 1.2, 1.8, 0.2, M.window_glow, pointed=False)
    tx = 6.4
    kit.box("bell_tower", (tx, fy + 1.0, P), (3.2, 3.2, 12.0), white, base=True)
    kit.box("tower_trim", (tx, fy + 1.0, P + 12.0), (3.6, 3.6, 0.4), yellow, base=True)
    kit.opening("belfry", (tx, fy - 0.55, P + 8.6), 1.2, 2.2, 0.15, M.dark, pointed=False)
    kit.prism("tower_cap", [(-1.7, -1.7), (1.7, -1.7), (1.7, 1.7), (-1.7, 1.7)], 2.4, M.terracotta,
              loc=(tx, fy + 1.0, P + 12.4), top_scale=0.1)

    # pastel colonial houses round the square
    kit.set_walls(["#F2C9A0", "#A9D3CC", "#F1DFA0", "#E9B8B2", "#C9D3E0", "#F4EFE6"])
    for (x, y) in ((-16.5, -4.0), (-10.5, -4.0), (11.5, -4.0), (17.0, -4.0), (-16.5, 4.0), (-10.0, 6.0),
                   (16.5, 5.0), (-15.0, 11.0), (15.0, 11.5)):
        m = rnd.choice(M.buildings)
        h = rnd.uniform(4.0, 6.0)
        kit.box("house", (x, y, P), (5.2, 5.6, h), m, base=True)
        kit.prism("house_roof", [(-2.8, -3.0), (2.8, -3.0), (2.8, 3.0), (-2.8, 3.0)], 1.4, M.terracotta,
                  loc=(x, y, P + h), top_scale=0.3)
        for k in range(2):
            kit.box("window", (x - 1.2 + k * 2.4, y - 2.85, P + 1.2), (0.9, 0.1, 1.6), M.window_glow, base=True)
    for (x, y) in ((-5, -6), (4, -6.5), (-21, -13.5), (-7, -13.5), (8, -13.5), (20, -13.5)):
        z = P if y > -8 else 0
        if z:
            kit.cyl("palm_trunk", (x, y, P + 2.6), 0.18, 5.2, M.trunk, 6)
            kit.ico("palm_crown", (x, y, P + 5.4), 1.4, M.leaves[1], squash=0.5)
        else:
            kit.palm(x, y, rnd.uniform(0.95, 1.1))
    for (x, y) in ((-6, -7.0), (6, -7.0), (-16, -7.5), (16, -7.5)):
        kit.lamp(x, y, height=P + 4.0)
    lamps(kit, ((-14, -10.5), (14, -10.5)), height=4.5)
    kit.boat(-12.0, -21.0, 0.2, 6.0, "#3E78B8", cabin=False)
    kit.boat(10.0, -22.0, -0.3, 5.0, "#E8C547", cabin=False)
    kit.vehicle(-10.0, -11.0, 0, "#F2F0EA")
    kit.vehicle(8.0, -12.2, math.pi, "#2A9D8F", "van")
