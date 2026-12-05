"""Montevideo: Palacio Salvo on Plaza Independencia (1928).

Reference: Wikipedia (Palacio Salvo; 6 Dec 2026) and general knowledge
of published photos, shapes and colours only: an eclectic skyscraper of
beige stone, a broad block of offices and flats with ornate bay
windows, rising in setback stages to an octagonal tower with a domed
top and a lantern spire; Plaza Independencia in front with palms and
the bronze equestrian statue of Artigas on its tall granite plinth.
Scaled down for the tile. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "montevideo",
    "national_of": "UY",
    "title": "Palacio Salvo",
    "places": ["montevideo-uy"],
    "lat": -34.9066, "lon": -56.1993, "tz_hours": -3,
    "north_deg": 0.0,
    "ortho_scale": 106,
    "target": (1.0, 2, 20),
}


def build(kit):
    M = kit.M
    stone = kit.mat("salvo_stone", "#D8C8A8", 0.85)
    trim = kit.mat("salvo_trim", "#C4B08C", 0.85)
    roof = kit.mat("salvo_roof", "#7E8A86", 0.55)
    bronze = kit.mat("artigas_bronze", "#4E4535", 0.4)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plaza_independencia", (0, -8, 0), (52, 20, 0.06), M.plaza, base=True)
    kit.road(3.6, 4.4, 52)

    cx, cy = 2.0, 14.0
    kit.box("salvo_block", (cx, cy, 0.0), (26, 10, 18.0), stone, base=True)
    kit.box("block_cornice", (cx, cy, 18.0), (26.6, 10.6, 0.8), trim, base=True)
    for r in range(5):
        kit.box("block_windows", (cx, cy - 5.02, 2.0 + r * 3.2), (24, 0.12, 1.6), M.window_glow, base=True)
    for x in (-9.0, -3.0, 3.0, 9.0):   # bay windows
        kit.box("bay", (cx + x, cy - 5.4, 4.0), (2.4, 1.0, 13.0), trim, base=True)
    kit.box("salvo_stage1", (cx, cy, 18.8), (16, 9, 7.0), stone, base=True)
    for r in range(2):
        kit.box("stage1_windows", (cx, cy - 4.52, 20.0 + r * 3.0), (14.5, 0.12, 1.5), M.window_glow, base=True)
    kit.box("stage1_cornice", (cx, cy, 25.8), (16.6, 9.6, 0.6), trim, base=True)
    kit.cyl("salvo_tower", (cx, cy, 26.4 + 6.0), 4.2, 12.0, stone, 8, rot=(0, 0, math.pi / 8))
    for r in range(3):
        kit.cyl("tower_band", (cx, cy, 28.6 + r * 3.6), 4.27, 0.9, M.window_glow, 8, rot=(0, 0, math.pi / 8))
    kit.cyl("tower_cornice", (cx, cy, 38.6), 4.6, 0.5, trim, 8, rot=(0, 0, math.pi / 8))
    kit.cyl("tower_drum", (cx, cy, 38.85 + 1.5), 3.2, 3.0, stone, 8, rot=(0, 0, math.pi / 8))
    kit.dome("tower_dome", (cx, cy, 41.85), 3.3, roof, h=3.6, segs=16)
    kit.cyl("lantern", (cx, cy, 45.45 + 1.0), 0.8, 2.0, trim, 8)
    kit.cyl("lantern_spire", (cx, cy, 47.45 + 1.3), 0.6, 2.6, roof, 8, r2=0.05)
    for sx in (-1, 1):   # corner turrets on the block
        kit.cyl("corner_turret", (cx + sx * 12.0, cy - 4.0, 18.8 + 1.5), 1.2, 3.0, stone, 8)
        kit.dome("turret_dome", (cx + sx * 12.0, cy - 4.0, 21.8), 1.25, roof, h=1.4)
    wash(kit, (cx, cy, 0), 48.0, 13.0, energy=1.2)
    # Artigas on horseback, on his plinth
    ax, ay = -2.0, -8.0
    granite = kit.mat("artigas_granite", "#7D736A", 0.6)
    kit.box("artigas_step", (ax, ay, 0.06), (6.0, 7.0, 1.0), granite, base=True)
    kit.box("artigas_plinth", (ax, ay, 1.06), (3.4, 5.0, 6.0), granite, base=True)
    z = 7.06
    kit.cyl("horse_body", (ax, ay, z + 1.9), 0.85, 3.6, bronze, 8, rot=(math.pi / 2, 0, 0))
    kit.beam("horse_neck", (ax, ay - 1.7, z + 2.3), (ax, ay - 2.4, z + 3.8), 0.65, bronze)
    kit.beam("horse_head", (ax, ay - 2.4, z + 3.8), (ax, ay - 3.2, z + 3.3), 0.5, bronze)
    for ly in (-1.3, 1.3):
        for lx in (-0.4, 0.4):
            kit.beam("horse_leg", (ax + lx, ay + ly, z + 1.5), (ax + lx, ay + ly, z), 0.32, bronze)
    kit.cyl("artigas", (ax, ay - 0.1, z + 3.4), 0.5, 2.0, bronze, 8, r2=0.35)
    kit.ico("artigas_head", (ax, ay - 0.1, z + 4.65), 0.38, bronze)
    for x, y in ((-20, -13), (-12, -4), (8, -4), (14, -13), (20, -6), (-20, -4)):
        kit.palm(x, y, 1.0)
    for sx in (-1, 1):
        kit.building(sx * 20.5, 15.0, 10, 10, 13.0, rooftop_tank=0.3, stair_room=0.2)
    lamps(kit, ((-10, -16.5), (10, -16.5), (-10, 0), (10, 0)))
    traffic(kit, [(-15, 0, "#E7E2D6"), (3, 1, "#2B2D33"), (17, 0, "#2E7DD1", "bus")])
    for x, lane, col in ((-8, 0, "#E2B44C"), (12, 1, "#C9C2B0")):
        kit.vehicle(x, 2.4 if lane == 0 else 4.8, 0 if lane == 0 else math.pi, col)
