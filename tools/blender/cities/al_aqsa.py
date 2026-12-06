"""Palestine: Al-Aqsa (the Haram al-Sharif compound, Jerusalem).

Drawn from general knowledge of published photos, shapes and colours
only: the Qibli prayer hall (al-Masjid al-Aqsa proper), a long pale
limestone hall with a seven-arched portico on its north front and a grey
lead dome over its far end; behind it, on the raised stone platform
reached by stairs under free-standing arcades (qanatir), the octagonal
Dome of the Rock with blue-tiled walls, a tiled drum and the gilded dome;
cypress and olive trees on the broad paved esplanade, a square stone
minaret and the old crenellated walls at the edge. Heights a little
exaggerated so the low buildings read on a tile. 1 unit = 3.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "al_aqsa",
    "national_of": "PS",
    "title": "Al-Aqsa Mosque",
    "places": ["ramallah-ps"],
    "lat": 31.7761, "lon": 35.2358, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 92,
    "target": (0.0, 2, 7),
}


def octagon(r, rot=math.pi / 8):
    return [(r * math.cos(rot + k * math.pi / 4), r * math.sin(rot + k * math.pi / 4)) for k in range(8)]


def build(kit):
    M, rnd = kit.M, kit.rnd
    lime = kit.mat("jerusalem_stone", "#DCCBA8", 0.85)
    pave = kit.mat("haram_paving", "#CFC2A6", 0.9)
    lead = kit.mat("qibli_lead", "#8C979F", 0.45)
    tile = kit.mat("dome_tile", "#2F6FA8", 0.45)
    tile_lo = kit.mat("dome_marble", "#E6E0D2", 0.6)
    gold = kit.mat("dome_gold", "#D9A833", 0.25)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("esplanade", (0, 2.0, 0), (48.0, 38.0, 0.06), pave, base=True)

    # --- the Qibli prayer hall, front left, its portico facing the camera
    qx, qy = -10.0, -2.0
    W, D = 11.0, 20.0
    kit.box("qibli_hall", (qx, qy + D / 2, 0.06), (W, D, 6.0), lime, base=True)
    kit.box("qibli_nave", (qx, qy + D / 2, 6.06), (5.0, D, 1.6), lime, base=True)
    kit.gable("qibli_roof", (qx, qy + D / 2, 7.66), D, 5.4, 1.0, lead, rot=(0, 0, math.pi / 2))
    for k in range(7):   # clerestory and side windows
        kit.opening("qibli_window", (qx + W / 2 - 0.05, qy + 2.5 + k * 2.4, 2.4), 1.0, 2.4, 0.2, M.window_glow,
                    rot=(0, 0, math.pi / 2), pointed=False)
    # the seven-arched portico
    py = qy - 1.4
    kit.box("portico", (qx, py, 0.06), (W, 2.8, 4.6), lime, base=True)
    for k in range(7):
        x = qx - W / 2 + 0.86 + k * (W - 1.72) / 6
        kit.opening("portico_arch", (x, py - 1.35, 0.06), 1.2, 3.2, 0.3, M.dark if k != 3 else M.window_glow,
                    pointed=True)
    kit.box("portico_parapet", (qx, py, 4.66), (W, 2.8, 0.4), lime, base=True)
    # the grey dome over the far end
    dy = qy + D - 4.0
    kit.cyl("qibli_drum", (qx, dy, 7.66 + 1.0), 3.0, 2.0, lime, 20)
    for k in range(8):
        a = 2 * math.pi * (k + 0.5) / 8
        kit.box("drum_window", (qx + 3.0 * math.cos(a), dy + 3.0 * math.sin(a), 8.1), (0.6, 0.6, 1.0),
                M.window_glow, base=True, rot=(0, 0, a))
    kit.dome("qibli_dome", (qx, dy, 9.66), 3.1, lead, h=3.2, segs=20)
    kit.cyl("qibli_finial", (qx, dy, 13.2), 0.08, 0.8, M.gold, 6)

    # --- the raised platform with the Dome of the Rock
    cx, cy = 10.0, 7.0
    pz = 1.4
    kit.box("platform", (cx, cy, 0.0), (24.0, 24.0, pz), lime, base=True)
    kit.box("platform_top", (cx, cy, pz), (24.0, 24.0, 0.06), pave, base=True)
    for k in range(4):   # the south stair and its arcade (qanatir)
        kit.box("stair", (cx, cy - 12.0 - (k + 1) * 0.3, 0.0), (8.0, (k + 1) * 0.6, pz - k * 0.35), lime,
                base=True)
    for k in range(4):
        kit.cyl("qanatir_column", (cx - 3.0 + k * 2.0, cy - 11.4, pz + 1.5), 0.2, 3.0, lime, 8)
    for k in range(3):
        kit.arch("qanatir_arch", (cx - 2.0 + k * 2.0, cy - 11.4, pz + 3.0), 1.6, 0.3, 0.4, lime, segs=8)
    kit.box("qanatir_beam", (cx, cy - 11.4, pz + 3.8), (6.6, 0.4, 0.4), lime, base=True)

    z = pz + 0.06
    kit.prism("rock_octagon_lower", octagon(7.4), 3.6, tile_lo, loc=(cx, cy, z))
    kit.prism("rock_octagon_tiles", octagon(7.45), 2.4, tile, loc=(cx, cy, z + 2.4))
    kit.prism("rock_parapet", octagon(7.5), 0.5, tile_lo, loc=(cx, cy, z + 4.8))
    kit.prism("rock_roof", octagon(7.4), 0.8, lead, loc=(cx, cy, z + 5.3), top_scale=0.62)
    for k in range(8):   # windows round the tiled band, and four doors on the axes
        a = math.pi / 8 + k * math.pi / 4 + math.pi / 8
        rr = 7.4 * math.cos(math.pi / 8)
        for o in (-1.6, 0.0, 1.6):
            px = cx + rr * math.cos(a) - math.sin(a) * o
            py2 = cy + rr * math.sin(a) + math.cos(a) * o
            kit.box("rock_window", (px, py2, z + 3.2), (0.25, 0.7, 1.2), M.window_glow, base=True, rot=(0, 0, a))
    kit.opening("rock_door", (cx, cy - 7.4 * math.cos(math.pi / 8) + 0.05, z), 1.6, 2.6, 0.2, M.window_glow,
                pointed=False)
    # the drum and the golden dome
    kit.cyl("rock_drum", (cx, cy, z + 6.1 + 1.6), 4.2, 3.2, tile, 24)
    kit.cyl("rock_drum_band", (cx, cy, z + 9.3 + 0.2), 4.3, 0.4, tile_lo, 24)
    for k in range(16):
        a = 2 * math.pi * k / 16
        kit.box("drum_window", (cx + 4.2 * math.cos(a), cy + 4.2 * math.sin(a), z + 6.8), (0.3, 0.6, 1.2),
                M.window_glow, base=True, rot=(0, 0, a))
    kit.lathe("rock_dome", [(4.25, 0.0), (4.35, 1.2), (4.1, 2.6), (3.4, 3.9), (2.3, 4.9), (1.0, 5.5), (0.0, 5.7)],
              gold, 24, loc=(cx, cy, z + 9.7))
    kit.cyl("rock_finial", (cx, cy, z + 15.4 + 0.6), 0.1, 1.2, gold, 6)
    kit.ico("rock_crescent", (cx, cy, z + 16.8), 0.25, gold)

    # --- the square stone minaret, the old walls, cypress and olive trees
    kit.box("minaret", (-20.0, 18.0, 0.06), (2.6, 2.6, 13.0), lime, base=True)
    kit.box("minaret_gallery", (-20.0, 18.0, 10.0), (3.4, 3.4, 0.5), lime, base=True)
    kit.box("minaret_top", (-20.0, 18.0, 13.06), (1.8, 1.8, 2.0), lime, base=True)
    kit.dome("minaret_cap", (-20.0, 18.0, 15.06), 1.0, lead, h=1.2, segs=12)
    wall = kit.mat("old_wall", "#CDB98F", 0.9)
    kit.box("city_wall", (2.0, 24.2, 0.0), (44.0, 2.2, 5.0), wall, base=True)
    kit.box("city_wall", (24.2, 6.0, 0.0), (2.2, 38.0, 5.0), wall, base=True)
    for k in range(22):
        kit.box("crenel", (-19.0 + k * 2.0, 23.4, 5.0), (0.9, 0.6, 0.7), wall, base=True)
    for k in range(18):
        kit.box("crenel", (23.4, -12.0 + k * 2.0, 5.0), (0.6, 0.9, 0.7), wall, base=True)
    for (x, y) in ((-21, -8), (-21, 2), (-21, 10), (-6, 20), (-14, 21)):
        kit.conifer(x, y, rnd.uniform(1.0, 1.25))
    for (x, y) in ((-1, -10), (3, -14), (20, -13), (-19, -14)):
        kit.tree(x, y, rnd.uniform(0.75, 0.9))
    wash(kit, (cx, cy, z), 15.0, 7.5, energy=0.25)
    lamps(kit, ((-14, -16.5), (2, -16.5), (16, -16.5), (-3, -4)))
    traffic(kit, [(-15, 0, "#F2F0EA"), (-1, 1, "#E8C547"), (13, 0, "#2B2D33", "van")])
