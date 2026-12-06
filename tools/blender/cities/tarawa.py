"""Tarawa, Kiribati: a maneaba on the lagoon.

Drawn from general knowledge of published photos, shapes and colours
only: the maneaba, the great meeting house at the heart of every
I-Kiribati village (the Parliament at Ambo is built after one): a huge,
steep pandanus-thatch roof coming down almost to the ground on low
coral-stone pillars, open at the sides, its ridge running long and high;
a thin strip of atoll covered in coconut palms, a white sand beach
and the shallow turquoise lagoon, outrigger canoes pulled up on the
sand, small thatched houses (buia) on stilts. 1 unit = 1 m."""
import math

from cities._common import lamps

CITY = {
    "id": "tarawa",
    "national_of": "KI",
    "title": "Maneaba of Tarawa",
    "places": ["tarawa-ki"],
    "lat": 1.3290, "lon": 172.9790, "tz_hours": 12,
    "north_deg": 0.0,
    "ortho_scale": 90,
    "target": (0.0, 3, 7),
}


def canoe(kit, x, y, yaw, hull):
    e = kit.empty("outrigger", (x, y, 0.1), (0, 0, yaw))
    kit.prism("canoe_hull", [(-3.2, -0.3), (3.2, -0.3), (3.6, 0), (3.2, 0.3), (-3.2, 0.3), (-3.6, 0)], 0.5, hull,
              parent=e)
    kit.box("float", (0, 2.2, 0.0), (4.0, 0.25, 0.25), kit.M.trunk, e, base=True)
    for sx in (-1.2, 1.2):
        kit.beam("boom", (sx, 0, 0.45), (sx, 2.2, 0.25), 0.1, kit.M.trunk, parent=e)


def build(kit):
    M, rnd = kit.M, kit.rnd
    thatch = kit.mat("pandanus_thatch", "#B6955E", 0.95)
    coral = kit.mat("coral_stone", "#D9D2C2", 0.9)
    lagoon = kit.mat("tarawa_lagoon", "#3CC6C4", 0.1)
    ocean = kit.mat("tarawa_ocean", "#2A7FB0", 0.12)
    sand = kit.mat("atoll_sand", "#F1E9D3", 0.95)
    kit.diorama(52)
    kit.box("lagoon", (0, -18.0, 0), (52, 16.0, 0.07), lagoon, base=True)
    kit.box("ocean", (0, 22.5, 0), (52, 7.0, 0.07), ocean, base=True)
    kit.box("beach", (0, -9.0, 0), (52, 3.0, 0.12), sand, base=True)
    kit.box("beach_back", (0, 18.0, 0), (52, 2.0, 0.12), sand, base=True)
    kit.box("ground", (0, 4.0, 0), (52, 24.0, 0.08), kit.mat("atoll_ground", "#C9C3A8", 0.95), base=True)
    kit.box("causeway_road", (0, 12.5, 0.08), (52, 3.5, 0.05), M.road, base=True)

    # the maneaba: a huge hipped thatch roof on short coral pillars
    cx, cy, W, D = 0.0, 1.0, 24.0, 14.0
    for k in range(9):
        for sy in (-1, 1):
            x = -W / 2 + 1.0 + k * (W - 2.0) / 8
            kit.box("pillar", (x, cy + sy * (D / 2 - 0.6), 0.08), (0.8, 0.8, 1.6), coral, base=True)
    for sx in (-1, 1):
        for k in range(1, 4):
            kit.box("pillar", (sx * (W / 2 - 0.6), cy - D / 2 + k * D / 4, 0.08), (0.8, 0.8, 1.6), coral, base=True)
    kit.box("floor_mats", (cx, cy, 0.08), (W - 2.0, D - 2.0, 0.08), kit.mat("mats", "#C7B48A", 0.9), base=True)
    for k in range(3):
        kit.cyl("post", (cx - 6.0 + k * 6.0, cy, 0.08 + 6.0), 0.3, 12.0, M.trunk, 8)
    kit.prism("roof", [(-W / 2 - 1.0, -D / 2 - 1.0), (W / 2 + 1.0, -D / 2 - 1.0), (W / 2 + 1.0, D / 2 + 1.0),
                       (-W / 2 - 1.0, D / 2 + 1.0)], 10.5, thatch, loc=(cx, cy, 1.68), top_scale=0.35)
    kit.gable("roof_ridge", (cx, cy, 12.18), W * 0.45, D * 0.35, 2.4, thatch)
    kit.box("eave_shadow", (cx, cy - D / 2 - 0.2, 1.4), (W + 1.6, 0.1, 0.3), M.dark, base=True)
    kit.box("inside_glow", (cx, cy, 0.16), (W - 4.0, D - 4.0, 1.4),
            kit.mat("maneaba_glow", "#6A5A40", 0.8, "#FFC878", 1.5, night=True), base=True)

    # buia houses on stilts
    for (x, y) in ((-20.0, 4.0), (19.0, 3.0), (-16.0, 9.0), (21.0, 8.5)):
        for sx in (-1, 1):
            for sy in (-1, 1):
                kit.cyl("stilt", (x + sx * 1.6, y + sy * 1.3, 0.6), 0.1, 1.2, M.trunk, 6)
        kit.box("buia_floor", (x, y, 1.2), (3.8, 3.2, 0.2), M.trunk, base=True)
        kit.gable("buia_roof", (x, y, 1.4), 4.4, 3.8, 2.6, thatch)
    # coconut palms everywhere
    for k in range(18):
        x = -25 + k * 2.9 + rnd.uniform(-0.8, 0.8)
        y = rnd.choice([-7.0, 14.5, 16.5]) + rnd.uniform(-0.6, 0.6)
        kit.palm(x, y, rnd.uniform(1.0, 1.3), lean=rnd.uniform(0.05, 0.2))
    for (x, y) in ((-14, -4), (14, -5), (-23, 0), (24, -2)):
        kit.palm(x, y, rnd.uniform(1.1, 1.3))
    hulls = [kit.mat("hull_blue", "#3E78B8", 0.7), kit.mat("hull_red", "#C9302C", 0.7),
             kit.mat("hull_wood", "#8A6A48", 0.8)]
    for (x, y, yaw) in ((-9.0, -9.0, 0.1), (-3.0, -9.3, -0.1), (8.0, -9.0, 0.15)):
        canoe(kit, x, y, yaw, rnd.choice(hulls))
    canoe(kit, -16.0, -17.0, 0.4, hulls[0])
    canoe(kit, 14.0, -20.0, -0.3, hulls[2])
    lamps(kit, ((-10, 11.0), (10, 11.0)), height=4.5)
    kit.vehicle(-14.0, 11.8, 0, "#F2F0EA", "van")
    kit.vehicle(8.0, 13.3, math.pi, "#E8C547")
