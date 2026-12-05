"""Pristina: the National Library of Kosovo.

Drawn from general knowledge of published photos, shapes and colours
only (Wikipedia's summary checked 6 Dec 2026): a low cluster of pale
concrete cubes whose roof carries ninety-nine white domes of different
sizes, the walls wrapped in a dark metal lattice like a net; set in the
university park with paths and trees. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "pristina",
    "national_of": "XK",
    "title": "National Library of Kosovo",
    "places": ["pristina-xk"],
    "lat": 42.6576, "lon": 21.1615, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 2, 7),
}


def lattice(kit, cx, cy, w, d, z0, h, mat):
    """The dark metal net over the walls: verticals and horizontals on the two camera sides."""
    n = int(w / 1.3)
    for k in range(n + 1):
        x = cx - w / 2 + k * w / n
        kit.box("net_v", (x, cy - d / 2 - 0.12, z0), (0.16, 0.16, h), mat, base=True)
    m = int(d / 1.3)
    for k in range(m + 1):
        y = cy - d / 2 + k * d / m
        kit.box("net_v", (cx + w / 2 + 0.12, y, z0), (0.16, 0.16, h), mat, base=True)
    for r in range(1, int(h / 1.4) + 1):
        z = z0 + r * h / (int(h / 1.4) + 1)
        kit.box("net_h", (cx, cy - d / 2 - 0.12, z), (w + 0.2, 0.14, 0.14), mat, base=True)
        kit.box("net_h", (cx + w / 2 + 0.12, cy, z), (0.14, d + 0.2, 0.14), mat, base=True)


def build(kit):
    M, rnd = kit.M, kit.rnd
    concrete = kit.mat("library_concrete", "#D9D6CF", 0.85)
    dome_white = kit.mat("library_dome", "#F4F3EF", 0.5)
    net = kit.mat("library_net", "#3A3D42", 0.5)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)

    # the cubes: a big central block with four smaller corner cubes
    blocks = [(0.0, 4.0, 16.0, 16.0, 7.0), (-9.5, -4.0, 6.0, 6.0, 5.5), (9.5, -4.0, 6.0, 6.0, 5.5),
              (-9.5, 12.0, 6.0, 6.0, 5.5), (9.5, 12.0, 6.0, 6.0, 5.5)]
    for (x, y, w, d, h) in blocks:
        kit.box("library_cube", (x, y, 0), (w, d, h), concrete, base=True)
        lattice(kit, x, y, w, d, 0.4, h - 0.8, net)
    kit.box("library_glass", (0, -4.08, 0), (6.0, 0.2, 3.2), M.window_glow, base=True)

    # the domes: one big one per cube, small ones scattered between
    for (x, y, w, d, h) in blocks:
        big = w * 0.3
        kit.dome("library_dome", (x, y, h), big, dome_white, segs=16)
        kit.cyl("dome_lantern", (x, y, h + big + 0.25), 0.5, 0.5, dome_white, 8)
    smalls = [(-4.5, -1.0), (4.5, -1.0), (-4.5, 9.0), (4.5, 9.0), (0, -1.5), (0, 9.5), (-5.5, 4.0),
              (5.5, 4.0), (-6.0, 10.5), (6.0, -2.5)]
    for k, (x, y) in enumerate(smalls):
        kit.dome("library_dome_small", (x, y, 7.0), 0.9 + (k % 3) * 0.35, dome_white, segs=12)
    for (bx, by) in ((-9.5, -4.0), (9.5, -4.0), (-9.5, 12.0), (9.5, 12.0)):
        sx = 1 if bx > 0 else -1
        for oy in (-1.9, 1.9):   # on the outer half, clear of the central block
            kit.dome("library_dome_small", (bx + sx * 1.9, by + oy, 5.5), 0.7, dome_white, segs=10)

    # the university park
    kit.box("library_forecourt", (0, -10.0, 0), (26.0, 8.0, 0.06), M.plaza, base=True)
    kit.box("park_path", (0, -14.5, 0), (3.0, 5.0, 0.06), M.plaza, base=True)
    for (x, y) in ((-20, -12), (-15, -14), (15, -14), (20, -12), (-21, 3), (21, 3), (-20, 19),
                   (-3, 21), (5, 21), (20, 20), (-15, 6), (15, 6)):
        kit.tree(x, y, rnd.uniform(0.8, 1.0))
    wash(kit, (0, 4.0, 0), 9.0, 12.0, energy=0.35)
    lamps(kit, ((-10, -16.5), (10, -16.5), (-14, -6.5), (14, -6.5)))
    traffic(kit, [(-14, 0, "#E7E2D6"), (3, 1, "#C9302C", "bus"), (17, 0, "#2B2D33")])
