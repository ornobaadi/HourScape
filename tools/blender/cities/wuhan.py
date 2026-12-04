"""Wuhan: the Yellow Crane Tower (rebuilt 1985) on Snake Hill above the
Yangtze.

Checked against a Wikipedia photo (4 Dec 2026): five storeys, each with a
wide skirt of yellow-glazed tile roof and sharply upturned corners, red
columns and orange-red walls between, a cross-shaped plan with gabled
projections on the lower floors, a pointed top roof with a gold gourd
finial, on a stone terrace among trees. 51 m tall. 1 unit = 1.2 m."""
import math

from cities._common import eave_roof, lamps, wash

CITY = {
    "id": "wuhan",
    "title": "Yellow Crane Tower",
    "places": ["wuhan-cn"],
    "lat": 30.5468, "lon": 114.3014, "tz_hours": 8,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.5, 0, 20),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    yellow = kit.mat("crane_yellow_tile", "#E0A62A", 0.45)
    red = kit.mat("crane_red", "#B23A26", 0.7)
    stone = kit.mat("crane_stone", "#CFC8B8", 0.85)
    gold = kit.mat("crane_gold", "#D7A93B", 0.35)
    kit.diorama(52)
    kit.lathe("snake_hill", [(25, 0), (22, 1.5), (16, 3.0), (0, 3.4)], M.grass, 32, (0, 2, 0))
    t = kit.empty("YellowCrane", (0, 2.0, 3.4))
    kit.box("terrace", (0, 0, 0), (20, 20, 1.6), stone, t, base=True)
    for k in range(6):
        kit.box("steps", (0, -10.6 - k * 0.6, 0), (6, 0.6, 1.6 - k * 0.27), stone, t, base=True)
    z = 1.6
    for lvl in range(5):
        w = 12.0 - lvl * 1.3
        h = 4.2 if lvl == 0 else 3.4
        kit.box("storey", (0, 0, z), (w, w, h), red, t, base=True)
        for k in range(4):
            e = kit.empty("face", (0, 0, z), (0, 0, k * math.pi / 2), t)
            kit.box("lattice", (0, -w / 2 - 0.05, 0.6), (w * 0.6, 0.1, h * 0.6), M.window_glow, e, base=True)
            for c in (-1, 1):
                kit.box("column", (c * w * 0.42, -w / 2 - 0.2, 0), (0.4, 0.4, h), red, e, base=True)
            if lvl < 3:  # gabled projections: the cross-shaped plan
                kit.box("wing", (0, -w / 2 - 1.2, 0), (w * 0.5, 2.4, h * 0.9), red, e, base=True)
                kit.gable("wing_roof", (0, -w / 2 - 1.4, h * 0.9), w * 0.62, 3.0, 1.6, yellow, e)
        z += h
        eave_roof(kit, (0, 0, z), w + 4.5, w + 4.5, 1.6, yellow, t, flare=1.9, top_scale=0.68)
        z += 1.1
    eave_roof(kit, (0, 0, z), 9.5, 9.5, 5.5, yellow, t, flare=1.6, top_scale=0.04)
    kit.cyl("gourd_stem", (0, 0, z + 6.0), 0.3, 1.2, gold, 8, t)
    kit.ico("gourd_low", (0, 0, z + 6.8), 0.65, gold, t)
    kit.ico("gourd_high", (0, 0, z + 7.8), 0.45, gold, t)
    for _ in range(14):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(13, 23)
        x, y = math.cos(a) * r, 2 + math.sin(a) * r
        if -18 < y < -9 and abs(x) < 6:
            continue
        if abs(x) < 25 and abs(y) < 25:
            kit.tree(x, y, rnd.uniform(1.0, 1.4))
    lamps(kit, ((-6, -16), (6, -16)), height=4.0)
    wash(kit, (0, 2, 3.4), 30, 10, energy=1.1)
