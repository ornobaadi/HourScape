"""Guam: Dulce Nombre de Maria Cathedral-Basilica, Hagatna.

Drawn from general knowledge of published photos, shapes and colours
only: the cathedral (1959) on the site of Guam's first church, a white
church with a tall square bell tower at one corner of the front capped
by a pointed red roof, a red-tiled nave roof, arched windows; in front
the Plaza de Espana with the old Spanish stone arches and a row of
latte stones, the ancient Chamorro pillars with cup-shaped capstones;
coconut palms and flame trees. The national scene, placed at Dededo,
the island's largest village. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "hagatna",
    "national_of": "GU",
    "title": "Dulce Nombre de Maria",
    "places": ["dededo-village-gu"],
    "lat": 13.4745, "lon": 144.7514, "tz_hours": 10,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 4, 10),
}


def latte(kit, x, y, h, stone):
    kit.cyl("latte_haligi", (x, y, h / 2), 0.55, h, stone, 8, r2=0.4)
    kit.lathe("latte_tasa", [(0.4, 0.0), (0.9, 0.5), (1.2, 1.0), (0.0, 1.05)], stone, 10, loc=(x, y, h))


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("dulce_white", "#F2EFE8", 0.7)
    trim = kit.mat("dulce_trim", "#D9CFB8", 0.8)
    tile = kit.mat("dulce_tile", "#B5442E", 0.7)
    stone = kit.mat("latte_stone", "#B7AE9C", 0.95)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plaza", (0, -9.0, 0), (36.0, 14.0, 0.06), M.plaza, base=True)

    fy, L, W, H = 0.0, 20.0, 11.0, 9.0
    kit.box("nave", (0, fy + L / 2, 0.06), (W, L, H), white, base=True)
    kit.gable("nave_roof", (0, fy + L / 2, 0.06 + H), L + 0.4, W + 0.8, 3.6, tile, rot=(0, 0, math.pi / 2))
    for k in range(5):
        kit.opening("window", (W / 2 - 0.05, fy + 3.5 + k * 3.4, 2.6), 1.4, 4.0, 0.2, M.window_glow,
                    rot=(0, 0, math.pi / 2), pointed=False)
    kit.box("front", (0, fy - 0.3, 0.06), (W, 0.6, H), white, base=True)
    holder = kit.empty("front_gable", (0, fy, 0.06 + H))
    kit.prism("front_gable", [(-W / 2, 0), (W / 2, 0), (0, 3.6)], 0.6, white, parent=holder, rot=(math.pi / 2, 0, 0))
    kit.box("front_band", (0, fy - 0.65, 6.8), (W, 0.1, 0.4), trim, base=True)
    kit.opening("portal", (-1.0, fy - 0.55, 0.06), 2.6, 4.8, 0.2, M.window_glow, pointed=False)
    kit.opening("front_window", (-1.0, fy - 0.55, 7.6), 1.6, 2.2, 0.2, M.window_glow, pointed=False)
    kit.cyl("gable_cross", (0, fy - 0.3, H + 4.4), 0.08, 1.4, trim, 6)
    # the bell tower at the right corner
    tx, ty = W / 2 - 1.2, fy - 0.6
    kit.box("tower", (tx, ty, 0.06), (4.0, 4.0, 19.0), white, base=True)
    for z in (6.0, 12.0, 19.06):
        kit.box("tower_band", (tx, ty, z), (4.4, 4.4, 0.35), trim, base=True)
    kit.opening("belfry", (tx, ty - 1.95, 14.0), 1.4, 3.4, 0.15, M.dark, pointed=False)
    kit.opening("tower_window", (tx, ty - 1.95, 8.0), 0.9, 2.2, 0.15, M.window_glow, pointed=False)
    kit.cyl("tower_roof", (tx, ty, 19.41 + 2.6), 3.0, 5.2, tile, 4, r2=0.0, rot=(0, 0, math.pi / 4))
    kit.cyl("tower_cross", (tx, ty, 25.6), 0.08, 1.4, trim, 6)

    # Plaza de Espana: the old stone arches and the latte stones
    for k in range(3):
        x = -17.0 + k * 3.6
        kit.box("arch_pier", (x, -6.0, 0.06), (0.9, 1.2, 4.2), stone, base=True)
    for k in range(2):
        kit.arch("plaza_arch", (-15.2 + k * 3.6, -6.0, 2.8), 2.7, 0.5, 1.2, stone)
    kit.box("arch_cap", (-13.4, -6.0, 4.26), (8.2, 1.2, 0.5), stone, base=True)
    for k in range(4):
        latte(kit, 9.0 + k * 2.6, -8.0, 2.4, stone)
        latte(kit, 9.0 + k * 2.6, -11.0, 2.4, stone)
    flame = kit.mat("flame_tree", "#D9472B", 0.85)
    for (x, y) in ((-20, 4), (20, 6)):
        kit.cyl("flame_trunk", (x, y, 1.3), 0.25, 2.6, M.trunk, 6)
        kit.ico("flame_crown", (x, y, 3.6), 2.6, flame, squash=0.55)
    for (x, y) in ((-21, -13), (-10, -14), (4, -14), (21, -13), (-15, 14), (15, 15)):
        kit.palm(x, y, rnd.uniform(1.0, 1.2))
    kit.set_walls(["#F4EFE6", "#E9D9B5", "#CFE6E0", "#F2C9A0"])
    for (x, y) in ((-21.0, 14.0), (21.0, 15.0)):
        kit.building(x, y, 6.0, 6.0, 6.0, rooftop_tank=0.0)
    wash(kit, (0, fy + 1.0, 0.06), 20.0, 10.0, energy=0.22)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-4, -5), (4, -5)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#3E78B8"), (10, 0, "#2B2D33", "van"), (21, 1, "#E8C547")])
