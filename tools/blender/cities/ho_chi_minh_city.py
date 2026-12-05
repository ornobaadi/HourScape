"""Ho Chi Minh City: Notre-Dame Cathedral Basilica of Saigon (1880).

Checked against a Wikipedia photo (4 Dec 2026): red brick facade (bricks
from Marseille), two square bell towers ending in steep grey spires with
crosses (58 m), a central gable with a rose window, round-arched doors and
windows, and the white statue of the Virgin Mary on a plinth in the
roundabout garden in front. Proportions estimated. 1 unit = 1.2 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "ho_chi_minh_city",
    "title": "Notre-Dame Cathedral Basilica",
    "places": ["ho-chi-minh-city-vn"],
    "lat": 10.7798, "lon": 106.6990, "tz_hours": 7,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.5, 0, 20),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    brick = kit.mat("saigon_brick", "#B5583E", 0.85)
    trim = kit.mat("saigon_trim", "#D9C7A8", 0.8)
    slate = kit.mat("saigon_slate", "#5E6572", 0.5)
    kit.set_walls(["#F2E6C8", "#EBD7B9", "#DDE6E0", "#F4EFE6"])
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    c = kit.empty("Cathedral", (0, 8.0, 0))
    kit.box("nave", (0, 6, 0), (12, 22, 14), brick, c, base=True)
    kit.gable("nave_roof", (0, 6, 14), 22.6, 12.6, 5.0, slate, c, rot=(0, 0, math.pi / 2))
    kit.box("front", (0, -5, 0), (13, 2.4, 17), brick, c, base=True)
    kit.mesh("front_gable", [(-6.5, -6.2, 17), (6.5, -6.2, 17), (0, -6.2, 21), (-6.5, -3.8, 17), (6.5, -3.8, 17),
                             (0, -3.8, 21)], [[0, 1, 2], [5, 4, 3], [0, 3, 4, 1], [1, 4, 5, 2], [2, 5, 3, 0]], brick, c)
    kit.cyl("rose", (0, -6.25, 14.0), 2.0, 0.2, M.window_glow, 20, c, (math.pi / 2, 0, 0))
    kit.cyl("rose_ring", (0, -6.3, 14.0), 2.3, 0.15, trim, 20, c, (math.pi / 2, 0, 0))
    for k in (-3.6, 0, 3.6):
        kit.opening("door", (k, -6.1, 0), 2.0 if k == 0 else 1.6, 4.6 if k == 0 else 3.8, 0.3, M.window_glow, c,
                    pointed=False)
    for z in (5.5, 10.5, 15.5):
        kit.box("band", (0, -6.25, z), (13.2, 0.3, 0.4), trim, c, base=True)
    for sx in (-1, 1):  # bell towers with spires
        tx = sx * 8.5
        kit.box("tower", (tx, -4.6, 0), (5.2, 5.2, 27), brick, c, base=True)
        for z in (8, 15, 22):
            kit.box("tower_band", (tx, -4.6, z), (5.5, 5.5, 0.4), trim, c, base=True)
        for z in (3, 10, 17, 23.2):
            kit.opening("tower_win", (tx, -7.25, z), 1.2, 3.0 if z < 23 else 2.4, 0.3, M.window_glow, c, pointed=False)
        kit.box("tower_top", (tx, -4.6, 27), (5.6, 5.6, 0.8), trim, c, base=True)
        kit.prism("spire", [(-2.6, -2.6), (2.6, -2.6), (2.6, 2.6), (-2.6, 2.6)], 15.0, slate, loc=(tx, -4.6, 27.8),
                  parent=c, top_scale=0.04)
        kit.box("cross_v", (tx, -4.6, 42.8), (0.25, 0.25, 2.2), M.iron, c, base=True)
        kit.box("cross_h", (tx, -4.6, 44.0), (1.2, 0.25, 0.25), M.iron, c, base=True)
    # roundabout garden with the Virgin Mary statue
    kit.cyl("garden", (0, -10.5, 0.15), 6.0, 0.3, M.grass, 32)
    kit.cyl("statue_plinth", (0, -10.5, 1.6), 0.8, 2.6, M.stone, 12)
    kit.cyl("statue", (0, -10.5, 4.0), 0.4, 2.2, kit.mat("statue_white", "#F2F0EA", 0.5), 10, r2=0.25)
    kit.ico("statue_head", (0, -10.5, 5.3), 0.3, kit.mat("statue_white", "#F2F0EA", 0.5))
    for a in range(6):
        ang = a * math.pi / 3
        kit.palm(math.cos(ang) * 4.5, -10.5 + math.sin(ang) * 4.5, 0.7)
    kit.building_row(-25.5, -15, 14.0, 7.0, (7, 12))
    kit.building_row(15, 25.8, 14.0, 7.0, (7, 12))
    for x, y in [(-20, -15), (20, -15), (-21, 2), (21, 2)]:
        kit.tree(x, y, 1.1)
    lamps(kit, ((-12, -16.5), (12, -16.5)), height=4.5)
    wash(kit, (0, 4, 0), 30, 10, energy=1.0)
    traffic(kit, [(-14, 0, "#E8B12E", "taxi"), (10, 1, "#2E62B5", "car"), (2, 0, "#F4F1E6", "bus")])
