"""Bridgetown: the Parliament Buildings.

Drawn from general knowledge of published photos, shapes and colours
only: the neo-Gothic Parliament of Barbados (1870s) in pale grey coral
stone, two ranges with pointed-arched windows, battlemented parapets and
slate roofs; a square clock tower with corner pinnacles and a pyramid
spire; National Heroes Square in front, and the Careenage with its
fishing boats beside. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "bridgetown",
    "national_of": "BB",
    "title": "Parliament Buildings",
    "places": ["bridgetown-bb"],
    "lat": 13.0975, "lon": -59.6145, "tz_hours": -4,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 3, 9),
}


def gothic_range(kit, cx, cy, w, d, h, stone, trim, roof):
    kit.box("range", (cx, cy + d / 2, 0.06), (w, d, h), stone, base=True)
    kit.gable("range_roof", (cx, cy + d / 2, 0.06 + h), w - 0.4, d - 0.4, 2.4, roof)
    for k in range(int(w / 1.4)):   # battlements along the front
        kit.box("merlon", (cx - w / 2 + 0.5 + k * 1.4, cy + 0.2, 0.06 + h), (0.7, 0.4, 0.8), stone, base=True)
    for row, z in enumerate((1.0, 0.06 + h * 0.52)):
        n = int(w / 2.6)
        for k in range(n):
            x = cx - w / 2 + w / n * (k + 0.5)
            kit.opening("gothic_window", (x, cy + 0.05, z), 1.1, 2.6, 0.2, kit.M.window_glow if row else kit.M.dark)
            kit.box("hood", (x, cy - 0.12, z + 2.7), (1.5, 0.2, 0.2), trim, base=True)


def build(kit):
    M, rnd = kit.M, kit.rnd
    stone = kit.mat("coral_stone", "#C9C6BC", 0.85)
    trim = kit.mat("coral_trim", "#E8E4DA", 0.7)
    roof = kit.mat("parliament_slate", "#5B6670", 0.65)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("careenage", (-17.0, -7.0, 0), (18.0, 16.0, 0.07), kit.mat("careenage", "#3F8EA8", 0.12), base=True)
    kit.box("careenage_wall", (-17.0, -15.2, 0), (18.0, 0.6, 0.6), M.stone, base=True)
    kit.box("careenage_wall", (-7.8, -7.0, 0), (0.6, 16.6, 0.6), M.stone, base=True)
    kit.box("square", (4.0, -9.0, 0), (22.0, 12.0, 0.06), M.plaza, base=True)

    gothic_range(kit, 4.0, 2.0, 22.0, 8.0, 8.0, stone, trim, roof)      # west wing, facing the square
    gothic_range(kit, -15.0, 9.0, 14.0, 7.0, 7.0, stone, trim, roof)    # east wing, behind the water
    # the clock tower at the corner
    tx, ty = -8.0, 4.0
    kit.box("clock_tower", (tx, ty, 0.06), (4.2, 4.2, 15.0), stone, base=True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.cyl("pinnacle", (tx + sx * 2.0, ty + sy * 2.0, 15.06 + 1.2), 0.3, 2.4, trim, 6, r2=0.05)
    kit.box("tower_parapet", (tx, ty, 15.06), (4.6, 4.6, 0.6), trim, base=True)
    kit.prism("tower_spire", [(-1.9, -1.9), (1.9, -1.9), (1.9, 1.9), (-1.9, 1.9)], 5.0, roof, loc=(tx, ty, 15.66),
              top_scale=0.05)
    for z in (11.8,):
        kit.cyl("clock", (tx, ty - 2.13, z), 1.1, 0.1, kit.mat("clock_face", "#F4EFE2", 0.4), 20,
                rot=(math.pi / 2, 0, 0))
    kit.opening("tower_window", (tx, ty - 2.05, 6.0), 1.2, 3.0, 0.15, M.window_glow)
    kit.opening("tower_door", (tx, ty - 2.05, 0.06), 1.6, 3.2, 0.15, M.dark)

    # National Heroes Square: the obelisk and fountain, palms
    kit.box("obelisk_base", (6.0, -9.0, 0.06), (1.8, 1.8, 1.0), trim, base=True)
    kit.cyl("obelisk", (6.0, -9.0, 1.06 + 3.0), 0.7, 6.0, trim, 4, r2=0.2, rot=(0, 0, math.pi / 4))
    kit.cyl("fountain", (-1.0, -9.0, 0.4), 2.0, 0.7, trim, 20)
    kit.cyl("fountain_water", (-1.0, -9.0, 0.76), 1.7, 0.04, M.water, 20)
    for (x, y) in ((14, -12), (-4, -14), (16, -4), (12, -14)):
        kit.palm(x, y, rnd.uniform(0.9, 1.05))
    for (x, y, yaw, col) in ((-21, -11, 0.3, "#F2F0EA"), (-14, -3, -0.2, "#3E78B8"), (-20, -1, 0.1, "#E8C547")):
        kit.boat(x, y, yaw, 5.0, col)
    kit.set_walls(["#F3E7C6", "#EBC0B5", "#C9D3E0", "#F1DFA0", "#B9D7C7"])
    for (x, y, h) in ((21.0, -8.0, 6.0), (21.0, 4.0, 9.0), (14.0, 19.0, 10.0), (2.0, 19.0, 9.0), (-12.0, 20.0, 8.0)):
        kit.roofed(x, y, 7.0, 7.0, h, roof="hip", roof_h=1.4, roof_mat=roof)
    wash(kit, (0.0, 4.0, 0.06), 12.0, 10.0, energy=0.25)
    lamps(kit, ((-4, -16.5), (10, -16.5), (-5, -5), (13, -5)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-2, 1, "#2E5E9E", "bus"), (12, 0, "#E8C547"), (22, 1, "#2B2D33")])
