"""Skopje: the Warrior on a Horse fountain and the Stone Bridge.

Drawn from general knowledge of published photos, shapes and colours
only: a large bronze rider on a rearing horse, raised on a tall round
column over a wide fountain basin ringed with bronze soldiers and
lions, in the middle of Macedonia Square; behind it the Ottoman-era
Stone Bridge of pale stone arches across the Vardar. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "skopje",
    "national_of": "MK",
    "title": "Warrior on a Horse",
    "places": ["skopje-mk"],
    "lat": 41.9961, "lon": 21.4317, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (1.0, 0, 12),
}


def build(kit):
    M = kit.M
    bronze = kit.mat("warrior_bronze", "#5A4A34", 0.35)
    column = kit.mat("column_stone", "#DCD5C6", 0.7)
    bridge = kit.mat("stone_bridge", "#CBBFA6", 0.9)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("macedonia_square", (0, -6, 0), (52, 24, 0.06), kit.mat("square_paving", "#D3CBBC", 0.9), base=True)
    # the Vardar and the Stone Bridge behind
    kit.box("vardar", (0, 13.0, -0.05), (52, 8, 0.1), kit.mat("vardar", "#55806E", 0.12), base=True)
    for y in (8.7, 17.3):
        kit.box("vardar_bank", (0, y, 0.0), (52, 0.6, 1.0), M.stone, base=True)
    kit.box("bridge_deck", (0, 13.0, 3.0), (4.4, 10.4, 0.9), bridge, base=True)
    for i, y in enumerate((9.8, 13.0, 16.2)):
        kit.box("bridge_pier", (0, y, 0.0), (4.4, 1.2, 3.0), bridge, base=True)
    for y in (11.4, 14.6):
        kit.arch("bridge_arch", (0, y, 1.2), 2.0, 0.8, 4.4, bridge, rot=(0, 0, math.pi / 2), segs=10)
    kit.box("far_bank", (0, 21.5, 0), (52, 8, 0.06), M.plaza, base=True)
    for k, col in enumerate(("#E9DCC0", "#D9C9A6", "#EDE6D6")):
        kit.box("far_building", (-16 + k * 16, 22.5, 0), (12, 6, 10 + k * 2), kit.building_mat(f"skopje_{k}", col),
                base=True)

    # the fountain and the column
    cx, cy = 0.0, -4.0
    kit.cyl("fountain_rim", (cx, cy, 0.5), 9.0, 1.0, column, 40)
    kit.cyl("fountain_water", (cx, cy, 0.85), 8.5, 0.4, kit.mat("fountain_water", "#6FA8C8", 0.12), 40)
    kit.cyl("column_base", (cx, cy, 1.0 + 2.0), 3.0, 4.0, column, 24)
    for i in range(8):   # bronze soldiers round the base
        a = 2 * math.pi * i / 8
        kit.cyl("soldier", (cx + math.cos(a) * 3.6, cy + math.sin(a) * 3.6, 1.0 + 0.9), 0.35, 1.8, bronze, 8, r2=0.25)
    kit.cyl("column_shaft", (cx, cy, 5.0 + 5.0), 1.6, 10.0, column, 20)
    kit.cyl("column_capital", (cx, cy, 15.3), 2.3, 0.6, column, 20)
    z = 15.6
    kit.cyl("horse_body", (cx, cy, z + 2.4), 0.9, 3.8, bronze, 10, rot=(math.pi / 2 - 0.5, 0, 0))
    kit.beam("horse_neck", (cx, cy - 1.6, z + 3.2), (cx, cy - 2.0, z + 5.0), 0.7, bronze)
    kit.beam("horse_head", (cx, cy - 2.0, z + 5.0), (cx, cy - 2.8, z + 4.8), 0.55, bronze)
    for lx in (-0.4, 0.4):
        kit.beam("horse_hind_leg", (cx + lx, cy + 1.3, z + 1.6), (cx + lx, cy + 1.6, z), 0.36, bronze)
        kit.beam("horse_fore_leg", (cx + lx, cy - 1.4, z + 3.0), (cx + lx, cy - 2.2, z + 2.2), 0.34, bronze)
    kit.beam("horse_tail", (cx, cy + 1.8, z + 1.8), (cx, cy + 2.4, z + 0.6), 0.3, bronze)
    kit.cyl("rider", (cx, cy, z + 4.2), 0.5, 2.0, bronze, 8, r2=0.35)
    kit.ico("rider_head", (cx, cy - 0.1, z + 5.5), 0.4, bronze)
    kit.beam("rider_sword", (cx + 0.5, cy - 0.2, z + 4.8), (cx + 1.2, cy - 1.0, z + 6.6), 0.16, M.steel)
    wash(kit, (cx, cy, 0), 22.0, 9.0, energy=0.9)
    for x, y in ((-20, -12), (-20, 0), (20, -12), (20, 0)):
        kit.tree(x, y, 0.9)
    lamps(kit, ((-12, -16.5), (12, -16.5), (-12, 5), (12, 5)))
    traffic(kit, [(-15, 0, "#C8202B", "doubledecker"), (3, 1, "#2B2D33"), (17, 0, "#E7E2D6")])
