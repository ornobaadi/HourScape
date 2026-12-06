"""Vanuatu: the land-diving tower (Nanggol).

Drawn from general knowledge of published photos, shapes and colours
only: the land dive of Pentecost Island, the ancestor of bungee
jumping: a tall tower of tree trunks and saplings lashed with vines,
built around a living tree on a cleared hillside, its front a ladder of
small jumping platforms rising to about 25 m, the soil below loosened
for the fall; a diver leaping with liana vines tied to the ankles,
villagers dancing below in a line; the dense green bush, banyans and
palms around; the sea beyond. The national scene, placed at Port Vila.
1 unit = 1 m."""
import math

from cities._common import hill

CITY = {
    "id": "port_vila",
    "national_of": "VU",
    "title": "Land diving tower",
    "places": ["port-vila-vu"],
    "lat": -15.7290, "lon": 168.1690, "tz_hours": 11,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 4, 12),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    wood = kit.mat("nanggol_wood", "#8C6A48", 0.9)
    wood_pale = kit.mat("nanggol_sapling", "#B39467", 0.9)
    vine = kit.mat("liana", "#5E6E3A", 0.9)
    soil = kit.mat("dive_soil", "#7A5236", 0.95)
    bush = kit.mat("vu_bush", "#2F6B3B", 0.95)
    skin = kit.mat("skin", "#4E3424", 0.7)
    kit.diorama(52)
    kit.box("sea", (0, 22.5, 0), (52, 7.0, 0.07), kit.mat("vu_sea", "#2A86B0", 0.12), base=True)
    kit.prism("slope", [(-26, -26), (26, -26), (26, 18), (-26, 18)], 0.1, kit.mat("cleared_slope", "#8FAE5C", 0.95),
              top_scale=1.0)
    G = 0.1
    kit.box("dive_ground", (0, -4.0, G), (14.0, 10.0, 0.1), soil, base=True)

    # the tower: four corner trunks round a living tree, crossbars, platforms on the front
    tx, ty = 0.0, 5.0
    H = 25.0
    kit.cyl("living_tree", (tx, ty + 1.0, G + H / 2 + 2.0), 0.6, H + 4.0, M.trunk, 10)
    kit.ico("tree_crown", (tx, ty + 1.0, G + H + 4.0), 3.0, M.leaves[2], squash=0.8)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.beam("corner_trunk", (tx + sx * 3.0, ty + sy * 2.5, G), (tx + sx * 1.0, ty + sy * 1.2, G + H), 0.4,
                     wood)
    for k in range(13):
        z = G + 1.5 + k * 1.9
        f = 1.0 - (k / 13) * 0.65
        w, d = 6.0 * f + 0.6, 5.0 * f + 0.4
        kit.box("crossbar", (tx, ty - d / 2, z), (w, 0.2, 0.2), wood_pale, base=True)
        kit.box("crossbar", (tx, ty + d / 2, z), (w, 0.2, 0.2), wood_pale, base=True)
        kit.box("crossbar", (tx - w / 2, ty, z), (0.2, d, 0.2), wood_pale, base=True)
        kit.box("crossbar", (tx + w / 2, ty, z), (0.2, d, 0.2), wood_pale, base=True)
        if k % 2 == 1:   # jumping platforms sticking out of the front
            px = tx + rnd.uniform(-1.2, 1.2)
            kit.box("platform", (px, ty - d / 2 - 1.2, z), (1.0, 2.4, 0.15), wood_pale, base=True)
            kit.beam("platform_strut", (px, ty - d / 2, z - 1.2), (px, ty - d / 2 - 2.2, z), 0.12, wood)
    for k in range(10):   # diagonal bracing
        z = G + k * 2.4
        kit.beam("brace", (tx - 2.6 + k * 0.1, ty - 2.2, z), (tx + 2.4 - k * 0.1, ty - 2.0, z + 2.4), 0.12, wood)
    # the diver in mid-air with his vines
    dz = G + 9.0
    dx, dy = tx + 0.4, ty - 6.5
    kit.beam("diver_body", (dx, dy, dz), (dx, dy - 0.3, dz - 1.6), 0.35, skin)
    kit.ico("diver_head", (dx, dy - 0.35, dz - 1.9), 0.25, skin)
    kit.beam("diver_arms", (dx - 0.7, dy - 0.2, dz - 1.4), (dx + 0.7, dy - 0.2, dz - 1.4), 0.12, skin)
    for sx in (-0.15, 0.15):
        kit.beam("liana", (dx + sx, dy + 0.1, dz + 0.1), (tx + sx * 4, ty - 3.4, G + 15.0), 0.07, vine)
    # dancers in a line below
    cloth = kit.mat("grass_skirt", "#C9A25A", 0.9)
    for k in range(9):
        x = -9.0 + k * 2.2
        y = -9.5 + 0.5 * math.sin(k)
        kit.cyl("dancer_skirt", (x, y, G + 0.5), 0.35, 1.0, cloth, 8, r2=0.25)
        kit.cyl("dancer_body", (x, y, G + 1.4), 0.25, 0.9, skin, 8)
        kit.ico("dancer_head", (x, y, G + 2.05), 0.2, skin)
    # bush, banyans, palms, a distant island
    for k in range(18):
        x, y = rnd.uniform(-25, 25), rnd.uniform(-2, 17)
        if abs(x - tx) < 8 and y < 13:
            continue
        kit.ico("bush", (x, y, G + 1.4), rnd.uniform(2.0, 3.2), rnd.choice([bush, M.leaves[0], M.leaves[2]]),
                squash=0.75)
    for (x, y) in ((-20, -14), (-14, -17), (15, -16), (21, -12), (-22, 6), (22, 8)):
        kit.palm(x, y, rnd.uniform(1.1, 1.3), lean=0.1)
    hill(kit, "ambrym", 14.0, 24.5, 9.0, 2.0, 6.0, kit.mat("far_island", "#5D7F70", 0.95), rough=0.15, top=0.3)
    for ang in (-130, -50):
        a = math.radians(ang)
        kit.floodlight((tx + math.cos(a) * 18, ty + math.sin(a) * 18, G + 3.0), (tx, ty, G + 14.0), energy=3000,
                       cone_deg=40)
