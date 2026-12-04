"""Srimangal (Sreemangal), the tea capital of Bangladesh.

Checked against Wikipedia photos (4 Dec 2026): rounded hills covered in
neat, clipped rows of tea bushes, tall thin shade trees scattered through
them with light open crowns, and the railway through the Lawachara forest.
Added from common knowledge: tea pickers with baskets and a planter's
bungalow with a red tin roof. Not to scale. 1 unit = 1.2 m."""
import math

from cities._common import lamps

CITY = {
    "id": "srimangal",
    "title": "Tea gardens",
    "places": ["srimangal-bd"],
    "lat": 24.3065, "lon": 91.7296, "tz_hours": 6,
    "north_deg": 0.0,
    "ortho_scale": 92,
    "target": (2.5, 0, 10),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    tea = kit.mat("tea_bush", "#3F7F3A", 0.9)
    tea_light = kit.mat("tea_bush_light", "#5D9C46", 0.9)
    soil = kit.mat("tea_soil", "#8C6A48", 0.95)
    kit.diorama(52)
    # two rounded hills of tea, contoured rows on each
    for hx, hy, hr, hh in [(-8.0, 4.0, 17.0, 7.0), (14.0, 12.0, 12.0, 5.0)]:
        prof = [(hr, 0), (hr * 0.85, hh * 0.45), (hr * 0.55, hh * 0.85), (0, hh)]
        kit.lathe("hill", prof, tea, 28, (hx, hy, 0))  # the whole hill is tea

        def radius_at(z):
            for (r0, z0), (r1, z1) in zip(prof, prof[1:]):
                if z0 <= z <= z1:
                    return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
            return 0.0
        # clipped rows following the contours: lighter ridges standing proud
        for k in range(7):
            z = hh * (0.06 + 0.12 * k)
            r = radius_at(z) + 0.35
            kit.lathe("tea_row", [(r + 0.15, 0), (r + 0.1, 0.45), (r - 1.1, 0.55), (r - 1.3, 0)],
                      tea_light, 28, (hx, hy, z))
    # tall shade trees with open crowns
    for _ in range(12):
        x, y = rnd.uniform(-22, 22), rnd.uniform(-10, 22)
        h = rnd.uniform(7, 10)
        kit.beam("shade_trunk", (x, y, 0), (x + rnd.uniform(-.5, .5), y, h), 0.22, M.trunk)
        kit.ico("shade_crown", (x, y, h + 0.4), rnd.uniform(1.6, 2.2), rnd.choice(M.leaves), squash=0.45)
    # planter's bungalow
    b = kit.empty("Bungalow", (-17.0, -12.0, 0))
    kit.box("house", (0, 0, 0), (8, 6, 3.6), kit.mat("bungalow_white", "#F3EFE6", 0.8), b, base=True)
    kit.box("veranda", (0, -3.6, 0), (8.6, 1.4, 0.4), M.stone, b, base=True)
    for k in range(5):
        kit.cyl("post", (-3.8 + k * 1.9, -4.1, 1.8), 0.12, 3.6, M.stone, 8, b)
    kit.gable("tin_roof", (0, -0.6, 3.6), 9.4, 8.4, 2.6, kit.mat("tin_red", "#B23A2E", 0.5), b)
    for k in (-2.4, 0, 2.4):
        kit.opening("win", (k, -3.05, 0.8), 1.0, 1.6, 0.2, M.window_glow, b, pointed=False)
    # tea pickers with baskets
    sari = ["#D8343A", "#E7A321", "#2E62B5", "#B03A9A", "#1F9A6A"]
    for k, (x, y) in enumerate([(-2, -9), (2, -6), (6, -10), (-6, -4), (9, -3)]):
        p = kit.empty("picker", (x, y, 0.0))
        kit.cyl("body", (0, 0, 0.75), 0.32, 1.5, kit.mat(f"sari_{sari[k]}", sari[k], 0.7), 8, p, r2=0.2)
        kit.ico("head", (0, 0, 1.7), 0.22, kit.mat("skin", "#7A5238", 0.8), p)
        kit.cyl("basket", (0.1, 0.35, 1.35), 0.32, 0.5, kit.mat("cane", "#B48A54", 0.9), 10, p, r2=0.22)
    # the railway along the front edge, a green train
    kit.box("ballast", (0, -21.5, 0), (52, 3.2, 0.25), kit.mat("ballast", "#8E8A84", 0.95), base=True)
    for k in range(26):
        kit.box("sleeper", (-25 + k * 2, -21.5, 0.25), (0.4, 2.6, 0.12), kit.mat("sleeper", "#5A4632", 0.9), base=True)
    for sy in (-0.7, 0.7):
        kit.box("rail", (0, -21.5 + sy, 0.37), (52, 0.12, 0.12), M.steel, base=True)
    green = kit.mat("train_green", "#2F6E4A", 0.5)
    for k in range(2):
        car = kit.empty("coach", (8 - k * 12.5, -21.5, 0.5))
        kit.box("body", (0, 0, 0.4), (11.8, 2.8, 2.6), green, car, base=True)
        kit.box("windows", (0, 0, 1.6), (11.0, 2.84, 0.7), M.window_glow, car, base=True)
        kit.box("roof", (0, 0, 3.0), (11.8, 2.6, 0.3), kit.mat("train_roof", "#C9CCD1", 0.6), car, base=True)
    lamps(kit, ((-12, -16.5), (-22, -16.5)), height=3.5)
