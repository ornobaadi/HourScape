"""Suva: the Government Buildings.

Drawn from general knowledge of published photos, shapes and colours
only: Fiji's colonial Government Buildings (1939) facing Albert Park,
a long two-storey grey-white stone block with arcaded loggias, a
central entrance under a square clock tower with a little cupola, and
a statue of Ratu Sukuna before it; royal palms and rain trees along
Victoria Parade; Suva harbour behind with the hills of Viti Levu beyond.
1 unit = 1.5 m."""
import math

from cities._common import hill, lamps, traffic, wash

CITY = {
    "id": "suva",
    "national_of": "FJ",
    "title": "Government Buildings",
    "places": ["suva-fj"],
    "lat": -18.1416, "lon": 178.4419, "tz_hours": 12,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 4, 9),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    stone = kit.mat("suva_stone", "#D3CFC6", 0.85)
    trim = kit.mat("suva_trim", "#EEEBE3", 0.75)
    roof = kit.mat("suva_roof", "#7A5A4E", 0.7)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("lawn", (0, -10.0, 0), (44.0, 12.0, 0.06), kit.mat("albert_park", "#6FAE5A", 0.95), base=True)
    kit.box("harbour", (0, 22.0, 0), (52, 8.0, 0.07), kit.mat("suva_harbour", "#3489B0", 0.12), base=True)
    hill(kit, "viti_levu", -8.0, 26.0, 26.0, 2.0, 9.0, kit.mat("fj_hills", "#4C7E52", 0.95), rough=0.2, top=0.3)

    fy, W, D, H = -2.0, 40.0, 10.0, 9.0
    kit.box("block", (0, fy + D / 2, 0.06), (W, D, H), stone, base=True)
    kit.box("cornice", (0, fy + D / 2, H + 0.06), (W + 0.4, D + 0.4, 0.5), trim, base=True)
    kit.prism("roof", [(-W / 2, -D / 2), (W / 2, -D / 2), (W / 2, D / 2), (-W / 2, D / 2)], 2.4, roof,
              loc=(0, fy + D / 2, H + 0.56), top_scale=0.7)
    for row, z in enumerate((0.06, 4.6)):   # arcaded loggias, two storeys
        for k in range(16):
            x = -W / 2 + 1.6 + k * (W - 3.2) / 15
            if abs(x) < 4.0:
                continue
            kit.opening("loggia", (x, fy + 0.05, z + 0.5), 1.4, 3.4, 0.2, M.dark if row == 0 else M.window_glow,
                        pointed=False)
    kit.box("string_course", (0, fy - 0.1, 4.4), (W, 0.25, 0.3), trim, base=True)
    # the centre: a pedimented entrance and the clock tower
    kit.box("centre", (0, fy - 0.8, 0.06), (8.0, 1.6, H + 1.0), trim, base=True)
    holder = kit.empty("pediment", (0, fy - 0.8, H + 1.06))
    kit.prism("pediment", [(-4.2, 0), (4.2, 0), (0, 2.0)], 1.6, trim, parent=holder, rot=(math.pi / 2, 0, 0))
    for sx in (-3, -1, 1, 3):
        kit.cyl("column", (sx * 0.9, fy - 1.9, 0.06 + 3.4), 0.3, 6.8, trim, 10)
    kit.opening("entrance", (0, fy - 1.55, 0.06), 2.2, 4.4, 0.2, M.window_glow, pointed=False)
    tx, ty = 0.0, fy + 3.0
    kit.box("clock_tower", (tx, ty, H), (4.6, 4.6, 8.0), stone, base=True)
    kit.box("tower_cornice", (tx, ty, H + 8.0), (5.0, 5.0, 0.4), trim, base=True)
    kit.cyl("clock_face", (tx, ty - 2.35, H + 5.6), 1.2, 0.1, kit.mat("clock_face", "#F4EFE2", 0.4), 18,
            rot=(math.pi / 2, 0, 0))
    kit.box("cupola", (tx, ty, H + 8.4), (2.4, 2.4, 2.0), trim, base=True)
    kit.dome("cupola_dome", (tx, ty, H + 10.4), 1.4, roof, h=1.6, segs=12)
    kit.cyl("flagpole", (tx, ty, H + 13.0), 0.06, 2.4, M.pole, 6)
    # Ratu Sukuna's statue on the lawn
    kit.box("statue_plinth", (0, -11.0, 0.06), (2.0, 2.0, 2.4), M.stone, base=True)
    kit.cyl("statue", (0, -11.0, 2.46 + 1.2), 0.45, 2.4, kit.mat("bronze", "#5A4A3A", 0.5), 10)
    kit.ico("statue_head", (0, -11.0, 5.1), 0.35, kit.mat("bronze", "#5A4A3A", 0.5))
    for x in (-21, -14, -7, 7, 14, 21):
        kit.palm(x, -15.5, rnd.uniform(1.15, 1.3), lean=0.03)
    for (x, y) in ((-22, 14), (-12, 15), (12, 15), (22, 14)):
        kit.tree(x, y, rnd.uniform(1.3, 1.5))
    wash(kit, (0, fy, 0.06), 18.0, 18.0, energy=0.22)
    lamps(kit, ((-10, -16.5), (10, -16.5), (-4, -6), (4, -6)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#3E78B8", "bus"), (12, 0, "#2B2D33"), (21, 1, "#E8C547")])
