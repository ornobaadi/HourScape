"""Gitega, Burundi: the royal drums at the Gishora sanctuary.

Drawn from general knowledge of published photos, shapes and colours
only: the drum sanctuary of Gishora near Gitega, where the royal drums
(ingoma) were kept: big round royal huts with tall beehive roofs of
golden thatch inside a woven reed fence (rugo), a cleared dancing
ground where drummers in red, white and green stand in a half circle
behind their tall barrel drums, the great drum in the middle; ficus
trees and banana groves; the green rolling hills of central Burundi.
1 unit = 1 m."""
import math

from cities._common import hill

CITY = {
    "id": "gitega",
    "national_of": "BI",
    "title": "Royal drums of Gishora",
    "places": ["gitega-bi"],
    "lat": -3.4271, "lon": 29.9246, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 90,
    "target": (0.0, 3, 7),
}


def hut(kit, x, y, r, h, thatch, wall):
    kit.cyl("hut_wall", (x, y, 0.9), r * 0.92, 1.8, wall, 16)
    kit.lathe("hut_roof", [(r * 1.05, 0.0), (r * 0.98, h * 0.35), (r * 0.8, h * 0.65), (r * 0.45, h * 0.88),
                           (r * 0.12, h * 0.98), (0.0, h)], thatch, 16, loc=(x, y, 1.6))
    kit.cyl("hut_finial", (x, y, 1.6 + h + 0.5), 0.12, 1.0, kit.M.trunk, 6)
    kit.opening("hut_door", (x, y - r * 0.9, 0.05), 1.0, 1.6, 0.2, kit.M.dark, pointed=False)


def drummer(kit, x, y, yaw, cloth):
    e = kit.empty("drummer", (x, y, 0.06), (0, 0, yaw), scale=1.7)
    skin = kit.mat("skin", "#5A3B2A", 0.7)
    drum = kit.mat("ingoma", "#8A5A36", 0.8)
    kit.cyl("ingoma", (0, -0.8, 0.6), 0.45, 1.2, drum, 12, parent=e, r2=0.32)
    kit.cyl("drum_head", (0, -0.8, 1.22), 0.46, 0.04, kit.mat("drum_head", "#D9C7A2", 0.8), 12, parent=e)
    kit.cyl("body", (0, 0, 0.9), 0.28, 1.8, cloth, 8, parent=e)
    kit.ico("head", (0, 0, 2.0), 0.22, skin, parent=e)
    kit.beam("arm", (0.2, -0.1, 1.5), (0.2, -0.7, 2.2), 0.12, skin, parent=e)
    kit.beam("arm", (-0.2, -0.1, 1.5), (-0.2, -0.6, 1.6), 0.12, skin, parent=e)


def build(kit):
    M, rnd = kit.M, kit.rnd
    thatch = kit.mat("thatch", "#C9A25A", 0.95)
    thatch_old = kit.mat("thatch_old", "#A88746", 0.95)
    wall = kit.mat("reed_wall", "#9B7B4E", 0.95)
    fence = kit.mat("rugo_fence", "#8C6E44", 0.95)
    earth = kit.mat("dance_ground", "#B98A5E", 0.95)
    kit.diorama(52)
    kit.box("earth", (0, -6.0, 0), (30.0, 16.0, 0.06), earth, base=True)
    kit.box("track", (0, -21.5, 0), (52, 5.0, 0.07), kit.mat("red_earth_road", "#A65E3B", 0.95), base=True)
    hill(kit, "hills", -16.0, 24.0, 16.0, 4.0, 9.0, kit.mat("bi_green", "#5F9A4C", 0.95), rough=0.12, top=0.3)
    hill(kit, "hills", 2.0, 25.0, 16.0, 3.5, 7.0, kit.mat("bi_green2", "#6FA857", 0.95), rough=0.12, top=0.3)
    hill(kit, "hills", 18.0, 24.0, 14.0, 4.0, 10.0, kit.mat("bi_green3", "#4E8A44", 0.95), rough=0.12, top=0.3)

    # the royal huts inside the reed fence
    hut(kit, 0.0, 8.0, 5.0, 9.0, thatch, wall)
    hut(kit, -11.0, 7.0, 3.6, 6.5, thatch_old, wall)
    hut(kit, 11.0, 7.5, 3.8, 6.8, thatch, wall)
    for k in range(60):   # the rugo: a ring of woven reed panels
        a = math.radians(200 + k * 140 / 59)
        x, y = 17.0 * math.cos(a), 6.0 + 11.0 * math.sin(a) * -1
        kit.box("rugo", (x, y, 0.0), (1.0, 0.25, 2.2), fence, base=True,
                rot=(0, 0, a + math.pi / 2))
    # drummers in a half circle, the great drum in the middle
    cloths = [kit.mat("cloth_red", "#C0392B", 0.8), kit.mat("cloth_white", "#EEEAE0", 0.8),
              kit.mat("cloth_green", "#2E8B57", 0.8)]
    for k in range(9):
        a = math.radians(200 + k * 140 / 8)
        x, y = 9.0 * math.cos(a), -3.0 - 4.5 * math.sin(a)
        drummer(kit, x, y, a + math.pi / 2, cloths[k % 3])
    drummer(kit, 0.0, -7.0, 0.0, cloths[0])   # the lead drummer in front
    # ficus and bananas
    for (x, y, s) in ((-21, -2, 1.7), (21, -3, 1.6), (-20, 12, 1.5), (21, 13, 1.6)):
        kit.tree(x, y, s)
    banana = kit.mat("banana_leaf", "#5DAA4A", 0.8)
    for (x, y) in ((-23, -14), (-19, -16), (19, -15), (23, -13), (-14, 17), (15, 18)):
        kit.cyl("banana_stem", (x, y, 1.2), 0.18, 2.4, kit.M.trunk, 6)
        for k in range(5):
            a = k * 2 * math.pi / 5
            kit.beam("banana_leaf", (x, y, 2.4), (x + 1.6 * math.cos(a), y + 1.6 * math.sin(a), 2.0), 0.55, banana,
                     d=0.06)
    for ang in (-120, -60):
        a = math.radians(ang)
        kit.floodlight((math.cos(a) * 16, 2 + math.sin(a) * 16, 3.0), (0, 2, 3), energy=1800, cone_deg=55)
