"""Bangui: Notre-Dame Cathedral.

Drawn from general knowledge of published photos, shapes and colours
only: the Catholic cathedral of Bangui (1937), built of warm red brick,
a broad front with a single tall square bell tower over the doorway,
narrow round-headed windows and pale trim bands, a pitched roof of grey
sheet; avenues of mango and flame trees around it; the wide Ubangi
river beyond and the low green hills of the Congo shore. 1 unit = 1.5 m."""
import math

from cities._common import hill, lamps, traffic, wash

CITY = {
    "id": "bangui",
    "national_of": "CF",
    "title": "Notre-Dame of Bangui",
    "places": ["bangui-cf"],
    "lat": 4.3612, "lon": 18.5550, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 4, 9),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    brick = kit.mat("bangui_brick", "#A8553A", 0.9)
    trim = kit.mat("bangui_trim", "#E3D3B8", 0.85)
    sheet = kit.mat("bangui_roof", "#7D8288", 0.6)
    river = kit.mat("ubangi", "#6E8E86", 0.15)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("forecourt", (0, -9.0, 0), (26.0, 14.0, 0.06), kit.mat("laterite", "#C68B5E", 0.95), base=True)
    kit.box("river", (0, 21.0, 0), (52, 10.0, 0.07), river, base=True)
    hill(kit, "congo_shore", 0.0, 26.0, 30.0, 2.0, 5.0, kit.mat("cg_green", "#4E7E4A", 0.95), rough=0.2, top=0.4)

    fy, L, W, H = 0.0, 20.0, 12.0, 8.0
    kit.box("nave", (0, fy + L / 2, 0.06), (W, L, H), brick, base=True)
    kit.gable("nave_roof", (0, fy + L / 2, 0.06 + H), L + 0.4, W + 1.0, 4.2, sheet, rot=(0, 0, math.pi / 2))
    for k in range(5):
        y = fy + 4.0 + k * 3.2
        kit.opening("window", (W / 2 - 0.05, y, 2.0), 1.0, 4.0, 0.2, M.window_glow, rot=(0, 0, math.pi / 2),
                    pointed=False)
    for z in (3.0, 6.0):
        kit.box("trim_band", (0, fy + L / 2, z), (W + 0.1, L + 0.1, 0.25), trim, base=True)
    # the front: gable wall, door, the tower rising from its middle
    kit.box("front", (0, fy - 0.3, 0.06), (W + 0.6, 0.6, H), brick, base=True)
    holder = kit.empty("front_gable", (0, fy, 0.06 + H))
    kit.prism("front_gable", [(-W / 2 - 0.3, 0), (W / 2 + 0.3, 0), (0, 4.4)], 0.6, brick, parent=holder,
              rot=(math.pi / 2, 0, 0))
    for sx in (-1, 1):
        kit.opening("side_door", (sx * 4.2, fy - 0.55, 0.06), 1.4, 3.2, 0.2, M.dark, pointed=False)
        kit.opening("front_window", (sx * 4.2, fy - 0.55, 4.4), 1.0, 2.6, 0.2, M.window_glow, pointed=False)
    tx, ty = 0.0, fy - 1.4
    kit.box("tower", (tx, ty, 0.06), (4.4, 3.4, 21.0), brick, base=True)
    kit.opening("main_door", (tx, ty - 1.65, 0.06), 2.0, 4.0, 0.2, M.window_glow, pointed=False)
    kit.opening("tower_window", (tx, ty - 1.65, 7.0), 1.0, 3.0, 0.2, M.window_glow, pointed=False)
    kit.opening("belfry", (tx, ty - 1.65, 14.5), 1.4, 3.6, 0.2, M.dark, pointed=False)
    for z in (5.8, 12.6, 20.4):
        kit.box("tower_band", (tx, ty, z), (4.7, 3.7, 0.35), trim, base=True)
    kit.prism("tower_cap", [(-2.5, -2.0), (2.5, -2.0), (2.5, 2.0), (-2.5, 2.0)], 3.6, sheet, loc=(tx, ty, 21.06),
              top_scale=0.1)
    kit.cyl("tower_cross", (tx, ty, 25.4), 0.08, 1.4, trim, 6)

    # mango and flame trees, the avenue, small houses
    flame = kit.mat("flame_tree", "#D9472B", 0.85)
    for (x, y) in ((-13, -14), (-6, -14), (6, -14), (13, -14)):
        kit.tree(x, y, rnd.uniform(1.0, 1.15))
    for (x, y) in ((-17, -4), (17, -4)):
        kit.cyl("flame_trunk", (x, y, 1.3), 0.25, 2.6, M.trunk, 6)
        kit.ico("flame_crown", (x, y, 3.6), 2.6, flame, squash=0.55)
    for (x, y) in ((-17, 8), (17, 9), (-20, 15), (20, 15)):
        kit.tree(x, y, rnd.uniform(1.2, 1.4))
    kit.set_walls(["#EFE6D2", "#E5D3B3", "#D9C2A0", "#CFE0D8"])
    for (x, y) in ((-22.0, -11.0), (22.0, -11.0)):
        kit.roofed(x, y, 6.0, 6.0, 4.5, roof="hip", roof_h=1.2, roof_mat=sheet)
    kit.boat(-12.0, 21.0, 0.1, 8.0, "#5B3A29", cabin=False)
    wash(kit, (0, fy, 0.06), 22.0, 10.0, energy=0.3)
    lamps(kit, ((-9, -16.5), (9, -16.5), (-4, -6), (4, -6)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#E8C547", "van"), (10, 0, "#2B2D33"), (21, 1, "#3E9E5B")])
