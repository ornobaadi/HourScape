"""Venice: St Mark's Campanile and Basilica, the Doge's Palace on the
waterfront, gondolas and striped mooring poles on the lagoon.

Proportions from memory of published figures, not verified this session:
campanile ~98.6 m, a ~12 m square brick shaft with vertical strips, a
white arcaded belfry, an attic and a green pyramidal spire with a gilded
angel; the Doge's Palace has two Gothic arcades below a pink-and-white
diamond-patterned wall. Scale: 1 unit = 2.5 m."""
import math

from cities._common import lamps

CITY = {
    "id": "venice",
    "title": "St Mark's Campanile",
    "places": ["venice-it"],
    "lat": 45.4340,
    "lon": 12.3388,
    "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (2.5, 0, 20),
}

S = 1 / 2.5


def build(kit):
    M, rnd = kit.M, kit.rnd
    brick = kit.mat("campanile_brick", "#B5634A", 0.85)
    istria = kit.mat("istrian_stone", "#F1EDE4", 0.7)
    green = kit.mat("campanile_spire", "#5D9B82", 0.55)
    kit.set_walls(["#E8C9A0", "#E3B08C", "#F0DCC0", "#D98F6A", "#EBD2B2"])

    kit.diorama(52)
    kit.water(0, -16.5, 52, 19)                  # the lagoon / Bacino
    kit.box("molo", (0, -5.8, 0), (52, 2.4, 0.5), istria, base=True)
    kit.box("piazzetta", (0, 9, 0), (52, 28, 0.06), kit.mat("trachyte", "#B9B2A6"), base=True)
    campanile(kit, -3.0, 4.0, brick, istria, green)
    basilica(kit, -14.0, 15.0, istria)
    doges_palace(kit, 12.5, 2.5, istria)
    # the two columns of the Piazzetta
    for cx, top in [(-1.0, "lion"), (5.0, "theodore")]:
        kit.cyl("column", (cx, -3.6, 0.5 + 4.5), 0.42, 9.0, kit.mat("granite_col", "#8E8579", 0.6), 12)
        kit.box("col_cap", (cx, -3.6, 9.5), (1.1, 1.1, 0.5), istria, base=True)
        kit.box(top, (cx, -3.6, 10.0), (0.9, 0.5, 0.8), kit.mat("bronze_lion", "#5E5440", 0.5), base=True)
    # gondolas and the striped poles
    for gx, gy, yaw in [(-14, -10, 0.1), (-8, -13, -0.2), (0, -11, 0.15), (9, -14, 2.9), (18, -10, 0.3)]:
        gondola(kit, gx, gy, yaw)
    for k in range(9):
        px = -20 + k * 5
        for i in range(4):
            kit.cyl("palina", (px, -8.0, 0.4 + i * 0.75), 0.13, 0.75,
                    kit.mat("pole_blue", "#2E4E9E") if i % 2 else M.marble, 8)
    lamps(kit, ((-18, -5.2), (-6, -5.2), (6, -5.2), (18, -5.2)), height=4.0)
    kit.floodlight((4, -9, 0.6), (-3, 4, 30), energy=13000, cone_deg=30)
    kit.floodlight((18, -9, 0.6), (12.5, 2.5, 6), energy=12000, cone_deg=60)
    kit.boat(-18, -20, 0.05, 9.0, "#F4F1E6")


