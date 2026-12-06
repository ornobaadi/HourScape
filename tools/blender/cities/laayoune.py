"""Western Sahara: dunes and a Sahrawi camp near Laayoune.

Drawn from general knowledge of published photos, shapes and colours
only: the Saharan coast around Laayoune: big golden-orange sand dunes
with sharp crests running down to the Atlantic; a camp of low khaima
tents of dark woven camel hair and pale canvas, a fire with a teapot,
camels resting; a few acacias; on the near side, the edge of the town:
whitewashed and sand-coloured cube houses with small domes and a
mosque with a square minaret. The national scene, placed at
Laayoune. 1 unit = 3 m."""
import math

from cities._common import hill, lamps, traffic

CITY = {
    "id": "laayoune",
    "national_of": "EH",
    "title": "Saharan dunes, Laayoune",
    "places": ["laayoune-eh"],
    "lat": 27.1536, "lon": -13.2033, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 3, 8),
}


def khaima(kit, x, y, yaw, cloth):
    e = kit.empty("khaima", (x, y, 0.06), (0, 0, yaw))
    kit.prism("tent", [(-3.2, -2.2), (3.2, -2.2), (3.2, 2.2), (-3.2, 2.2)], 2.4, cloth, parent=e, top_scale=0.35)
    kit.box("tent_door", (0, -2.2, 0.0), (1.6, 0.1, 1.2), kit.M.dark, e, base=True)
    for sx in (-1, 1):
        kit.cyl("tent_pole", (sx * 0.8, 0, 1.6), 0.07, 3.2, kit.M.trunk, 6, parent=e)


def camel(kit, x, y, yaw, coat):
    e = kit.empty("camel", (x, y, 0.06), (0, 0, yaw))
    kit.box("camel_body", (0, 0, 1.2), (2.0, 0.8, 0.9), coat, e, base=True)
    kit.ico("camel_hump", (0, 0, 2.2), 0.55, coat, parent=e, squash=0.8)
    kit.beam("camel_neck", (0.9, 0, 1.8), (1.6, 0, 2.7), 0.3, coat, parent=e)
    kit.box("camel_head", (1.85, 0, 2.55), (0.7, 0.3, 0.35), coat, e, base=True)
    for lx in (-0.7, 0.7):
        for ly in (-0.25, 0.25):
            kit.box("camel_leg", (lx, ly, 0.0), (0.16, 0.16, 1.2), coat, e, base=True)


def build(kit):
    M, rnd = kit.M, kit.rnd
    sand = kit.mat("sahara_sand", "#E2A866", 0.95)
    sand2 = kit.mat("sahara_sand_shade", "#CC8F52", 0.95)
    sand3 = kit.mat("sahara_sand_pale", "#EBC08A", 0.95)
    sea = kit.mat("eh_atlantic", "#2E7FA8", 0.12)
    white = kit.mat("eh_white", "#F1ECE2", 0.75)
    beige = kit.mat("eh_beige", "#E2CFAE", 0.85)
    kit.diorama(52)
    kit.box("desert", (0, 0, 0), (52, 52, 0.05), sand3, base=True)
    kit.box("atlantic", (-19.0, 12.0, 0), (14.0, 28.0, 0.07), sea, base=True)
    kit.box("surf", (-12.2, 12.0, 0), (0.8, 28.0, 0.09), kit.mat("surf", "#EEF3F2", 0.4), base=True)
    # the dunes: long crests behind the camp
    for (x, y, rx, ry, h, m) in ((2.0, 18.0, 16.0, 6.0, 9.0, sand), (16.0, 14.0, 10.0, 5.0, 6.5, sand2),
                                 (-4.0, 10.0, 9.0, 4.0, 4.0, sand2), (18.0, 22.0, 9.0, 4.0, 7.0, sand),
                                 (-8.0, 22.0, 7.0, 3.0, 5.0, sand)):
        hill(kit, "dune", x, y, rx, ry, h, m, n=16, rough=0.08, top=0.05, power=0.9)
    # the camp
    dark = kit.mat("khaima_dark", "#3E332C", 0.9)
    pale = kit.mat("khaima_pale", "#E8DFCC", 0.9)
    khaima(kit, -3.0, 1.0, 0.1, dark)
    khaima(kit, 6.0, 2.0, -0.15, pale)
    khaima(kit, 13.0, 0.0, 0.2, dark)
    kit.cyl("fire", (2.0, -3.0, 0.15), 0.6, 0.2, kit.mat("embers", "#5A4A40", 0.9, "#FF8A3A", 3.0, night=True), 10)
    kit.cyl("teapot", (2.8, -3.2, 0.3), 0.18, 0.4, M.steel, 8)
    kit.box("rug", (0.0, -4.0, 0.06), (3.2, 2.0, 0.04), kit.mat("rug_red", "#A63A2C", 0.9), base=True)
    coats = [kit.mat("camel_tan", "#C79A62", 0.9), kit.mat("camel_cream", "#DCC08E", 0.9)]
    for (x, y, yaw) in ((-9.0, -5.0, 0.6), (8.0, -6.0, 2.4), (14.0, -4.5, -0.4), (-6.0, 6.0, 1.2)):
        camel(kit, x, y, yaw, rnd.choice(coats))
    for (x, y) in ((-16, -10), (19, -10), (22, 4)):
        kit.cyl("acacia_trunk", (x, y, 1.3), 0.18, 2.6, M.trunk, 6)
        kit.cyl("acacia_crown", (x, y, 2.9), 2.2, 0.7, M.leaves[1], 12, r2=1.7)
    # the edge of town by the road: cube houses with domes, a mosque
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    for (x, w, h, dome) in ((-21.0, 5.0, 4.0, True), (-15.0, 5.0, 5.0, False), (13.0, 5.0, 4.5, True),
                            (19.0, 5.0, 4.0, False), (24.0, 3.0, 3.5, False)):
        m = rnd.choice([white, beige])
        kit.box("cube_house", (x, -14.5, 0.05), (w, 5.0, h), m, base=True)
        kit.box("house_door", (x, -17.03, 0.05), (1.0, 0.08, 2.0), M.window_glow, base=True)
        if dome:
            kit.dome("house_dome", (x, -14.5, h + 0.05), 1.4, m, h=1.2, segs=12)
    mx = -4.0
    kit.box("mosque", (mx, -14.0, 0.05), (9.0, 6.0, 5.0), white, base=True)
    kit.dome("mosque_dome", (mx, -14.0, 5.05), 2.2, kit.mat("dome_green", "#3F8A5E", 0.5), h=2.0, segs=16)
    kit.box("minaret", (mx + 5.2, -16.0, 0.05), (2.2, 2.2, 13.0), white, base=True)
    kit.box("minaret_top", (mx + 5.2, -16.0, 13.05), (1.6, 1.6, 2.0), white, base=True)
    kit.dome("minaret_dome", (mx + 5.2, -16.0, 15.05), 0.9, kit.mat("dome_green", "#3F8A5E", 0.5), h=1.0, segs=10)
    for k in range(3):
        kit.opening("mosque_arch", (mx - 3.0 + k * 2.6, -16.95, 0.6), 1.2, 2.8, 0.15, M.window_glow)
    lamps(kit, ((-10, -18.0), (8, -18.0)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-1, 1, "#E8C547"), (12, 0, "#F2F0EA", "van"), (21, 1, "#2B2D33")])
