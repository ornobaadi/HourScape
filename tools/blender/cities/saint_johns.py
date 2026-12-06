"""Saint John's, Antigua: St John's Cathedral.

Drawn from general knowledge of published photos, shapes and colours
only: the Anglican cathedral (1845-48) on its rise above the town, a
long nave of pale grey stone under a grey roof; two tall baroque towers
at the west front, each topped by an octagonal stage and a silvery
cupola; round-headed windows; a churchyard with palms and white
tombs; brightly painted wooden houses on the streets below.
1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "saint_johns",
    "national_of": "AG",
    "title": "St John's Cathedral",
    "places": ["saint-johns-ag"],
    "lat": 17.1197, "lon": -61.8431, "tz_hours": -4,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 4, 10),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    stone = kit.mat("stjohns_stone", "#BDB8AE", 0.85)
    trim = kit.mat("stjohns_trim", "#D9D4C8", 0.8)
    roof = kit.mat("stjohns_roof", "#6E747C", 0.6)
    silver = kit.mat("stjohns_cupola", "#C3C9CF", 0.3)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("mound", (0, 4.0, 0), (34.0, 30.0, 1.2), kit.mat("churchyard", "#7DAA5C", 0.95), base=True)
    kit.box("steps", (0, -12.0, 0), (6.0, 2.0, 0.6), M.stone, base=True)
    kit.box("path", (0, -6.0, 1.2), (4.0, 10.0, 0.06), M.plaza, base=True)
    g = 1.2

    fy, L, W, H = -1.0, 22.0, 11.0, 8.5
    kit.box("nave", (0, fy + L / 2, g), (W, L, H), stone, base=True)
    kit.gable("nave_roof", (0, fy + L / 2 + 0.6, g + H), L + 0.4, W + 0.8, 4.2, roof, rot=(0, 0, math.pi / 2))
    for k in range(5):
        y = fy + 6.0 + k * 3.4
        kit.opening("window", (W / 2 - 0.05, y, g + 2.5), 1.4, 3.6, 0.2, M.window_glow, rot=(0, 0, math.pi / 2),
                    pointed=False)
    for sx in (-1, 1):   # transepts
        kit.box("transept", (sx * (W / 2 + 2.0), fy + 14.0, g), (4.0, 6.0, 7.0), stone, base=True)
    # west front between the towers
    kit.box("front", (0, fy - 0.3, g), (6.0, 0.6, H + 1.0), trim, base=True)
    kit.opening("door", (0, fy - 0.55, g), 2.4, 4.4, 0.2, M.window_glow, pointed=False)
    kit.opening("rose", (0, fy - 0.55, g + 5.6), 1.8, 2.4, 0.2, M.window_glow, pointed=False)
    holder = kit.empty("front_pediment", (0, fy - 0.3, g + H + 1.0))
    kit.prism("pediment", [(-3.2, 0), (3.2, 0), (0, 2.2)], 0.6, trim, parent=holder, rot=(math.pi / 2, 0, 0))
    for sx in (-1, 1):
        tx = sx * 5.6
        kit.box("tower", (tx, fy + 1.4, g), (4.6, 4.6, 16.0), stone, base=True)
        for z in (5.0, 10.4):
            kit.opening("tower_window", (tx, fy - 0.85, g + z), 1.2, 2.8, 0.15,
                        M.window_glow if z > 8 else M.dark, pointed=False)
        kit.box("tower_cornice", (tx, fy + 1.4, g + 16.0), (5.2, 5.2, 0.5), trim, base=True)
        kit.cyl("octagon", (tx, fy + 1.4, g + 16.5 + 1.8), 1.9, 3.6, trim, 8, rot=(0, 0, math.pi / 8))
        for k in range(8):
            a = math.pi / 8 + k * math.pi / 4
            kit.opening("oct_louvre", (tx + 1.75 * math.cos(a), fy + 1.4 + 1.75 * math.sin(a), g + 17.2), 0.6,
                        1.8, 0.15, M.dark, rot=(0, 0, a + math.pi / 2), pointed=False)
        kit.dome("cupola", (tx, fy + 1.4, g + 20.1), 2.0, silver, h=2.6, segs=16)
        kit.cyl("lantern", (tx, fy + 1.4, g + 22.7 + 0.6), 0.45, 1.2, silver, 8)
        kit.cyl("cross", (tx, fy + 1.4, g + 24.4), 0.08, 1.4, M.iron, 6)

    # churchyard: white tombs, palms
    white = kit.mat("tomb_white", "#E8E4DA", 0.8)
    for (x, y) in ((-12, -6), (-10, -2), (-13, 2), (10, -6), (12, -3), (11, 1), (-8, -8), (8, -9)):
        kit.box("tomb", (x, y, g), (1.0, 2.0, 0.6), white, base=True)
    for (x, y) in ((-15, -10), (15, -10), (-15, 12), (15, 14)):
        kit.palm(x, y, rnd.uniform(0.95, 1.1))
    kit.set_walls(["#F2C14E", "#7FC8C2", "#EE8F7B", "#B5D99C", "#F4EFE6"])
    for (x, y, h) in ((-22.0, -12.0, 4.5), (22.0, -12.0, 5.0), (-22.0, 4.0, 5.0), (22.0, 6.0, 4.5),
                      (-21.0, 18.0, 5.5), (21.0, 19.0, 5.0)):
        kit.roofed(x, y, 6.0, 6.0, h, roof="hip", roof_h=1.4, roof_mat=M.red)
    wash(kit, (0, fy + 2.0, g), 22.0, 12.0, energy=0.22)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-3, -8), (3, -8)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#3E78B8", "van"), (10, 0, "#E8C547"), (21, 1, "#C9302C")])
