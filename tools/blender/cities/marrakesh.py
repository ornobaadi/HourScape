"""Marrakesh: the Koutoubia minaret over its mosque and the gardens, the
red city walls, palms, orange-juice stalls of Jemaa el-Fnaa.

Proportions from memory of published figures; silhouette checked against a photo:
minaret ~77 m including the spire, a square shaft ~12.8 m wide with
different carved arch panels on each face and a band of turquoise tile
at the top, crenellations, a smaller lantern tower with a ribbed dome and
three copper balls. Scale: 1 unit = 2.4 m."""
import math

from cities._common import lamps

CITY = {
    "id": "marrakesh",
    "national_of": "MA",
    "title": "Koutoubia Mosque",
    "places": ["marrakesh-ma"],
    "lat": 31.6237,
    "lon": -7.9936,
    "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 19),
}

S = 1 / 2.4


def build(kit):
    M, rnd = kit.M, kit.rnd
    stone = kit.mat("koutoubia_stone", "#C9915F", 0.85)
    stone_dark = kit.mat("koutoubia_carving", "#A8734A", 0.85)
    tile = kit.mat("zellige_turquoise", "#2E9E8E", 0.4)
    green_tile = kit.mat("green_roof_tile", "#3E7D5A", 0.5)
    pise = kit.mat("pise_red", "#C2714A", 0.95)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("ground", (0, 2, 0), (52, 40, 0.06), kit.mat("red_earth", "#C98A62"), base=True)
    koutoubia(kit, 6.0, 4.0, stone, stone_dark, tile)
    # the mosque: low prayer halls under green-tiled roofs
    kit.box("hall", (-6.0, 8.0, 0), (16, 12, 4.5), pise, base=True)
    for k in range(6):
        kit.gable("hall_roof", (-6.0, 3.0 + k * 2.0, 4.5), 16.2, 2.0, 1.0, green_tile)
    # the city walls with square bastions along the back
    kit.box("ramparts", (0, 24.0, 0), (52, 1.6, 5.5), pise, base=True)
    for k in range(27):
        kit.box("merlon", (-25.5 + k * 1.95, 24.0, 5.5), (0.9, 1.6, 0.7), pise, base=True)
    for bx in (-18, -6, 10, 22):
        kit.box("bastion", (bx, 24.0, 0), (3.2, 3.2, 6.6), pise, base=True)
    # palms, gardens and the Jemaa el-Fnaa stalls
    for x, y in [(-22, -6), (-18, -10), (-21, 2), (16, -8), (20, -12), (22, -2), (19, 14), (-20, 14)]:
        kit.palm(x, y, rnd.uniform(1.0, 1.25))
    for k in range(5):
        sx = -12 + k * 4.2
        kit.box("stall", (sx, -12.5, 0), (3.0, 2.0, 1.2), kit.mat("stall_green", "#2E7D54", 0.6), base=True)
        kit.box("awning", (sx, -12.5, 2.4), (3.4, 2.4, 0.15), kit.mat("awning_white", "#F4F1EA", 0.7), base=True)
        for o in range(4):
            kit.ico("orange", (sx - 1.0 + o * 0.6, -13.2, 1.35), 0.2, kit.mat("orange_fruit", "#F08A24", 0.6))
        for px in (-1.5, 1.5):
            kit.cyl("awning_pole", (sx + px, -13.6, 1.2), 0.05, 2.4, M.iron, 6)
    lamps(kit, ((-14, -16.5), (2, -16.5), (14, -16.5)), height=4.0)
    kit.floodlight((14, -6, 0.6), (6, 4, 22), energy=15000, cone_deg=35)
    kit.floodlight((-2, -8, 0.6), (6, 4, 22), energy=10000, cone_deg=35)
    kit.vehicle(-14, -21.2, 0, "#C9A35A", "taxi")
    kit.vehicle(6, -23.8, math.pi, "#E8E4DA", "car")


def koutoubia(kit, x, y, stone, dark, tile):
    e = kit.empty("Koutoubia", (x, y, 0))
    w = 12.8 * S
    h = 69 * S          # shaft ~69 m on a 12.8 m square: the slender ~5:1 proportion
    kit.box("shaft", (0, 0, 0), (w, w, h), stone, e, base=True)
    for f in range(4):
        face = kit.empty("face", (0, 0, 0), (0, 0, f * math.pi / 2), e)
        # each face: stacked panels of carved, lobed arches (different per face)
        for tier, (z, ww, hh) in enumerate([(h * 0.18, 1.2, 2.6), (h * 0.42, 1.6 + 0.2 * (f % 2), 3.2), (h * 0.68, 2.2, 3.6)]):
            kit.box("panel_frame", (0, -w / 2 - 0.04, z - 0.4), (ww + 1.4, 0.08, hh + 0.8), dark, face, base=True)
            n = 1 if tier == 0 else (2 if f % 2 == 0 else 3)
            for k in range(n):
                px = (k - (n - 1) / 2) * (ww + 0.2) / max(1, n - 1) if n > 1 else 0
                kit.opening("lobed_arch", (px, -w / 2 + 0.25, z), ww / n * 0.9 + 0.3, hh, 0.33, kit.M.dark, face)
        kit.box("lattice", (0, -w / 2 - 0.05, h * 0.86), (w * 0.8, 0.08, 1.2), dark, face, base=True)
    kit.box("tile_band", (0, 0, h - 1.4), (w + 0.1, w + 0.1, 1.0), tile, e, base=True)
    for k in range(4):  # stepped merlons
        for side in range(4):
            a = side * math.pi / 2
            px = -w / 2 + 0.6 + k * (w - 1.2) / 3
            kit.box("merlon", (px * math.cos(a) - (-w / 2) * math.sin(a), px * math.sin(a) + (-w / 2) * math.cos(a), h),
                    (0.7, 0.7, 0.9), stone, e, base=True, rot=(0, 0, a))
    # lantern tower, ribbed dome, the three copper balls
    lw = w * 0.42
    kit.box("lantern", (0, 0, h), (lw, lw, 4.2), stone, e, base=True)
    kit.box("lantern_tile", (0, 0, h + 3.0), (lw + 0.08, lw + 0.08, 0.7), tile, e, base=True)
    for f in range(4):
        face = kit.empty("lface", (0, 0, h), (0, 0, f * math.pi / 2), e)
        kit.opening("lantern_arch", (0, -lw / 2 + 0.25, 0.6), 0.8, 2.0, 0.3, kit.M.dark, face)
    kit.dome("lantern_dome", (0, 0, h + 4.2), lw * 0.45, tile, h=1.0, segs=12, parent=e)
    copper = kit.mat("koutoubia_copper", "#D9A93B", 0.3)
    for k, r in enumerate((0.55, 0.45, 0.35)):
        kit.ico("ball", (0, 0, h + 5.8 + k * 1.05), r, copper, e)
    kit.cyl("spike", (0, 0, h + 8.6), 0.06, 1.0, copper, 6, e)
