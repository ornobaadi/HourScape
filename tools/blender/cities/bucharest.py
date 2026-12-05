"""Bucharest: the Palace of the Parliament (1984–1997).

Checked against Wikipedia (Palace of the Parliament; 5 Dec 2026), shapes
and colours only: one of the largest buildings in the world, white
marble and stone, a long stepped mass of storeys set back in tiers, rows
of tall windows behind colonnades, a deep central portico and a tower
block rising from the middle; a huge semicircular forecourt and the
broad Union Boulevard of fountains leading to it. 1 unit = 6 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "bucharest",
    "national_of": "RO",
    "title": "Palace of the Parliament",
    "places": ["bucharest-ro"],
    "lat": 44.4275, "lon": 26.0875, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 10),
}


def build(kit):
    M = kit.M
    white = kit.mat("parliament_white", "#ECE7DD", 0.75)
    trim = kit.mat("parliament_trim", "#D6CFC1", 0.8)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("forecourt", (0, -9.0, 0), (34, 14, 0.08), M.plaza, base=True)
    kit.cyl("forecourt_lawn", (0, -9.0, 0.1), 8.0, 0.08, M.grass, 32)
    y = 6.0
    z = 0.0
    # the tiers, each a little narrower and set back
    for w, d, h in ((44, 18, 4.5), (38, 15, 3.5), (30, 12, 3.0), (20, 9, 3.0)):
        kit.box("parliament_tier", (0, y, z), (w, d, h), white, base=True)
        kit.box("tier_cornice", (0, y, z + h), (w + 0.4, d + 0.4, 0.4), trim, base=True)
        x = -w / 2 + 1.2
        while x < w / 2 - 1.0:   # the colonnaded window rows
            kit.box("tier_column", (x, y - d / 2 - 0.15, z), (0.4, 0.4, h), trim, base=True)
            kit.box("tier_window", (x + 0.6, y - d / 2 - 0.05, z + 0.6), (0.6, 0.12, h - 1.2), M.window_glow,
                    base=True)
            x += 1.4
        z += h + 0.4
        y += 0.8
    # the central portico and the tower block
    kit.box("portico", (0, 6.0 - 10.4, 0), (10, 3.0, 9.0), white, base=True)
    for x in range(-4, 5, 2):
        kit.cyl("portico_column", (x, 6.0 - 12.1, 4.0), 0.4, 8.0, trim, 10)
    kit.box("portico_pediment", (0, 6.0 - 10.9, 9.0), (10.6, 4.4, 0.8), trim, base=True)
    kit.box("tower_block", (0, y, z), (10, 7, 4.5), white, base=True)
    kit.box("tower_cornice", (0, y, z + 4.5), (10.6, 7.6, 0.6), trim, base=True)
    kit.box("tower_crown", (0, y, z + 5.1), (6, 4, 1.6), white, base=True)
    kit.cyl("flagpole", (0, y, z + 6.7 + 2.0), 0.08, 4.0, M.pole, 6)
    for i, col in enumerate(["#002B7F", "#FCD116", "#CE1126"]):
        kit.box("ro_flag", (0.35 + i * 0.5, y, z + 9.6), (0.5, 0.05, 1.1), kit.mat(f"ro_flag{i}", col), base=True)
    wash(kit, (0, 6.0, 0), 46.0, 22.0, energy=0.35)
    for x in (-22, -18, 18, 22):
        for yy in (-14, -8):
            kit.tree(x, yy, 0.85)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-14, -4), (14, -4)))
    traffic(kit, [(-14, 0, "#E5B53A", "taxi", {"roof": "#E5B53A"}), (2, 1, "#F2F0EA"), (15, 0, "#C8302B", "bus")])
