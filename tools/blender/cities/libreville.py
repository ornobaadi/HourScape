"""Libreville: St Michael's Church of Nkembo.

Drawn from general knowledge of published photos, shapes and colours
only: the Catholic church of Saint-Michel in the Nkembo quarter (1930s),
a long low church of dark weathered timber under a broad grey sheet
roof, famous for its 31 wooden columns carved with scenes from the Bible
by Zephyrin Lendogno; the front gable carries a big bright mosaic of
the archangel Michael; a little open bell frame beside it; palms and
mango trees, red-earth yard; the Gabon estuary glinting beyond the
town. Details simplified. 1 unit = 1.2 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "libreville",
    "national_of": "GA",
    "title": "St Michael's of Nkembo",
    "places": ["libreville-ga"],
    "lat": 0.4050, "lon": 9.4560, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 92,
    "target": (0.0, 3, 8),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    timber = kit.mat("nkembo_timber", "#6E4E34", 0.85)
    carved = kit.mat("nkembo_carved", "#8C6440", 0.8)
    sheet = kit.mat("nkembo_roof", "#7C8389", 0.55)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("yard", (0, -8.0, 0), (28.0, 14.0, 0.06), kit.mat("red_earth", "#B5704A", 0.95), base=True)
    kit.box("estuary", (0, 22.5, 0), (52, 7.0, 0.07), kit.mat("gabon_estuary", "#4E8EA8", 0.12), base=True)

    # the church: long timber nave, a veranda of carved columns down the side
    fy, L, W, H = -1.0, 22.0, 10.0, 6.0
    kit.box("plinth", (0, fy + L / 2, 0.06), (W + 5.0, L + 1.0, 0.6), M.stone, base=True)
    kit.box("nave", (0, fy + L / 2, 0.66), (W, L, H), timber, base=True)
    for k in range(int(L / 0.6)):   # plank lines
        kit.box("plank", (W / 2 + 0.02, fy + 0.3 + k * 0.6, 0.66), (0.05, 0.08, H), carved, base=True)
    kit.gable("roof", (0, fy + L / 2, H + 0.66), L + 0.6, W + 6.0, 4.2, sheet, rot=(0, 0, math.pi / 2))
    for side in (-1, 1):   # the carved columns of the side verandas
        for k in range(8):
            y = fy + 1.5 + k * (L - 3.0) / 7
            x = side * (W / 2 + 2.2)
            kit.cyl("carved_column", (x, y, 0.66 + H / 2), 0.32, H, carved, 8)
            for z in (1.4, 2.8, 4.2):   # the carved figures: bulges on the column
                kit.ico("carving", (x, y, 0.66 + z), 0.42, timber, squash=1.4)
    for k in range(6):
        kit.box("side_window", (W / 2 + 0.03, fy + 3.0 + k * 3.2, 2.2), (0.06, 1.0, 2.0), M.window_glow, base=True)
    # the front gable with the mosaic of St Michael
    kit.box("front", (0, fy - 0.2, 0.66), (W, 0.4, H), timber, base=True)
    holder = kit.empty("front_gable", (0, fy - 0.1, H + 0.66))
    kit.prism("front_gable", [(-W / 2 - 3.0, 0), (W / 2 + 3.0, 0), (0, 4.2)], 0.4, timber, parent=holder,
              rot=(math.pi / 2, 0, 0))
    gold = kit.mat("mosaic_gold", "#E0B04A", 0.4)
    blue = kit.mat("mosaic_blue", "#2E5E9E", 0.5)
    red = kit.mat("mosaic_red", "#B3362E", 0.6)
    kit.box("mosaic_ground", (0, fy - 0.45, 3.2), (5.0, 0.1, 6.2), blue, base=True)
    kit.box("mosaic_figure", (0, fy - 0.52, 4.0), (1.4, 0.06, 3.6), red, base=True)
    kit.ico("mosaic_halo", (0, fy - 0.55, 8.0), 0.7, gold, squash=1.0)
    for s in (-1, 1):
        kit.beam("mosaic_wing", (s * 0.6, fy - 0.55, 6.8), (s * 2.2, fy - 0.55, 8.4), 0.6, gold, d=0.06)
    kit.beam("mosaic_spear", (0.9, fy - 0.58, 3.6), (-0.6, fy - 0.58, 7.4), 0.18, gold, d=0.04)
    kit.opening("door", (0, fy - 0.35, 0.66), 2.2, 2.8, 0.2, M.window_glow, pointed=False)
    # the open bell frame
    bx, by = W / 2 + 6.0, fy - 2.0
    for sx in (-1, 1):
        kit.box("bell_post", (bx + sx * 1.0, by, 0.06), (0.35, 0.35, 7.0), timber, base=True)
    kit.box("bell_beam", (bx, by, 7.06), (2.8, 0.4, 0.4), timber, base=True)
    kit.prism("bell_roof", [(-1.8, -0.8), (1.8, -0.8), (1.8, 0.8), (-1.8, 0.8)], 1.0, sheet, loc=(bx, by, 7.46),
              top_scale=0.2)
    kit.cyl("bell", (bx, by, 6.3), 0.5, 0.9, M.gold, 12, r2=0.3)

    for (x, y) in ((-13, -13), (-6, -14), (6, -14), (13, -13), (-16, 4), (17, 6)):
        kit.palm(x, y, rnd.uniform(1.0, 1.2))
    for (x, y) in ((-19, 14), (19, 15), (-21, -4), (21, -6)):
        kit.tree(x, y, rnd.uniform(1.2, 1.4))
    kit.set_walls(["#EFE6D2", "#E5D3B3", "#CFE0D8", "#F2C9A0"])
    for (x, y) in ((-21.0, -12.0), (22.0, -12.0), (-20.0, 6.0)):
        kit.roofed(x, y, 6.0, 5.5, 4.0, roof="hip", roof_h=1.2, roof_mat=sheet)
    wash(kit, (0, fy, 0.66), 12.0, 9.0, energy=0.3)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-4, -6), (4, -6)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#3E9E5B", "van"), (10, 0, "#E8C547"), (21, 1, "#2B2D33")])
