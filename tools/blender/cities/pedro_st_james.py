"""Cayman Islands: Pedro St. James.

Drawn from general knowledge of published photos, shapes and colours
only: the "birthplace of democracy" in the Cayman Islands (1780), a
three-storey Georgian great house of pale lime-plastered stone under a
steep hipped roof of grey cedar shingles, wrapped on the sea side by
two tiers of deep wooden verandas with slender posts and white rails,
louvred shutters; on a low limestone bluff over the turquoise sea, with
lawns, sea grape and palms. 1 unit = 1 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "pedro_st_james",
    "national_of": "KY",
    "title": "Pedro St. James",
    "places": ["george-town-ky"],
    "lat": 19.2700, "lon": -81.2900, "tz_hours": -5,
    "north_deg": 0.0,
    "ortho_scale": 90,
    "target": (0.0, 2, 8),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    plaster = kit.mat("pedro_plaster", "#E6DFCF", 0.85)
    shingle = kit.mat("pedro_shingle", "#6F6A63", 0.8)
    wood = kit.mat("pedro_wood", "#F2EFE8", 0.6)
    shutter = kit.mat("pedro_shutter", "#4E7A6A", 0.7)
    sea = kit.mat("cayman_sea", "#2EB8C4", 0.1)
    lime = kit.mat("ironshore", "#B8AE98", 0.95)
    kit.diorama(52)
    kit.box("sea", (0, 20.0, 0), (52, 12.0, 0.07), sea, base=True)
    kit.box("bluff", (0, 13.0, 0), (52, 2.0, 1.2), lime, base=True)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("drive", (0, -11.0, 0), (4.0, 14.0, 0.06), M.plaza, base=True)

    # the great house, its broad side to the camera, verandas on the front
    W, D = 18.0, 8.0
    fy = -2.0
    kit.box("house", (0, fy + D / 2, 0.0), (W, D, 9.6), plaster, base=True)
    for z in (0.0, 3.2):   # two tiers of verandas
        kit.box("veranda_floor", (0, fy - 1.5, z + 0.4), (W + 1.0, 3.0, 0.3), wood, base=True)
        for k in range(10):
            x = -W / 2 - 0.4 + k * (W + 0.8) / 9
            kit.cyl("veranda_post", (x, fy - 2.9, z + 0.7 + 1.25), 0.1, 2.5, wood, 6)
        kit.box("veranda_rail", (0, fy - 2.9, z + 1.6), (W + 0.8, 0.08, 0.1), wood, base=True)
        for k in range(int(W / 0.5)):
            kit.box("baluster", (-W / 2 + 0.25 + k * 0.5, fy - 2.9, z + 0.7), (0.05, 0.05, 0.9), wood, base=True)
    kit.box("veranda_roof", (0, fy - 1.5, 6.4), (W + 1.4, 3.6, 0.2), shingle, base=True)
    for row, z in enumerate((1.0, 4.2, 7.2)):
        for k in range(5):
            x = -7.2 + k * 3.6
            kit.box("shutter_l", (x - 0.6, fy - 0.06, z), (0.55, 0.1, 1.6), shutter, base=True)
            kit.box("shutter_r", (x + 0.6, fy - 0.06, z), (0.55, 0.1, 1.6), shutter, base=True)
            kit.box("window", (x, fy - 0.03, z), (0.7, 0.08, 1.6), M.window_glow, base=True)
    kit.prism("roof", [(-W / 2 - 0.4, -D / 2 - 0.4), (W / 2 + 0.4, -D / 2 - 0.4), (W / 2 + 0.4, D / 2 + 0.4),
                       (-W / 2 - 0.4, D / 2 + 0.4)], 4.6, shingle, loc=(0, fy + D / 2, 9.6), top_scale=0.3)
    for sx in (-1, 1):
        kit.box("chimney", (sx * 5.0, fy + D / 2 + 1.0, 11.0), (0.9, 0.9, 3.2), plaster, base=True)
    # outbuildings: the cookhouse and the stone wall
    kit.box("cookhouse", (-16.0, 4.0, 0.0), (5.0, 4.0, 3.2), plaster, base=True)
    kit.gable("cookhouse_roof", (-16.0, 4.0, 3.2), 5.4, 4.4, 2.0, shingle)
    kit.box("wall", (0, 11.5, 0.0), (44.0, 0.5, 1.1), lime, base=True)
    for (x, y) in ((-22, -8), (-12, -9), (12, -9), (22, -8), (-21, 8), (20, 8)):
        kit.palm(x, y, rnd.uniform(0.95, 1.1))
    for (x, y) in ((-9, 9), (9, 9), (16, 2), (-17, -3)):
        kit.ico("sea_grape", (x, y, 0.8), 1.4, rnd.choice(M.leaves), squash=0.7)
    kit.boat(-10.0, 21.0, 0.2, 7.0, "#F2F0EA")
    wash(kit, (0, fy, 0.0), 12.0, 10.0, energy=0.22)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-3, -7), (3, -7)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#3E78B8"), (10, 0, "#2B2D33", "van"), (21, 1, "#E8C547")])
