"""Sarajevo: the Sebilj on Bascarsija square.

Reference: Wikipedia (Sebilj in Sarajevo; 6 Dec 2026, title only) and
general knowledge of published photos, shapes and colours only: an
Ottoman-style wooden drinking fountain kiosk, octagonal, with carved
arched sides under a broad green-grey domed roof, on a stepped stone
base in the middle of the paved Pigeon Square; the low timber shops of
the bazaar with steep tiled roofs, the minaret of a nearby mosque and
trees behind. Scaled up for the tile. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "sarajevo",
    "national_of": "BA",
    "title": "Sebilj",
    "places": ["sarajevo-ba"],
    "lat": 43.8597, "lon": 18.4313, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 86,
    "target": (1.0, 0, 7),
}


def build(kit):
    M = kit.M
    wood = kit.mat("sebilj_wood", "#7A5236", 0.8)
    carve = kit.mat("sebilj_carving", "#C9A97A", 0.8)
    roof = kit.mat("sebilj_roof", "#5E7F74", 0.5)
    stone = kit.mat("sebilj_stone", "#D8D0BF", 0.85)
    tile = kit.mat("bazaar_tile", "#A65A3A", 0.8)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("pigeon_square", (0, -2, 0), (52, 32, 0.06), kit.mat("square_stones", "#B9B1A2", 0.9), base=True)

    cx, cy = 0.0, -2.0
    for i, r in enumerate((5.2, 4.6, 4.0)):
        kit.cyl("sebilj_step", (cx, cy, 0.06 + 0.3 + i * 0.6), r, 0.6, stone, 8, rot=(0, 0, math.pi / 8))
    z0 = 1.86
    kit.cyl("sebilj_body", (cx, cy, z0 + 2.6), 3.0, 5.2, wood, 8, rot=(0, 0, math.pi / 8))
    for i in range(8):
        a = 2 * math.pi * i / 8
        kit.opening("sebilj_arch", (cx + math.cos(a) * 2.7, cy + math.sin(a) * 2.7, z0 + 0.8), 1.5, 3.4, 0.2, carve,
                    rot=(0, 0, a + math.pi / 2), pointed=False)
        kit.cyl("tap", (cx + math.cos(a) * 2.95, cy + math.sin(a) * 2.95, z0 + 1.0), 0.12, 0.6, M.steel, 6,
                rot=(math.pi / 2, 0, a + math.pi / 2))
    kit.cyl("sebilj_cornice", (cx, cy, z0 + 5.35), 3.4, 0.3, carve, 8, rot=(0, 0, math.pi / 8))
    kit.cyl("roof_eave", (cx, cy, z0 + 5.8), 4.6, 0.6, roof, 8, r2=3.4, rot=(0, 0, math.pi / 8))
    kit.dome("sebilj_dome", (cx, cy, z0 + 6.1), 3.3, roof, h=3.0, segs=16)
    kit.cyl("dome_finial", (cx, cy, z0 + 9.1 + 0.6), 0.1, 1.2, M.gold, 6)
    kit.ico("finial_ball", (cx, cy, z0 + 10.4), 0.25, M.gold)
    wash(kit, (cx, cy, 0), 12.0, 5.0, energy=0.6)
    # pigeons on the square
    for (x, y) in ((-4, -7), (-3, -8), (3, -7.5), (4.5, -6), (-6, -4), (6, -3), (-2, -9), (1.5, -9.5)):
        kit.ico("pigeon", (x, y, 0.3), 0.25, kit.mat("pigeon", "#8E9096", 0.7), squash=0.7)
    # bazaar shops: low timber fronts and steep roofs
    rnd = kit.rnd
    for sx in (-1, 1):
        for k in range(4):
            x = sx * (13 + (k % 2) * 7.0)
            y = -12 + (k // 2) * 9.0
            kit.box("shop", (x, y, 0.06), (6.4, 7.0, 3.4), kit.mat("shop_plaster", "#EEE6D6", 0.85), base=True)
            kit.box("shop_shutter", (x - sx * 3.22, y, 0.3), (0.12, 5.0, 2.4), wood, base=True)
            kit.prism("shop_roof", [(-3.8, -4.0), (3.8, -4.0), (3.8, 4.0), (-3.8, 4.0)], 3.2, tile,
                      loc=(x, y, 3.46), top_scale=0.2)
    # the mosque minaret and the hills behind
    kit.box("mosque_wall", (-10, 16, 0.06), (12, 8, 5.0), kit.mat("mosque_stone", "#E2D9C4", 0.85), base=True)
    kit.dome("mosque_dome", (-10, 16, 5.06), 3.6, kit.mat("mosque_lead", "#7A8085", 0.5), h=3.0)
    kit.cyl("minaret", (-3.0, 15.0, 0.06 + 8.0), 0.7, 16.0, kit.mat("mosque_stone", "#E2D9C4", 0.85), 8)
    kit.cyl("minaret_balcony", (-3.0, 15.0, 12.5), 1.1, 0.4, M.stone, 8)
    kit.cyl("minaret_cone", (-3.0, 15.0, 16.06 + 1.8), 0.75, 3.6, kit.mat("mosque_lead", "#7A8085", 0.5), 8, r2=0.0)
    for x in (-22, -18, 2, 6, 23):
        kit.tree(x, 22.5, 1.1)
    for (x, y) in ((8, 14), (14, 18), (20, 12)):
        kit.roofed(x, y, 6, 6, 7.0, "hip", roof_h=2.6, roof_mat=tile)
    lamps(kit, ((-8, -16.5), (8, -16.5)), height=4.0)
    traffic(kit, [(-15, 0, "#E7E2D6"), (3, 1, "#C23A2E", "tram"), (18, 1, "#2B2D33")])
