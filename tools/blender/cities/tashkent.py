"""Tashkent: Amir Timur Square.

Checked against Wikipedia (Amir Timur Square, Tashkent Chimes; 5 Dec
2026), shapes and colours only: a round tree-lined park with a bronze
statue of Amir Timur on horseback on a tall dark granite pedestal at its
centre; beside it the Tashkent Chimes, a pale clock tower over arcaded
wings (1947); behind, the Hotel Uzbekistan, a tall slab with a fine
oriental lattice over its face. Statue enlarged for the tile.
1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "tashkent",
    "national_of": "UZ",
    "title": "Amir Timur Square",
    "places": ["tashkent-uz"],
    "lat": 41.3111, "lon": 69.2797, "tz_hours": 5,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.0, 0, 10),
}


def horseman(kit, x, y, z, bronze):
    """Timur on a walking horse, facing -X, right foreleg raised."""
    kit.cyl("horse_body", (x, y, z + 3.4), 1.05, 4.4, bronze, 10, rot=(0, math.pi / 2, 0))
    kit.ico("horse_chest", (x - 2.1, y, z + 3.5), 1.1, bronze, squash=1.0)
    kit.ico("horse_rump", (x + 2.1, y, z + 3.5), 1.1, bronze)
    kit.beam("horse_neck", (x - 2.3, y, z + 3.9), (x - 3.3, y, z + 5.6), 0.9, bronze)
    kit.beam("horse_head", (x - 3.3, y, z + 5.7), (x - 4.4, y, z + 4.9), 0.62, bronze)
    for lx, ly in ((-1.9, -0.5), (1.9, -0.5), (1.9, 0.5)):
        kit.beam("horse_leg", (x + lx, y + ly, z + 2.6), (x + lx, y + ly, z), 0.42, bronze)
    kit.beam("horse_leg_up", (x - 1.9, y + 0.5, z + 2.6), (x - 2.7, y + 0.5, z + 1.5), 0.42, bronze)
    kit.beam("horse_leg_low", (x - 2.7, y + 0.5, z + 1.5), (x - 2.5, y + 0.5, z + 0.6), 0.36, bronze)
    kit.beam("horse_tail", (x + 2.9, y, z + 3.8), (x + 3.5, y, z + 1.8), 0.35, bronze)
    # the rider, cloaked, right arm raised in greeting
    kit.cyl("rider_body", (x - 0.2, y, z + 5.3), 0.75, 2.2, bronze, 10, r2=0.5)
    kit.ico("rider_head", (x - 0.25, y, z + 6.85), 0.45, bronze)
    kit.cyl("rider_cap", (x - 0.25, y, z + 7.3), 0.42, 0.35, bronze, 10, r2=0.25)
    kit.beam("rider_arm", (x - 0.3, y - 0.6, z + 6.0), (x - 1.4, y - 1.0, z + 6.6), 0.26, bronze)
    kit.beam("rider_cloak", (x + 0.3, y, z + 6.0), (x + 1.2, y, z + 4.3), 0.9, bronze)


def build(kit):
    M, rnd = kit.M, kit.rnd
    bronze = kit.mat("timur_bronze", "#5B4632", 0.35)
    granite = kit.mat("timur_granite", "#5A4B48", 0.5)
    pale = kit.mat("chimes_pale", "#EFE9DD", 0.7)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.cyl("square_lawn", (0, 0, 0.05), 17.0, 0.1, M.grass, 48)
    kit.cyl("square_ring", (0, 0, 0.1), 7.5, 0.1, M.plaza, 40)
    for k in range(4):   # paths in from the four sides
        a = math.pi / 4 + k * math.pi / 2
        kit.beam("square_path", (7 * math.cos(a), 7 * math.sin(a), 0.12), (17 * math.cos(a), 17 * math.sin(a), 0.12),
                 2.0, M.plaza, d=0.06)

    # the pedestal and the horseman
    kit.box("pedestal_step", (0, 0, 0.15), (7.0, 4.6, 0.8), granite, base=True)
    kit.box("pedestal", (0, 0, 0.95), (5.6, 3.4, 4.6), granite, base=True)
    kit.box("pedestal_cap", (0, 0, 5.55), (6.2, 3.8, 0.5), granite, base=True)
    horseman(kit, 0.4, 0.0, 6.05, bronze)
    wash(kit, (0, 0, 0.2), 16.0, 8.0, energy=0.35)

    # the Tashkent Chimes, back left
    cx, cy = -13.0, 10.0
    for sx in (-1, 1):
        kit.box("chimes_wing", (cx + sx * 4.2, cy, 0), (5.0, 3.0, 4.0), pale, base=True)
        for k in range(3):
            kit.opening("chimes_arch", (cx + sx * (2.6 + k * 1.4), cy - 1.55, 0.3), 1.0, 2.8, 0.2, M.window_glow,
                        pointed=False)
    kit.box("chimes_tower", (cx, cy, 0), (3.4, 3.4, 13.0), pale, base=True)
    kit.cyl("chimes_clock", (cx, cy - 1.72, 10.6), 1.15, 0.12, kit.mat("clock_face", "#F7F3E8", 0.4), 20,
            rot=(math.pi / 2, 0, 0))
    kit.box("chimes_belfry", (cx, cy, 13.0), (2.6, 2.6, 2.4), pale, base=True)
    kit.cyl("chimes_spire", (cx, cy, 15.4 + 1.6), 1.4, 3.2, kit.mat("chimes_roof", "#4F8C7A", 0.5), 4, r2=0.0)
    kit.cyl("chimes_star", (cx, cy, 19.0), 0.1, 0.8, M.gold, 6)

    # the Hotel Uzbekistan, back right: a tall slab under a lattice
    hx, hy = 12.0, 13.0
    kit.box("hotel_slab", (hx, hy, 0), (18.0, 4.0, 22.0), kit.mat("hotel_wall", "#E7E1D4", 0.75), base=True)
    lattice = kit.mat("hotel_lattice", "#CFC6B2", 0.7)
    for k in range(9):
        kit.box("hotel_rib", (hx - 8.0 + k * 2.0, hy - 2.1, 2.0), (0.35, 0.3, 19.0), lattice, base=True)
    for r in range(9):
        kit.box("hotel_windows", (hx, hy - 2.05, 2.6 + r * 2.1), (17.0, 0.15, 0.8), M.window_glow, base=True)
    kit.box("hotel_crown", (hx, hy, 22.0), (18.6, 4.4, 0.8), lattice, base=True)

    for k in range(22):   # the plane trees ringing the park
        a = 2 * math.pi * k / 22
        x, y = 15.0 * math.cos(a), 15.0 * math.sin(a) * 0.95
        if y > 6 and abs(x) > 6:
            continue
        kit.tree(x, y, rnd.uniform(0.85, 1.05))
    lamps(kit, ((-8, -16.5), (8, -16.5), (-6, -6), (6, -6)))
    traffic(kit, [(-14, 0, "#F2F0EA"), (2, 1, "#2B2D33"), (15, 0, "#C9C2B0", "bus")])
