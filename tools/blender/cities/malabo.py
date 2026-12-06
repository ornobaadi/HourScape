"""Malabo: the Cathedral of Santa Isabel.

Drawn from general knowledge of published photos, shapes and colours
only: the neo-Gothic cathedral of Malabo (1897-1916) on the Plaza de la
Independencia, walls of warm sand-yellow with white trim, a front
between two tall towers of about 40 m, each with pointed windows and a
dark pointed spire with corner pinnacles; tall pointed windows down the
nave; palms on the square; the forested volcano Pico Basile rising
behind the town. 1 unit = 1.5 m."""
import math

from cities._common import hill, lamps, traffic, wash

CITY = {
    "id": "malabo",
    "national_of": "GQ",
    "title": "Cathedral of Santa Isabel",
    "places": ["malabo-gq"],
    "lat": 3.7550, "lon": 8.7810, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 5, 12),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    sand = kit.mat("santa_isabel_sand", "#D9B97C", 0.85)
    white = kit.mat("santa_isabel_trim", "#F1ECE2", 0.75)
    spire = kit.mat("santa_isabel_spire", "#4E5258", 0.5)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plaza", (0, -9.0, 0), (34.0, 14.0, 0.06), M.plaza, base=True)
    hill(kit, "pico_basile", 4.0, 25.0, 26.0, 4.0, 22.0, kit.mat("basile_forest", "#3B6E46", 0.95), rough=0.1,
         top=0.08, power=1.4)

    fy, L, W, H = 0.0, 22.0, 11.0, 11.0
    kit.box("nave", (0, fy + L / 2, 0.06), (W, L, H), sand, base=True)
    kit.gable("nave_roof", (0, fy + L / 2, 0.06 + H), L + 0.4, W + 0.6, 4.6, M.roof, rot=(0, 0, math.pi / 2))
    for k in range(5):
        y = fy + 5.0 + k * 3.4
        kit.opening("window", (W / 2 - 0.05, y, 3.0), 1.4, 5.6, 0.2, M.window_glow, rot=(0, 0, math.pi / 2))
        kit.box("buttress", (W / 2 + 0.4, y + 1.7, 0.06), (0.8, 0.9, 9.0), sand, base=True)
    # the front between the towers
    kit.box("front", (0, fy - 0.3, 0.06), (7.0, 0.6, H + 1.0), sand, base=True)
    kit.opening("portal", (0, fy - 0.55, 0.06), 2.6, 5.0, 0.2, M.window_glow)
    kit.opening("rose", (0, fy - 0.55, 6.6), 2.4, 3.2, 0.2, M.window_glow)
    holder = kit.empty("front_gable", (0, fy - 0.3, H + 1.06))
    kit.prism("front_gable", [(-3.5, 0), (3.5, 0), (0, 3.2)], 0.6, white, parent=holder, rot=(math.pi / 2, 0, 0))
    for sx in (-1, 1):
        tx, ty = sx * 6.0, fy + 1.2
        kit.box("tower", (tx, ty, 0.06), (5.0, 5.0, 24.0), sand, base=True)
        for z in (2.0, 9.0, 16.0):
            kit.opening("tower_window", (tx, ty - 2.45, z), 1.4, 4.2, 0.15,
                        M.window_glow if z < 12 else M.dark)
        for z in (8.0, 15.4, 24.06):
            kit.box("tower_band", (tx, ty, z), (5.4, 5.4, 0.4), white, base=True)
        kit.cyl("spire", (tx, ty, 24.46 + 5.0), 2.6, 10.0, spire, 8, r2=0.0, rot=(0, 0, math.pi / 8))
        for px in (-1, 1):
            for py in (-1, 1):
                kit.cyl("pinnacle", (tx + px * 2.2, ty + py * 2.2, 24.46 + 1.2), 0.35, 2.4, white, 6, r2=0.0)
        kit.cyl("tower_cross", (tx, ty, 35.2), 0.08, 1.4, white, 6)

    for (x, y) in ((-15, -13), (-8, -14), (8, -14), (15, -13), (-14, -4), (14, -4)):
        kit.palm(x, y, rnd.uniform(1.0, 1.2))
    kit.set_walls(["#EFE6D2", "#E5D3B3", "#F2EEE4", "#CFE0D8", "#E9B8B2"])
    for (x, y, h) in ((-21.0, -10.0, 6.0), (21.0, -10.0, 6.5), (-20.0, 4.0, 7.0), (20.0, 4.0, 6.0),
                      (-19.0, 15.0, 6.0), (19.0, 15.0, 6.5)):
        kit.roofed(x, y, 7.0, 7.0, h, roof="hip", roof_h=1.4, roof_mat=M.red)
    wash(kit, (0, fy + 1.0, 0.06), 30.0, 10.0, energy=0.25)
    lamps(kit, ((-10, -16.5), (10, -16.5), (-4, -6), (4, -6)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#2B2D33"), (10, 0, "#3E78B8"), (21, 1, "#E8C547", "van")])
