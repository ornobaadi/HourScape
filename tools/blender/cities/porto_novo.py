"""Porto-Novo: the Great Mosque.

Checked against Wikipedia (Great Mosque of Porto-Novo; 6 Dec 2026) and
its photo, shapes and colours only: an Afro-Brazilian building that looks
like a baroque church, a broad front painted ochre and mustard with green
and blue trim, rows of arched windows and a stepped, scrolled central
gable, flanked by two tall square towers of bare red brick with small
arched openings and flat tops; a sandy square, market stalls and palms.
1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "porto_novo",
    "national_of": "BJ",
    "title": "Great Mosque of Porto-Novo",
    "places": ["porto-novo-bj"],
    "lat": 6.4969, "lon": 2.6283, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 92,
    "target": (0.0, 3, 9),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    ochre = kit.mat("mosque_ochre", "#D7A64A", 0.8)
    mustard = kit.mat("mosque_mustard", "#E7C56B", 0.8)
    green = kit.mat("mosque_green", "#3F8C6A", 0.7)
    blue = kit.mat("mosque_blue", "#4F79A8", 0.7)
    brick = kit.mat("mosque_brick", "#A5452F", 0.85)
    roof = kit.mat("mosque_roof", "#8C8A84", 0.7)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("square", (0, -6.0, 0), (52, 22.0, 0.06), kit.mat("sand_square", "#D9C29A", 0.95), base=True)

    fy = 0.0
    W, D = 16.0, 16.0
    kit.box("hall", (0, fy + D / 2, 0.06), (W, D, 9.0), ochre, base=True)
    kit.gable("hall_roof", (0, fy + D / 2, 9.06), D + 0.4, W + 0.4, 3.4, roof, rot=(0, 0, math.pi / 2))
    # the painted front: two storeys of arched windows, trim bands, scrolled gable
    kit.box("front", (0, fy - 0.3, 0.06), (W, 0.6, 10.0), mustard, base=True)
    for z in (4.6, 9.6):
        kit.box("trim_band", (0, fy - 0.65, z), (W, 0.2, 0.45), green, base=True)
    for k in range(5):
        x = -5.6 + k * 2.8
        kit.opening("front_window", (x, fy - 0.55, 1.0), 1.3, 3.0, 0.2, blue if k != 2 else M.window_glow,
                    pointed=False)
        kit.opening("front_window", (x, fy - 0.55, 5.6), 1.2, 2.8, 0.2, M.window_glow, pointed=False)
    kit.opening("front_door", (0, fy - 0.6, 0.06), 2.0, 3.8, 0.2, M.dark, pointed=False)
    # stepped gable: three tiers narrowing, each with a scroll at its ends
    for k, (w, h) in enumerate(((10.0, 1.6), (6.4, 1.6), (3.2, 1.6))):
        z = 10.06 + k * 1.6
        kit.box("gable_tier", (0, fy - 0.3, z), (w, 0.6, h), mustard if k % 2 == 0 else ochre, base=True)
        for sx in (-1, 1):
            kit.cyl("gable_scroll", (sx * w / 2, fy - 0.3, z + 0.5), 0.5, 0.7, green, 10, rot=(math.pi / 2, 0, 0))
    kit.cyl("gable_finial", (0, fy - 0.3, 15.06 + 0.6), 0.25, 1.2, green, 8)
    kit.ico("gable_ball", (0, fy - 0.3, 16.5), 0.35, M.gold)

    # the two red-brick towers flanking the front
    for sx in (-1, 1):
        tx = sx * (W / 2 + 1.6)
        kit.box("brick_tower", (tx, fy + 1.0, 0.06), (3.4, 3.4, 17.0), brick, base=True)
        kit.box("tower_cap", (tx, fy + 1.0, 17.06), (3.8, 3.8, 0.5), brick, base=True)
        for r in range(4):
            kit.opening("tower_slit", (tx, fy - 0.65, 2.5 + r * 3.6), 0.8, 1.8, 0.2, M.dark, pointed=False)
            kit.opening("tower_slit", (tx + sx * 1.65, fy + 1.0, 2.5 + r * 3.6), 0.8, 1.8, 0.2, M.dark,
                        pointed=False, rot=(0, 0, sx * math.pi / 2))
        kit.box("tower_parapet", (tx, fy + 1.0, 17.56), (3.4, 3.4, 0.9), brick, base=True)

    # market stalls and palms on the square
    for k, x in enumerate((-17.0, -12.0, 12.0, 17.0)):
        kit.box("stall", (x, -10.0, 0.06), (3.6, 2.6, 2.0), kit.mat("stall_wood", "#7A5A3C", 0.9), base=True)
        kit.prism("stall_roof", [(-2.2, -1.6), (2.2, -1.6), (2.2, 1.6), (-2.2, 1.6)], 0.8,
                  kit.mat(f"stall_cloth{k}", ("#C8384A", "#2E7FC1", "#E8C547", "#3E9E5B")[k], 0.8),
                  loc=(x, -10.0, 2.06), top_scale=0.3)
    kit.set_walls(["#E7C9A0", "#D9B58A", "#EADCC3", "#C9A27A"])
    for sx in (-1, 1):
        for (y, h) in ((2.0, 6.0), (10.0, 7.0), (18.0, 6.5)):
            kit.roofed(sx * 21.0, y, 7.0, 7.0, h, "hip", roof_h=1.6)
    for (x, y) in ((-21, -6), (21, -6), (-14, 21), (14, 21)):
        kit.palm(x, y, rnd.uniform(0.9, 1.05))
    wash(kit, (0, fy, 0.06), 17.0, 11.0, energy=0.4)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-14, -3), (14, -3)))
    traffic(kit, [(-15, 0, "#E8C547"), (-2, 1, "#F2F0EA"), (11, 0, "#3E9E5B", "van"), (21, 1, "#2B2D33")])
