"""Ashgabat: the Independence Monument (2001).

Reference: Wikipedia (Independence Monument (Turkmenistan); 6 Dec 2026)
and general knowledge of published photos, shapes and colours only: a
white marble base shaped like a Turkmen tent, a ring of arches under a
gilded dome, and a very tall white column rising out of it with a
gilded collar and a golden crescent and stars at the top; golden
statues of heroes along the approach, and the wide white avenue with
fountains and lawns. Scaled down for the tile. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "ashgabat",
    "national_of": "TM",
    "title": "Independence Monument",
    "places": ["ashgabat-tm"],
    "lat": 37.8987, "lon": 58.3685, "tz_hours": 5,
    "north_deg": 0.0,
    "ortho_scale": 104,
    "target": (1.0, 0, 18),
}


def build(kit):
    M = kit.M
    marble = kit.mat("ashgabat_marble", "#F6F5F1", 0.45)
    gold = kit.mat("ashgabat_gold", "#DDB04A", 0.25)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("white_plaza", (0, -1, 0), (52, 34, 0.06), kit.mat("white_paving", "#E9E6DF", 0.7), base=True)
    for sx in (-1, 1):
        kit.box("lawn", (sx * 16, -4, 0.06), (14, 22, 0.1), M.grass, base=True)
        kit.box("fountain_channel", (sx * 7.0, -9.0, 0.06), (2.4, 16, 0.4), marble, base=True)
        kit.box("channel_water", (sx * 7.0, -9.0, 0.2), (1.8, 15.4, 0.3), kit.mat("pool", "#69B6D4", 0.12), base=True)
    # golden heroes along the approach
    for sx in (-1, 1):
        for k in range(3):
            x, y = sx * 10.0, -12.0 + k * 4.5
            kit.box("hero_plinth", (x, y, 0.06), (1.4, 1.4, 1.4), marble, base=True)
            kit.cyl("hero", (x, y, 1.46 + 1.1), 0.4, 2.2, gold, 8, r2=0.28)
            kit.ico("hero_head", (x, y, 3.95), 0.3, gold)

    cx, cy = 0.0, 7.0
    # the tent-shaped base
    kit.lathe("tent_base", [(9.0, 0.0), (9.0, 1.0), (7.6, 1.2), (6.0, 3.6), (4.4, 4.2)], marble, 32,
              loc=(cx, cy, 0.06))
    for i in range(12):
        a = 2 * math.pi * i / 12
        kit.opening("tent_arch", (cx + math.cos(a) * 8.9, cy + math.sin(a) * 8.9, 0.06), 1.6, 0.94, 0.2, M.window_glow,
                    rot=(0, 0, a + math.pi / 2), pointed=False)
    kit.cyl("arch_ring", (cx, cy, 4.26 + 1.5), 4.4, 3.0, marble, 24)
    for i in range(12):
        a = 2 * math.pi * (i + 0.5) / 12
        kit.opening("ring_arch", (cx + math.cos(a) * 4.32, cy + math.sin(a) * 4.32, 4.4), 0.9, 2.4, 0.2, M.dark,
                    rot=(0, 0, a + math.pi / 2))
    kit.dome("gold_dome", (cx, cy, 7.26), 4.6, gold, h=3.4, segs=28)
    # the column
    kit.cyl("column", (cx, cy, 9.5 + 14.0), 1.3, 28.0, marble, 16, r2=0.95)
    for z in (16.0, 30.0):
        kit.cyl("column_collar", (cx, cy, z), 1.6, 0.8, gold, 16)
    kit.cyl("column_head", (cx, cy, 37.5 + 0.8), 1.4, 1.6, gold, 16, r2=0.9)
    kit.cyl("column_spike", (cx, cy, 39.1 + 1.5), 0.3, 3.0, gold, 8, r2=0.05)
    kit.shell("crescent", (cx, cy, 41.6), 1.5, gold, rot=(math.pi / 2, 0, 0), part=0.55, sz=0.4)
    for i in range(5):
        a = math.pi * (0.2 + 0.15 * i)
        kit.ico("star", (cx + math.cos(a) * 2.0, cy - 0.2, 41.6 + math.sin(a) * 1.4 - 1.2), 0.22, gold)
    wash(kit, (cx, cy, 0), 40.0, 9.0, energy=1.2)
    for x in (-22, -18, 18, 22):
        for y in (10, 18):
            kit.conifer(x, y, 1.0)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-12, 2), (12, 2)))
    traffic(kit, [(-15, 0, "#F2F0EA"), (3, 1, "#F2F0EA"), (17, 0, "#F2F0EA")])
