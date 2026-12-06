"""Brazzaville: the Basilica of Sainte-Anne du Congo.

Drawn from general knowledge of published photos, shapes and colours
only: the basilica (1949, Roger Erell), walls of warm pinkish-ochre
stone, a steep roof of glossy emerald-green glazed tiles; tall,
narrow pointed (ogival) arches along the flanks and on the front; a
square bell tower beside the front under a green pointed roof; palms and
mango trees in the forecourt. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "brazzaville",
    "national_of": "CG",
    "title": "Basilica of Sainte-Anne",
    "places": ["brazzaville-cg"],
    "lat": -4.2689, "lon": 15.2781, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 4, 9),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    ochre = kit.mat("sainte_anne_ochre", "#C98A6A", 0.85)
    trim = kit.mat("sainte_anne_trim", "#E2C3A6", 0.8)
    green = kit.mat("sainte_anne_green", "#2F8F5B", 0.35)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("forecourt", (0, -9.0, 0), (28.0, 14.0, 0.06), M.plaza, base=True)

    # nave along Y, the front facing the camera at y = fy
    fy, L, W, H = -1.0, 24.0, 12.0, 9.0
    kit.box("nave", (0, fy + L / 2, 0.06), (W, L, H), ochre, base=True)
    kit.gable("nave_roof", (0, fy + L / 2, 0.06 + H), L + 0.6, W + 1.2, 7.0, green, rot=(0, 0, math.pi / 2))
    for sx in (-1, 1):   # side aisles, lower, green lean-to roofs
        kit.box("aisle", (sx * (W / 2 + 2.0), fy + L / 2 + 1.0, 0.06), (4.0, L - 4.0, 5.0), ochre, base=True)
        kit.prism("aisle_roof", [(-2.3, -(L - 4.0) / 2 - 0.3), (2.3, -(L - 4.0) / 2 - 0.3), (2.3, (L - 4.0) / 2 + 0.3),
                                 (-2.3, (L - 4.0) / 2 + 0.3)], 1.6, green,
                  loc=(sx * (W / 2 + 2.0), fy + L / 2 + 1.0, 5.06), top_scale=0.85)
    for k in range(6):   # tall ogival windows down the right flank
        y = fy + 4.0 + k * 3.4
        kit.opening("flank_window", (W / 2 + 4.0 - 0.05, y, 1.0), 1.2, 3.4, 0.2, M.window_glow, rot=(0, 0, math.pi / 2))
        kit.opening("clerestory", (W / 2 - 0.05, y, 6.6), 1.0, 2.2, 0.2, M.window_glow, rot=(0, 0, math.pi / 2))
    # the front: a tall pointed arch, smaller arches either side, gable
    kit.box("front_frame", (0, fy - 0.3, 0.06), (W + 0.4, 0.6, H), trim, base=True)
    kit.opening("great_arch", (0, fy - 0.55, 0.06), 4.6, 12.0, 0.2, M.window_glow)
    for sx in (-1, 1):
        kit.opening("side_arch", (sx * 3.8, fy - 0.55, 0.06), 1.8, 5.6, 0.2, M.dark)
    holder = kit.empty("front_gable_holder", (0, fy, 0.06 + H))
    kit.prism("front_gable", [(-W / 2 - 0.2, 0), (W / 2 + 0.2, 0), (0, 7.0)], 0.6, trim, parent=holder,
              rot=(math.pi / 2, 0, 0))
    kit.cyl("gable_cross", (0, fy - 0.3, 0.06 + H + 7.6), 0.1, 1.4, trim, 6)
    # the bell tower at the front left
    tx, ty = -W / 2 - 3.0, fy + 2.0
    kit.box("tower", (tx, ty, 0.06), (5.0, 5.0, 20.0), ochre, base=True)
    for z in (6.0, 13.0):
        kit.opening("tower_arch", (tx, ty - 2.45, z), 1.4, 4.2, 0.15, M.window_glow if z > 10 else M.dark)
    kit.box("tower_band", (tx, ty, 20.06), (5.4, 5.4, 0.5), trim, base=True)
    kit.cyl("tower_spire", (tx, ty, 20.56 + 5.0), 3.6, 10.0, green, 4, r2=0.0, rot=(0, 0, math.pi / 4))
    kit.cyl("tower_cross", (tx, ty, 30.6 + 0.7), 0.1, 1.4, trim, 6)

    for (x, y) in ((-13, -12), (-6, -14), (6, -14), (13, -12)):
        kit.palm(x, y, rnd.uniform(0.95, 1.1))
    for (x, y) in ((16, 2), (17, 12), (-17, 14), (-20, 22), (18, 22)):
        kit.tree(x, y, rnd.uniform(1.0, 1.2))
    kit.set_walls(["#EFE6D2", "#E5D3B3", "#F2EEE4", "#D9C2A0"])
    for (x, y, h) in ((-21.0, -12.0, 5.5), (21.0, -12.0, 5.5), (22.0, 5.0, 7.0)):
        kit.roofed(x, y, 6.0, 6.0, h, roof="hip", roof_h=1.2, roof_mat=M.terracotta)
    wash(kit, (0, fy + 4.0, 0.06), 16.0, 10.0, energy=0.22)
    lamps(kit, ((-9, -16.5), (9, -16.5), (-8, -6), (8, -6)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#3E9E5B", "bus"), (10, 0, "#E8C547"), (21, 1, "#2B2D33")])
