"""Ulaanbaatar: the Government Palace on Sukhbaatar Square.

Drawn from general knowledge of published photos, shapes and colours
only: the long pale stone front of the Government Palace, its central
block of glass and stone, and in front of it the white colonnade of the
Chinggis Khan monument with the great seated bronze figure in the
middle and smaller seated figures to either side; the broad paved
square with the equestrian statue of Sukhbaatar. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "ulaanbaatar",
    "national_of": "MN",
    "title": "Government Palace",
    "places": ["ulan-bator-mn"],
    "lat": 47.9210, "lon": 106.9177, "tz_hours": 8,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (1.0, 0, 9),
}


def seated(kit, x, y, z, s, bronze):
    """A seated figure facing -Y: throne block, robe, head, hat."""
    kit.box("throne", (x, y + 0.6 * s, z), (2.4 * s, 1.8 * s, 2.6 * s), bronze, base=True)
    kit.box("robe_lap", (x, y - 0.4 * s, z), (2.2 * s, 1.6 * s, 1.5 * s), bronze, base=True)
    kit.cyl("robe_body", (x, y + 0.3 * s, z + 1.5 * s + 1.1 * s), 0.95 * s, 2.2 * s, bronze, 10, r2=0.65 * s)
    kit.ico("head", (x, y + 0.2 * s, z + 4.25 * s), 0.55 * s, bronze)
    kit.cyl("hat", (x, y + 0.2 * s, z + 4.85 * s), 0.6 * s, 0.5 * s, bronze, 10, r2=0.3 * s)


def build(kit):
    M = kit.M
    stone = kit.mat("palace_stone", "#D9D3C6", 0.8)
    white = kit.mat("colonnade_white", "#F2F0EA", 0.6)
    bronze = kit.mat("chinggis_bronze", "#5A4834", 0.4)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("square", (0, -3, 0), (52, 30, 0.06), kit.mat("square_paving", "#BDB6AA", 0.9), base=True)

    # the palace
    kit.box("palace", (0, 16.0, 0.06), (50, 10, 12.0), stone, base=True)
    for r in range(3):
        kit.box("palace_windows", (0, 10.96, 2.5 + r * 3.4), (48, 0.12, 1.6), M.window_glow, base=True)
    kit.box("palace_centre", (0, 13.0, 0.06), (16, 8, 16.0), kit.mat("palace_glass", "#6F8FA8", 0.25), base=True)
    kit.box("palace_centre_cap", (0, 13.0, 16.0), (16.6, 8.6, 0.8), stone, base=True)
    # the colonnade with the seated figures
    cy = 4.5
    kit.box("colonnade_steps", (0, cy, 0.06), (34, 9, 1.4), white, base=True)
    kit.box("colonnade_roof", (0, cy, 9.4), (34, 8.4, 1.4), white, base=True)
    for i in range(12):
        x = -15.6 + i * (31.2 / 11)
        if abs(x) < 3.0:
            continue
        kit.cyl("colonnade_column", (x, cy - 3.2, 1.46 + 3.97), 0.55, 7.94, white, 14)
    kit.box("colonnade_back", (0, cy + 3.8, 1.46), (33.6, 0.8, 7.94), white, base=True)
    seated(kit, 0, cy - 0.4, 1.46, 1.5, bronze)
    for sx in (-1, 1):
        seated(kit, sx * 10.0, cy - 0.4, 1.46, 0.8, bronze)
    wash(kit, (0, cy, 0), 11.0, 16.0, energy=0.9)
    # Sukhbaatar on horseback in the middle of the square
    kit.box("statue_plinth", (0, -9.5, 0.06), (3.0, 4.2, 3.0), kit.mat("plinth_granite", "#6A5F5A", 0.6), base=True)
    kit.cyl("horse_body", (0, -9.5, 4.6), 0.75, 3.2, bronze, 8, rot=(math.pi / 2, 0, 0))
    kit.beam("horse_neck", (0, -11.0, 4.9), (0, -11.8, 6.2), 0.6, bronze)
    for ly in (-10.6, -8.4):
        for lx in (-0.4, 0.4):
            kit.beam("horse_leg", (lx, ly, 4.4), (lx, ly, 3.0), 0.3, bronze)
    kit.cyl("rider", (0, -9.6, 6.0), 0.45, 1.8, bronze, 8, r2=0.3)
    kit.beam("rider_arm", (0.3, -9.8, 6.4), (0.6, -10.8, 7.4), 0.2, bronze)
    lamps(kit, ((-14, -16.5), (14, -16.5), (-14, -4), (14, -4)))
    traffic(kit, [(-15, 0, "#E7E2D6"), (2, 1, "#2B2D33"), (17, 0, "#C23A2E", "bus")])
