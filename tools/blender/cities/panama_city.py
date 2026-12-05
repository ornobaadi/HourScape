"""Panama City: the Biomuseo on the Amador Causeway.

Drawn from general knowledge of published photos, shapes and colours
only: Frank Gehry's museum, a jumble of tilted, folded metal roof
canopies in bright red, yellow, orange, green and blue over pale
concrete and glass galleries; palms along the causeway, the bay behind
and a row of the city's glass towers across it. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "panama_city",
    "national_of": "PA",
    "title": "Biomuseo",
    "places": ["panama-city-pa"],
    "lat": 8.9324, "lon": -79.5455, "tz_hours": -5,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 3, 8),
}

CANOPIES = [   # (x, y, z, w, d, tilt_x, tilt_y, yaw, colour)
    (-7.0, 2.0, 9.0, 9.0, 7.0, 0.30, -0.10, 0.20, "#D6332B"),
    (2.0, 0.0, 10.5, 10.0, 7.0, -0.25, 0.15, -0.15, "#F2C232"),
    (9.0, 5.0, 8.5, 7.0, 8.0, 0.20, 0.25, 0.40, "#2E7FC1"),
    (-1.0, 8.0, 11.5, 8.0, 6.5, 0.15, -0.30, -0.35, "#E5772E"),
    (-10.0, 9.0, 7.5, 7.0, 6.0, -0.30, 0.10, 0.10, "#3E9E5B"),
    (6.0, -4.0, 7.0, 6.0, 5.0, 0.35, 0.05, 0.60, "#9C3D8E"),
    (-4.0, -4.5, 6.5, 6.0, 4.5, -0.20, -0.20, -0.50, "#F2C232"),
]


def build(kit):
    M, rnd = kit.M, kit.rnd
    concrete = kit.mat("bio_concrete", "#E2DED6", 0.8)
    kit.diorama(52)
    kit.water(0, 18.5, 52, 7.0)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)

    # the museum, built at 1 : 1 and scaled up a quarter to hold its own on the tile
    e = kit.empty("biomuseo", (0, -1.5, 0), scale=1.25)
    for (x, y, w, d, h) in ((-6.0, 3.0, 12.0, 10.0, 6.0), (5.0, 2.0, 10.0, 12.0, 7.0), (-1.0, 9.0, 14.0, 6.0, 8.0),
                            (5.0, -4.0, 6.0, 5.0, 4.5)):
        kit.box("gallery", (x, y, 0), (w, d, h), concrete, e, base=True)
    kit.box("gallery_glass", (-6.0, -2.05, 0.4), (10.0, 0.2, 4.0), M.window_glow, e, base=True)
    kit.box("gallery_glass", (10.05, 2.0, 0.4), (0.2, 9.0, 4.6), M.window_glow, e, base=True)
    for (x, y, z, *_r) in CANOPIES:   # columns holding up the canopies
        kit.cyl("canopy_post", (x, y, z / 2), 0.25, z, concrete, 8, e)
    for (x, y, z, w, d, tx, ty, yaw, col) in CANOPIES:   # the folded canopies
        kit.box("canopy", (x, y, z), (w, d, 0.35), kit.mat(f"canopy_{col}", col, 0.4), e, rot=(tx, ty, yaw))

    # the causeway palms and the skyline across the bay
    for x in (-22, -17, -12, 13, 18, 23):
        kit.palm(x, -13.5, rnd.uniform(0.85, 1.0))
    for x in (-21, 20):
        kit.palm(x, 5.0, 0.95)
    sky = [kit.mat(f"tower_glass{i}", c, 0.2) for i, c in enumerate(("#6E8EA8", "#8AA6BA", "#5B7790"))]
    for k, x in enumerate(range(-23, 25, 5)):
        h = 6.0 + (k * 5) % 9
        kit.box("skyline", (x, 24.2, 0), (3.4, 3.0, h), sky[k % 3], base=True)
    wash(kit, (0, 3.0, 0), 12.0, 12.0, energy=0.35)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-18, -6.5), (18, -6.5)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#E8C547"), (11, 0, "#C9302C", "bus"), (21, 1, "#2B2D33")])
