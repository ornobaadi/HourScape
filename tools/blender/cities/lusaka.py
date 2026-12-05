"""Lusaka: the National Assembly of Zambia (1967).

Checked against Wikipedia (National Assembly of Zambia; 5 Dec 2026),
shapes and colours only: a white modernist parliament on a hill, its
chamber under a tall square roof clad in copper (now a deep copper-brown
with green weathering), a broad low white block round it lifted on slim
columns; long terraces and lawns down the slope, the Zambian flag.
1 unit = 2 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "lusaka",
    "national_of": "ZM",
    "title": "National Assembly",
    "places": ["lusaka-zm"],
    "lat": -15.4256, "lon": 28.3047, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.0, 0, 9),
}


def build(kit):
    M = kit.M
    white = kit.mat("assembly_white", "#F1EFEA", 0.65)
    copper = kit.mat("assembly_copper", "#A3633A", 0.35)
    patina = kit.mat("assembly_patina", "#5E9C82", 0.5)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("hill_low", (0, 3.0, 0), (46, 28, 1.0), kit.mat("hill_lawn", "#6E9F4E"), base=True)
    kit.box("hill_high", (0, 5.0, 1.0), (36, 20, 1.0), kit.mat("hill_lawn2", "#7BAA58"), base=True)
    for i in range(4):
        kit.box("terrace_steps", (0, -11.4 + i * 0.6, i * 0.5), (12, 0.65, 0.5), M.stone, base=True)
    z = 2.0
    # the low block on columns
    kit.box("assembly_base", (0, 5.0, z), (28, 16, 0.6), white, base=True)
    kit.box("assembly_block", (0, 5.0, z + 0.6), (24, 13, 4.4), kit.mat("assembly_glass", "#7E9AA8", 0.3),
            base=True)
    kit.box("assembly_roof", (0, 5.0, z + 5.0), (28, 16, 1.0), white, base=True)
    for x in range(-13, 14, 2):
        kit.box("assembly_column", (x, -2.6, z + 0.6), (0.35, 0.35, 4.4), white, base=True)
    # the chamber's copper roof: a tall square pyramid, and its lantern
    kit.box("chamber", (0, 6.0, z + 6.0), (11, 11, 2.0), white, base=True)
    kit.prism("copper_roof", [(-6.2, -6.2), (6.2, -6.2), (6.2, 6.2), (-6.2, 6.2)], 9.0, copper,
              loc=(0, 6.0, z + 8.0), top_scale=0.12)
    for k in range(-2, 3):   # weathered seams down the copper
        kit.beam("copper_seam", (k * 2.4, -0.25, z + 8.05), (k * 0.3, 5.3, z + 16.9), 0.18, patina)
    kit.cyl("flagpole", (11.0, -3.0, z + 4.0), 0.08, 8.0, M.pole, 6)
    for i, col in enumerate(["#198A00", "#DE2010", "#000000", "#EF7D00"]):
        x = 11.5 + (0 if i == 0 else 0.9 + (i - 1) * 0.3)
        w = 0.9 if i == 0 else 0.3
        kit.box("zm_flag", (x, -3.0, z + 6.8), (w, 0.05, 1.2), kit.mat(f"zm_flag{i}", col), base=True)
    wash(kit, (0, 5.0, z), 30.0, 18.0, energy=0.35)
    for x, y in [(-20, -12), (-15, -14), (15, -14), (20, -12), (-21, 10), (21, 10), (-19, 0), (19, 0)]:
        kit.tree(x, y, 0.95)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-7, -7), (7, -7)))
    traffic(kit, [(-14, 0, "#F2F0EA"), (2, 1, "#2E5E9E", "van"), (15, 0, "#E5B53A", "taxi", {"roof": "#E5B53A"})])