def campanile(kit, x, y, brick, stone, green):
    e = kit.empty("Campanile", (x, y, 0))
    w = 12 * S
    kit.box("plinth", (0, 0, 0), (w + 0.6, w + 0.6, 0.8), stone, e, base=True)
    shaft = 50 * S
    kit.box("shaft", (0, 0, 0.8), (w, w, shaft), brick, e, base=True)
    for f in range(4):
        face = kit.empty("face", (0, 0, 0), (0, 0, f * math.pi / 2), e)
        for k in range(-2, 3):  # vertical brick strips
            kit.box("lesene", (k * w / 5.2, -w / 2 - 0.08, 0.8), (0.32, 0.16, shaft), brick, face, base=True)
        kit.box("loggetta" if f == 0 else "base_band", (0, -w / 2 - 0.1, 0.8), (w, 0.2, 0.5), stone, face, base=True)
    z = 0.8 + shaft
    kit.box("belfry_floor", (0, 0, z), (w + 0.4, w + 0.4, 0.4), stone, e, base=True)
    kit.box("belfry_core", (0, 0, z + 0.4), (w - 1.4, w - 1.4, 3.4), kit.M.dark, e, base=True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.box("belfry_pier", (sx * (w / 2 - 0.3), sy * (w / 2 - 0.3), z + 0.4), (0.6, 0.6, 3.4), stone, e, base=True)
    for f in range(4):
        face = kit.empty("bface", (0, 0, z + 0.4), (0, 0, f * math.pi / 2), e)
        for k in range(4):  # four round arches per face
            px = -w / 2 + 0.6 + (k + 0.5) * (w - 1.2) / 4
            kit.cyl("bcol", (px - (w - 1.2) / 8, -w / 2 + 0.3, 1.25), 0.12, 2.5, stone, 6, face)
            kit.arch("barch", (px, -w / 2 + 0.3, 2.5), (w - 1.2) / 4 - 0.25, 0.15, 0.3, stone, face, segs=8)
    z += 3.8
    kit.box("belfry_cornice", (0, 0, z), (w + 0.5, w + 0.5, 0.4), stone, e, base=True)
    kit.box("attic", (0, 0, z + 0.4), (w - 0.2, w - 0.2, 3.2), brick, e, base=True)
    kit.box("attic_relief", (0, -(w - 0.2) / 2 - 0.05, z + 1.2), (w * 0.5, 0.1, 1.4), stone, e, base=True)
    kit.box("attic_relief_e", ((w - 0.2) / 2 + 0.05, 0, z + 1.2), (0.1, w * 0.5, 1.4), stone, e, base=True)
    z += 3.6
    kit.prism("spire", [(-w / 2 + 0.2, -w / 2 + 0.2), (w / 2 - 0.2, -w / 2 + 0.2), (w / 2 - 0.2, w / 2 - 0.2),
                        (-w / 2 + 0.2, w / 2 - 0.2)], 7.0, green, z=z, parent=e, top_scale=0.08)
    angel = kit.mat("gilded_angel", "#E0B23C", 0.3)
    kit.cyl("angel", (0, 0, z + 7.6), 0.2, 1.0, angel, 8, e, r2=0.12)
    kit.box("angel_wings", (0, 0.1, z + 7.8), (0.9, 0.06, 0.4), angel, e, base=True)


def basilica(kit, x, y, stone):
    e = kit.empty("Basilica", (x, y, 0))
    gold = kit.mat("mosaic_gold", "#D9A93B", 0.4)
    lead = kit.mat("basilica_lead", "#8C9298", 0.5)
    kit.box("body", (0, 0, 0), (20, 14, 8.5), stone, e, base=True)
    f = kit.empty("facade", (0, -7.05, 0), (0, 0, 0), e)
    for k in range(-2, 3):  # five portals with mosaic lunettes above
        w = 3.0 if k else 3.8
        kit.opening("portal", (k * 3.9, 0.3, 0), w * 0.6, 4.2, 0.4, kit.M.dark, f, pointed=False)
        kit.arch("portal_arch", (k * 3.9, -0.1, 4.2 - w * 0.3), w * 0.75, 0.3, 0.3, stone, f, segs=8)
        kit.arch("upper_arch", (k * 3.9, -0.05, 7.0), w * 0.8, 0.35, 0.3, stone, f, segs=8)
        kit.opening("lunette", (k * 3.9, 0.25, 5.4), w * 0.7, 2.6, 0.3, gold, f, pointed=False)
        kit.cyl("pinnacle", (k * 3.9 + 1.9, -0.1, 9.3), 0.2, 1.6, stone, 6, f, r2=0.04)
    for (dx, dy, r) in [(0, 1.0, 3.4), (0, 6.5, 2.8), (0, -4.0, 2.6), (-6.5, 1.0, 2.6), (6.5, 1.0, 2.6)]:
        kit.cyl("dome_drum", (dx, dy, 8.5 + 0.6), r * 0.85, 1.2, stone, 16, e)
        kit.onion("dome", (dx, dy, 9.6), r, r * 1.7, lead, 16, e)
        kit.cyl("lantern", (dx, dy, 9.6 + r * 1.7 + 0.4), 0.35, 0.8, gold, 8, e)


def doges_palace(kit, x, y, stone):
    e = kit.empty("DogesPalace", (x, y, 0))
    pink = kit.mat("doge_pink", "#E8B7A2", 0.8)
    W, D = 22.0, 9.0
    kit.box("arcade_core", (0, 0.6, 0), (W - 0.6, D - 1.2, 6.4), kit.M.dark, e, base=True)
    # ground arcade (heavy) and loggia (finer) on the waterfront face
    for k in range(13):
        px = -W / 2 + 0.85 + k * (W - 1.7) / 12
        kit.box("pier", (px, -D / 2 + 0.3, 0), (0.55, 0.6, 3.2), stone, e, base=True)
        if k < 12:
            kit.arch("ground_arch", (px + (W - 1.7) / 24, -D / 2 + 0.3, 2.3), (W - 1.7) / 12 - 0.55, 0.3, 0.6, stone, e,
                     pointed=True, segs=8)
    kit.box("loggia_floor", (0, 0, 3.2), (W, D, 0.35), stone, e, base=True)
    for k in range(25):
        px = -W / 2 + 0.45 + k * (W - 0.9) / 24
        kit.cyl("loggia_col", (px, -D / 2 + 0.35, 4.6), 0.14, 2.5, stone, 6, e)
    kit.box("loggia_band", (0, -D / 2 + 0.35, 5.9), (W, 0.4, 0.5), stone, e, base=True)
    # upper wall: pink with a diamond lattice, large pointed windows
    kit.box("upper_wall", (0, 0, 6.4), (W, D, 5.6), pink, e, base=True)
    for i in range(16):
        for j in range(4):
            kit.box("diamond", (-W / 2 + 0.7 + i * 1.38 + (j % 2) * 0.69, -D / 2 - 0.03, 6.8 + j * 1.3), (0.5, 0.06, 0.5),
                    stone, e, base=True, rot=(0, math.radians(45), 0))
    for k in range(6):
        kit.opening("window", (-W / 2 + 2.2 + k * 3.5, -D / 2 + 0.25, 8.3), 1.4, 2.6, 0.35, kit.M.window_glow, e)
    for k in range(22):
        kit.box("crenel", (-W / 2 + 0.5 + k * 1.0, -D / 2 + 0.2, 12.0), (0.4, 0.3, 0.7), stone, e, base=True)
    kit.gable("roof", (0, 0, 12.0), W, D - 0.6, 1.4, kit.M.terracotta, e)


def gondola(kit, x, y, yaw):
    e = kit.empty("gondola", (x, y, 0.02), (0, 0, yaw))
    black = kit.mat("gondola_black", "#141518", 0.35)
    kit.prism("hull", [(-3.6, 0), (-2.6, -0.55), (2.6, -0.55), (3.6, 0), (2.6, 0.55), (-2.6, 0.55)], 0.45, black, parent=e)
    kit.beam("ferro", (3.4, 0, 0.45), (3.9, 0, 1.3), 0.12, kit.M.steel, e, 0.5)
    kit.beam("stern", (-3.4, 0, 0.45), (-3.8, 0, 1.0), 0.12, black, e)
    kit.box("seat", (0.3, 0, 0.45), (1.0, 0.8, 0.25), kit.mat("gondola_red", "#8E1E22", 0.6), e, base=True)
