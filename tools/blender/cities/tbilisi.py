"""Tbilisi: the Holy Trinity Cathedral, Sameba (1995-2004).

Reference: Wikipedia (Holy Trinity Cathedral of Tbilisi; 6 Dec 2026)
and general knowledge of published photos, shapes and colours only: a
tall Georgian cross-domed cathedral of pale sandstone, steep gabled
arms stepping up to a very tall many-sided drum with a gilded
dome and gilded cross; low chapels at the corners, a broad stair and
gardens on Elia hill, and a separate bell tower. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "tbilisi",
    "national_of": "GE",
    "title": "Holy Trinity Cathedral",
    "places": ["tbilisi-ge"],
    "lat": 41.6973, "lon": 44.8169, "tz_hours": 4,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (1.0, 0, 16),
}


def build(kit):
    M = kit.M
    sand = kit.mat("sameba_stone", "#E3D3B2", 0.85)
    roof = kit.mat("sameba_roof", "#CDB98F", 0.7)
    gold = kit.mat("sameba_gold", "#D8AB3E", 0.3)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("terrace", (0, 4.0, 0), (36, 28, 2.0), kit.mat("terrace_stone", "#CFC4AE", 0.85), base=True)
    for i in range(8):   # the broad stair up to the terrace
        kit.box("stair", (0, -10.0 - 0.6 * (7 - i), 0), (14, 0.65, 0.25 * (i + 1)), M.stone, base=True)
    for sx in (-1, 1):
        kit.box("garden", (sx * 16, -13, 0.06), (14, 9, 0.1), M.grass, base=True)

    cx, cy, z0 = 1.0, 6.0, 2.0
    kit.box("nave", (cx, cy, z0), (9, 24, 12), sand, base=True)
    kit.gable("nave_roof", (cx, cy, z0 + 12), 24.4, 9.4, 3.6, roof, rot=(0, 0, math.pi / 2))
    kit.box("transept", (cx, cy, z0), (24, 9, 11.9), sand, base=True)
    kit.gable("transept_roof", (cx, cy, z0 + 11.9), 24.4, 9.4, 3.6, roof)
    for sx in (-1, 1):   # corner chapels
        for sy in (-1, 1):
            px, py = cx + sx * 8.0, cy + sy * 8.0
            kit.box("chapel", (px, py, z0), (6, 6, 7.0), sand, base=True)
            kit.cyl("chapel_drum", (px, py, z0 + 7.0 + 1.2), 1.5, 2.4, sand, 12)
            kit.cyl("chapel_cone", (px, py, z0 + 9.4 + 1.0), 1.7, 2.0, roof, 12, r2=0.0)
    kit.box("crossing", (cx, cy, z0 + 11.8), (8.6, 8.6, 4.2), sand, base=True)
    kit.cyl("main_drum", (cx, cy, z0 + 16.0 + 6.0), 3.6, 12.0, sand, 12)
    for i in range(12):
        a = 2 * math.pi * (i + 0.5) / 12
        kit.box("drum_window", (cx + math.cos(a) * 3.48, cy + math.sin(a) * 3.48, z0 + 20.0), (0.7, 0.3, 4.0),
                M.window_glow, rot=(0, 0, a + math.pi / 2), base=True)
    kit.cyl("drum_cornice", (cx, cy, z0 + 28.1), 3.9, 0.3, sand, 12)
    kit.dome("gold_dome", (cx, cy, z0 + 28.2), 3.8, gold, h=4.6, segs=16)
    kit.cyl("dome_neck", (cx, cy, z0 + 32.8 + 0.3), 0.5, 0.6, gold, 8)
    kit.cyl("cross_post", (cx, cy, z0 + 33.4 + 1.6), 0.18, 3.2, gold, 6)
    kit.box("cross_bar", (cx, cy, z0 + 35.6), (1.6, 0.2, 0.2), gold)
    for x in (-2.5, 2.5):
        kit.opening("west_door", (cx + x, cy - 11.95, z0), 1.6, 4.0, 0.12, M.window_glow, pointed=False)
    wash(kit, (cx, cy, z0), 36.0, 12.0, energy=1.1)
    # the bell tower, front right
    bx, by = 15.0, -4.0
    kit.box("bell_tower", (bx, by, 2.0), (3.6, 3.6, 12.0), sand, base=True)
    kit.opening("belfry", (bx, by - 1.78, 10.0), 1.4, 2.6, 0.12, M.dark, pointed=False)
    kit.cyl("bell_cone", (bx, by, 14.0 + 1.2), 2.3, 2.4, gold, 8, r2=0.0)

    for x, y in ((-21, 2), (-21, 12), (-14, 19), (21, 12), (14, 19), (22, 2)):
        kit.conifer(x, y, 1.0)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-9, -8), (9, -8)))
    traffic(kit, [(-14, 0, "#E7E2D6"), (6, 1, "#2B2D33"), (18, 0, "#F2C31B", "van")])
