"""Cumilla (Comilla): Shalban Vihara, 7th-8th century Buddhist monastery at
Mainamati.

Checked against a Wikipedia photo (4 Dec 2026): low red-brick ruins with
grass on top, rows of square monks' cells, steps rising to a terrace.
From published plans: a square monastery (~168 m a side) of cells around a
big courtyard, a single gate on the north, and a cruciform central shrine
on stepped terraces. Heavily scaled down to fit one tile; the ruin is shown
from a corner. 1 unit = 1.2 m."""
import math

from cities._common import lamps, wash

CITY = {
    "id": "cumilla",
    "title": "Shalban Vihara",
    "places": ["comilla-bd"],
    "lat": 23.4285, "lon": 91.1366, "tz_hours": 6,
    "north_deg": 0.0,
    "ortho_scale": 86,
    "target": (2.5, 0, 7),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    brick = kit.mat("mainamati_brick", "#A9533A", 0.95)
    brick2 = kit.mat("mainamati_brick2", "#93462F", 0.95)
    turf = kit.mat("ruin_turf", "#6FA857", 0.9)
    kit.diorama(52)
    kit.box("courtyard", (0, 0, 0), (34, 34, 0.07), kit.mat("courtyard", "#C9B48E", 0.95), base=True)
    # the ring of monks' cells: outer wall, cell partitions, inner veranda wall
    side, depth = 36.0, 4.0
    for k in range(4):
        rot = k * math.pi / 2
        e = kit.empty("wing", (0, 0, 0), (0, 0, rot))
        y = -side / 2 + depth / 2
        gap = k == 2  # the gate faces north (back)
        kit.box("outer_wall", (0, y - depth / 2 + 0.6, 0), (side - 0.4, 1.2, 2.6), brick, e, base=True)
        kit.box("inner_wall", (-side / 4 - 2 if gap else 0, y + depth / 2 - 0.5, 0),
                (side / 2 - 4 if gap else side - 2 * depth, 1.0, 1.6), brick2, e, base=True)
        if gap:
            kit.box("inner_wall_r", (side / 4 + 2, y + depth / 2 - 0.5, 0), (side / 2 - 4, 1.0, 1.6), brick2, e,
                    base=True)
        n = 13
        for c in range(n + 1):
            x = -side / 2 + depth + c * (side - 2 * depth) / n
            kit.box("cell_wall", (x, y, 0), (0.7, depth - 0.6, 2.0 + rnd.uniform(-0.4, 0.3)), brick, e, base=True)
        kit.box("turf_top", (0, y - depth / 2 + 0.6, 2.6), (side - 0.6, 1.3, 0.12), turf, e, base=True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            # a touch larger than the walls: coplanar faces render black
            kit.box("corner", (sx * (side / 2 - depth / 2), sy * (side / 2 - depth / 2), 0),
                    (depth + 0.3, depth + 0.3, 2.8), brick, base=True)
    # cruciform central shrine on stepped terraces
    t = kit.empty("Shrine", (0, 0, 0))
    for k, (w, h) in enumerate([(14, 1.2), (11, 1.2), (8, 1.4)]):
        z = sum(hh for _, hh in [(14, 1.2), (11, 1.2), (8, 1.4)][:k])
        kit.box("terrace_x", (0, 0, z), (w, w * 0.55, h), brick, t, base=True)
        kit.box("terrace_y", (0, 0, z), (w * 0.55, w, h), brick, t, base=True)
        kit.box("terrace_turf", (0, 0, z + h), (w * 0.55 - 0.4, w * 0.55 - 0.4, 0.1), turf, t, base=True)
    kit.box("sanctum", (0, 0, 3.8), (3.6, 3.6, 2.2), brick2, t, base=True)
    for k in range(6):  # front stair up the terraces
        kit.box("stair", (0, -7.7 + k * 0.6, 0), (2.4, 0.6, 0.6 + k * 0.6), brick2, t, base=True)
    # visitors, trees around the ruin
    for k, (x, y, c) in enumerate([(-4, -12, "#D8343A"), (5, -11, "#2E62B5"), (-9, -3, "#E7A321")]):
        kit.cyl("visitor", (x, y, 0.8), 0.3, 1.6, kit.mat(f"cloth_{c}", c, 0.7), 8, r2=0.22)
        kit.ico("visitor_head", (x, y, 1.8), 0.22, kit.mat("skin", "#7A5238", 0.8))
    for x, y in [(-23, -23), (23, -22), (-23, 22), (23, 23), (0, 24), (-24, 0), (24, 2)]:
        kit.tree(x, y, rnd.uniform(1.0, 1.3))
    lamps(kit, ((-6, -20), (6, -20)), height=3.5)
    wash(kit, (0, 0, 0), 6, 4, energy=0.5)   # floods inside the cells ring, not grazing the outer wall
