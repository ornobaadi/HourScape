"""Gaborone: the Three Dikgosi Monument.

Checked against Wikipedia (Three Dikgosi Monument; 6 Dec 2026) and its
photo, shapes and colours only: three bronze statues of the chiefs Khama
III, Sebele I and Bathoen I, standing in a row in long coats on a broad
pale granite plinth with their names cut in its face, one leaning on a
cane; a paved plaza with low granite blocks in front and the glass and
stone office blocks of the Central Business District behind. Statues
enlarged for the tile. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "gaborone",
    "national_of": "BW",
    "title": "Three Dikgosi Monument",
    "places": ["gaborone-bw"],
    "lat": -24.6541, "lon": 25.9087, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 90,
    "target": (0.0, 2, 7),
}


def chief(kit, x, y, z, s, bronze, cane=False, arm_out=False):
    """A standing man in a long coat, about 8 units tall at s = 1."""
    for sx in (-1, 1):
        kit.beam("leg", (x + sx * 0.35 * s, y, z), (x + sx * 0.32 * s, y, z + 3.0 * s), 0.55 * s, bronze)
    kit.cyl("coat", (x, y, z + 2.4 * s + 1.7 * s), 0.95 * s, 3.4 * s, bronze, 10, r2=0.75 * s)
    kit.cyl("coat_skirt", (x, y, z + 2.0 * s + 0.6 * s), 1.0 * s, 1.2 * s, bronze, 10, r2=0.95 * s)
    kit.cyl("neck", (x, y, z + 5.9 * s), 0.3 * s, 0.4 * s, bronze, 8)
    kit.ico("head", (x, y, z + 6.55 * s), 0.55 * s, bronze)
    for sx in (-1, 1):
        if arm_out and sx > 0:
            kit.beam("arm", (x + 0.9 * s, y, z + 5.3 * s), (x + 1.5 * s, y - 0.8 * s, z + 4.0 * s), 0.38 * s, bronze)
        else:
            kit.beam("arm", (x + sx * 0.95 * s, y, z + 5.3 * s), (x + sx * 1.1 * s, y, z + 3.2 * s), 0.38 * s, bronze)
    if cane:
        kit.beam("cane", (x + 1.15 * s, y - 0.2 * s, z + 3.2 * s), (x + 1.4 * s, y - 0.5 * s, z), 0.12 * s, bronze)


def build(kit):
    M, rnd = kit.M, kit.rnd
    bronze = kit.mat("dikgosi_bronze", "#6A4E36", 0.35)
    granite = kit.mat("dikgosi_granite", "#C9C2B8", 0.6)
    granite_dk = kit.mat("dikgosi_granite_dk", "#8F8880", 0.6)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plaza", (0, -3.0, 0), (40.0, 28.0, 0.06), kit.mat("plaza_paving", "#D9D1C4", 0.9), base=True)

    # the plinth and the three chiefs
    py = 2.0
    kit.box("plinth_step", (0, py, 0.06), (20.0, 7.0, 0.6), granite_dk, base=True)
    kit.box("plinth", (0, py, 0.66), (17.0, 4.6, 2.2), granite, base=True)
    for k in range(3):   # the name panels
        kit.box("name_panel", (-5.5 + k * 5.5, py - 2.33, 1.3), (3.6, 0.1, 0.9), granite_dk, base=True)
    z = 2.86
    chief(kit, -5.5, py, z, 1.0, bronze, arm_out=True)
    chief(kit, 0.0, py, z, 1.05, bronze)
    chief(kit, 5.5, py, z, 1.08, bronze, cane=True)
    # the low granite blocks across the plaza
    for x in (-14.0, -9.0, 9.0, 14.0):
        kit.box("plaza_block", (x, -8.0, 0.06), (3.0, 1.2, 0.8), granite, base=True)
    kit.box("plaza_map", (0, -6.0, 0.06), (10.0, 4.0, 0.12), granite_dk, base=True)

    # the CBD behind
    glass = [kit.mat(f"cbd_glass{i}", c, 0.2) for i, c in enumerate(("#6F8EA6", "#8CA5B5", "#5D7A8F"))]
    for k, (x, w, h) in enumerate(((-20.0, 8.0, 16.0), (-10.0, 9.0, 11.0), (1.0, 10.0, 20.0), (12.0, 8.0, 13.0),
                                   (21.0, 7.0, 17.0))):
        kit.box("cbd_block", (x, 18.5, 0), (w, 9.0, h), kit.mat("cbd_stone", "#E2DCCF", 0.8), base=True)
        kit.box("cbd_glass", (x, 13.95, 1.2), (w - 1.2, 0.2, h - 2.0), glass[k % 3], base=True)
    for (x, y) in ((-21, -11), (-17, 6), (17, 6), (21, -11)):
        kit.tree(x, y, rnd.uniform(0.85, 1.0))
    wash(kit, (0, py, 0.66), 9.0, 9.0, energy=0.4)
    lamps(kit, ((-10, -16.5), (10, -16.5), (-12, 0), (12, 0)))
    traffic(kit, [(-15, 0, "#F2F0EA"), (-2, 1, "#2E5E9E"), (10, 0, "#C9C2B0", "bus"), (21, 1, "#2B2D33")])
