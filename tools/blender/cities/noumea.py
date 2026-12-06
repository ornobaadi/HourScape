"""Noumea: the Tjibaou Cultural Centre.

Drawn from general knowledge of published photos, shapes and colours
only: Renzo Piano's centre (1998) on the Tinu peninsula, its "cases",
tall curved shells of weathered iroko ribs and slats inspired by the
Kanak great house, open on their lee side and curling inward at the
top, in a row of different heights; a low glazed walkway behind them;
Cook pines and the lagoon around. Three of the ten cases shown.
1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "noumea",
    "national_of": "NC",
    "title": "Tjibaou Cultural Centre",
    "places": ["noumea-nc"],
    "lat": -22.2557, "lon": 166.4786, "tz_hours": 11,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 3, 10),
}


def case(kit, cx, cy, s, wood, slat):
    """A curved shell of ribs over an arc, its back to the camera side."""
    prof = [(3.0, 0.0), (3.3, 4.0), (3.25, 8.0), (2.8, 11.5), (2.0, 14.0), (1.1, 15.6)]
    n = 9
    pts_by_rib = []
    for k in range(n):
        off = -110 + k * 220 / (n - 1)
        a = math.radians(-90 + off)
        hscale = 0.62 + 0.38 * math.cos(math.radians(off) * 0.8)
        pts = [(cx + r * s * math.cos(a), cy + r * s * math.sin(a), z * s * hscale) for r, z in prof]
        pts_by_rib.append(pts)
        for p0, p1 in zip(pts, pts[1:]):
            kit.beam("case_rib", p0, p1, 0.5 * s, wood)
    for lvl in (1, 2, 3, 4):   # horizontal slats between neighbouring ribs
        for a, b in zip(pts_by_rib, pts_by_rib[1:]):
            kit.beam("case_slat", a[lvl], b[lvl], 0.25 * s, slat)
    kit.cyl("case_floor", (cx, cy, 0.3), 3.4 * s, 0.6, kit.M.stone, 16)


def build(kit):
    M, rnd = kit.M, kit.rnd
    wood = kit.mat("iroko_weathered", "#8E7B66", 0.85)
    slat = kit.mat("iroko_slat", "#A8957C", 0.85)
    lagoon = kit.mat("noumea_lagoon", "#3BAFB5", 0.12)
    kit.diorama(52)
    kit.box("lagoon", (0, 20.0, 0), (52, 12.0, 0.07), lagoon, base=True)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("forecourt", (0, -9.0, 0), (36.0, 14.0, 0.06), kit.mat("forecourt", "#CFC6B4", 0.9), base=True)

    # the walkway behind, and three cases of different heights
    kit.box("walkway", (0, 9.0, 0.0), (40.0, 6.0, 3.2), kit.mat("walkway", "#C9C2B6", 0.8), base=True)
    kit.box("walkway_glass", (0, 5.95, 0.4), (38.0, 0.1, 2.4), M.window_glow, base=True)
    kit.box("walkway_roof", (0, 9.0, 3.2), (41.0, 7.0, 0.3), kit.mat("walkway_roof", "#9EA3A8", 0.6), base=True)
    for (x, s) in ((-11.0, 1.25), (1.0, 1.55), (13.0, 1.05)):
        case(kit, x, 2.0, s, wood, slat)

    # Cook pines, the bush, the lagoon
    for (x, y, s) in ((-21, -4, 1.8), (21, -2, 1.7), (-23, 3, 1.6), (23, 14, 1.9), (-4, 13, 1.5), (8, 13, 1.6)):
        kit.cyl("cook_pine_trunk", (x, y, 6.0 * s / 2), 0.25 * s, 6.0 * s, M.trunk, 6)
        for k in range(5):
            z = 2.0 * s + k * 1.0 * s
            kit.cyl("cook_pine_tier", (x, y, z), (1.3 - k * 0.2) * s, 0.5 * s, M.leaves[2], 8)
    for (x, y) in ((-16, -12), (-6, -14), (6, -14), (16, -12)):
        kit.tree(x, y, rnd.uniform(0.8, 0.95))
    lamps(kit, ((-10, -16.5), (10, -16.5), (-5, -5), (7, -5)))
    for (x, s) in ((-11.0, 1.25), (1.0, 1.55), (13.0, 1.05)):
        kit.floodlight((x, -6.0, 0.5), (x, 2.0, 9.0 * s), energy=1500, cone_deg=40)
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#2B2D33"), (10, 0, "#3E78B8"), (21, 1, "#E8C547", "van")])
