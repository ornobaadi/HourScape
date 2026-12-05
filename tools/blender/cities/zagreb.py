"""Zagreb: St Mark's Church on St Mark's Square, Upper Town.

Drawn from general knowledge of published photos, shapes and colours
only: a small Gothic church with pale walls, a steep roof of glazed
tiles laid in a zigzag pattern with two coats of arms (the red and
white chequer of Croatia with its neighbours on the left, the white
castle of Zagreb on the right), a squat bell tower with a dark pointed
spire, a carved south portal; the long pale fronts of the Parliament
and Banski dvori round the cobbled square, gas lamps. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "zagreb",
    "national_of": "HR",
    "title": "St Mark's Church",
    "places": ["zagreb-hr"],
    "lat": 45.8164, "lon": 15.9737, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 92,
    "target": (1.0, 0, 9),
}


def tiles(kit, slope, cells, x0, s0, size, mats):
    """Lay tile squares on a roof slope (an empty rotated onto it).
    cells: list of strings, top row first; each char picks a material."""
    rows = len(cells)
    for r, line in enumerate(cells):
        for c, ch in enumerate(line):
            if ch == ".":
                continue
            kit.box("roof_tile", (x0 + c * size, s0 + (rows - 1 - r) * size, 0.0), (size * 0.96, size * 0.96, 0.16),
                    mats[ch], parent=slope)


def build(kit):
    M = kit.M
    wall = kit.mat("stmark_wall", "#EEE8DA", 0.8)
    stone = kit.mat("stmark_stone", "#CFC6B3", 0.85)
    red = kit.mat("tile_red", "#B3262A", 0.5)
    white = kit.mat("tile_white", "#F1EEE6", 0.5)
    blue = kit.mat("tile_blue", "#2D5BA6", 0.5)
    base_tile = kit.mat("tile_base", "#7C5A3E", 0.6)
    zig = kit.mat("tile_zig", "#3E6E5A", 0.6)
    gold = kit.mat("tile_gold", "#D8B04A", 0.5)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("square", (0, -1, 0), (52, 34, 0.06), kit.mat("cobbles", "#A59D90", 0.9), base=True)

    # the church: nave with its long side to the camera
    cx, cy = 0.0, 2.0
    W, D, H, RH = 16.0, 9.0, 8.0, 7.0
    kit.box("nave", (cx, cy, 0.06), (W, D, H), wall, base=True)
    kit.box("plinth", (cx, cy, 0.06), (W + 0.3, D + 0.3, 0.8), stone, base=True)
    kit.gable("roof", (cx, cy, H + 0.06), W + 0.6, D + 0.8, RH, base_tile)
    th = math.atan2(RH, (D + 0.8) / 2)
    slope = kit.empty("roof_slope", (cx, cy - (D + 0.8) / 2, H + 0.06), (th, 0, 0))
    run = math.hypot(RH, (D + 0.8) / 2)
    # zigzag band along the eaves
    for i in range(16):
        kit.box("roof_zig", (-7.5 + i * 1.0, 0.7 + (i % 2) * 0.35, 0.0), (0.7, 0.7, 0.14), zig, parent=slope,
                rot=(0, 0, math.pi / 4))
    sz = 0.62
    chequer = ["".join("rw"[(r + c) % 2] for c in range(6)) for r in range(6)]
    left = ["bbbbbb", "bgbbgb", "bbbbbb"] + chequer[:5]
    tiles(kit, slope, left, -6.6, 1.8, sz, {"r": red, "w": white, "b": blue, "g": gold})
    right = ["..ww..", ".wwww.", "wwwwww", "wwddww", "wwddww"]
    tiles(kit, slope, ["rrrrrr", "rrrrrr"] + right + ["rrrrrr"], 2.9, 1.8, sz, {"r": red, "w": white, "d": M.dark})
    # the south portal and windows
    kit.opening("south_portal", (cx - 1.0, cy - D / 2 + 0.05, 0.8), 2.6, 4.6, 0.14, M.dark)
    kit.opening("portal_frame", (cx - 1.0, cy - D / 2 + 0.03, 0.8), 3.6, 5.6, 0.08, stone)
    for x in (-5.5, 4.5):
        kit.opening("church_window", (cx + x, cy - D / 2 + 0.05, 3.2), 1.1, 3.4, 0.12, M.window_glow)
    # the apse at the east end
    kit.cyl("apse", (cx + W / 2 + 1.0, cy, 0.06 + 3.5), 3.2, 7.0, wall, 6)
    kit.cyl("apse_roof", (cx + W / 2 + 1.0, cy, 7.06 + 1.5), 3.6, 3.0, base_tile, 6, r2=0.4)
    # the bell tower behind the east end
    bx, by = cx + W / 2 - 2.5, cy + D / 2 + 2.0
    kit.box("bell_tower", (bx, by, 0.06), (4.0, 4.0, 15.0), wall, base=True)
    kit.opening("belfry", (bx, by - 1.98, 11.0), 1.2, 2.4, 0.12, M.dark, pointed=False)
    kit.cyl("tower_spire", (bx, by, 15.06 + 3.2), 3.0, 6.4, kit.mat("spire_slate", "#3B4148", 0.6), 4, r2=0.0,
            rot=(0, 0, math.pi / 4))
    kit.ico("spire_ball", (bx, by, 21.6), 0.25, M.gold)
    wash(kit, (cx, cy, 0), 15.0, 9.0, energy=0.8)

    # the Parliament (right) and Banski dvori (left) round the square
    for sx, col in ((1, "#E4DDCC"), (-1, "#F2EEE4")):
        m = kit.building_mat(f"square_front_{col}", col)
        kit.box("square_front", (sx * 20.5, 4.0, 0), (9.0, 30, 10.5), m, base=True)
        kit.prism("square_front_roof", [(-4.5, -15), (4.5, -15), (4.5, 15), (-4.5, 15)], 2.2, M.roof,
                  loc=(sx * 20.5, 4.0, 10.5), top_scale=0.7)
    kit.box("back_front", (0, 17.5, 0), (31.4, 7, 10.0), kit.building_mat("back_front", "#E9D9B8"), base=True)
    kit.gable("back_front_roof", (0, 17.5, 10.0), 32.4, 7.4, 3.0, M.terracotta)
    lamps(kit, ((-12, -16.5), (12, -16.5), (-10, -8), (11, -8)), height=4.0)
    traffic(kit, [(-10, 0, "#1F4E8C"), (14, 1, "#E7E2D6")])
