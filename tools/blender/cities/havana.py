"""Havana: El Morro castle and its lighthouse at the harbour mouth.

Checked against Wikipedia (Morro Castle, Havana; 5 Dec 2026), shapes
and colours only: a 16th-century Spanish fortress of pale golden stone on
a rocky point, low sloping bastion walls and gun ramparts stepping down
to the sea; at its tip the Morro lighthouse (1845), a slim round stone
tower with a gallery and lantern; the blue Gulf behind; the Malecón sea
wall and classic American cars along the front. 1 unit = 2 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "havana",
    "national_of": "CU",
    "title": "El Morro",
    "places": ["havana-cu"],
    "lat": 23.1500, "lon": -82.3567, "tz_hours": -5,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.0, 0, 10),
}


def build(kit):
    M = kit.M
    stone = kit.mat("morro_stone", "#D9BE8C", 0.85)
    shade = kit.mat("morro_shade", "#C7A874", 0.85)
    rock = kit.mat("morro_rock", "#8F8273", 0.95)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("malecon", (0, -18.8, 0), (52, 1.4, 0.9), M.stone, base=True)
    kit.box("bay", (0, 4.0, 0.05), (52, 44, 0.06), kit.mat("gulf", "#2F86B5", 0.12), base=True)
    # the rocky point
    kit.prism("point_rock", [(-24, -16), (14, -16), (20, -6), (14, 10), (2, 16), (-12, 14), (-24, 6)], 1.6, rock)
    # the fortress: stepped bastion walls
    kit.prism("fort_low", [(-20, -13), (10, -13), (15, -5), (10, 6), (-2, 11), (-20, 9)], 3.0, stone, z=1.6,
              top_scale=0.96)
    kit.prism("fort_high", [(-16, -9), (6, -9), (10, -3), (6, 4), (-4, 8), (-16, 6)], 2.6, shade, z=4.6,
              top_scale=0.95)
    kit.box("keep", (-8, 0, 7.2), (8, 8, 2.4), stone, base=True)
    for x, y in [(-18, -12), (8, -12), (13, -5), (8, 5)]:   # sentry boxes on the corners
        kit.cyl("garita", (x, y, 5.4), 0.8, 1.6, stone, 8)
        kit.dome("garita_cap", (x, y, 6.2), 0.8, stone, h=0.8)
    for x in range(-14, 6, 3):   # gun ports
        kit.box("gun_port", (x, -13.05, 3.4), (0.9, 0.2, 0.7), M.dark, base=True)
    # the lighthouse at the tip
    lx, ly = 9.0, 7.0
    kit.cyl("lighthouse_base", (lx, ly, 3.0), 2.6, 3.0, stone, 16)
    kit.cyl("lighthouse", (lx, ly, 4.5 + 8.5), 1.6, 17.0, stone, 16, r2=1.25)
    kit.cyl("lighthouse_gallery", (lx, ly, 21.8), 2.0, 0.4, shade, 16)
    kit.cyl("lantern", (lx, ly, 23.0), 1.0, 2.0, M.landmark_glow, 12)
    kit.dome("lantern_cap", (lx, ly, 24.0), 1.1, kit.mat("lantern_roof", "#4A4F55", 0.5), h=1.0)
    wash(kit, (-4, 0, 1.6), 30.0, 18.0, energy=0.35)
    lamps(kit, ((-12, -17.6), (0, -17.6), (12, -17.6)))
    traffic(kit, [(-14, 0, "#E55A8A"), (2, 1, "#3FB6C8"), (15, 0, "#E5B53A"), (-4, 1, "#C8302B")])
