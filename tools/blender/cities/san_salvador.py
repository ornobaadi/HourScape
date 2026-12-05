"""San Salvador: the Monument to the Divine Saviour of the World.

Checked against Wikipedia (Monumento al Divino Salvador del Mundo;
6 Dec 2026) and its photo, shapes and colours only: a tall white
four-sided pedestal tapering upward, a globe of the Earth on its top and
a white statue of Christ standing on the globe; it rises from stepped
terraces in the middle of Plaza El Salvador del Mundo, a round island
in the traffic, with trees and low blocks around. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "san_salvador",
    "national_of": "SV",
    "title": "Divine Saviour of the World",
    "places": ["san-salvador-sv"],
    "lat": 13.7012, "lon": -89.2244, "tz_hours": -6,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (0.0, 1, 13),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("monument_white", "#F1EFEA", 0.6)
    step = kit.mat("monument_step", "#D9D4CA", 0.85)
    globe = kit.mat("monument_globe", "#7C9DB3", 0.4)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # the roundabout: a ring road round the island
    cx, cy = 0.0, 1.0
    kit.cyl("ring_road", (cx, cy, 0.03), 15.0, 0.06, M.road, 40)
    kit.cyl("island_lawn", (cx, cy, 0.08), 11.0, 0.1, M.grass, 40)
    kit.cyl("island_kerb", (cx, cy, 0.06), 11.4, 0.08, M.stone, 40)
    for a in (-90, 90):   # spur roads in from the front street and out the back
        r = math.radians(a)
        kit.box("spur", (cx, cy + 20.0 * math.sin(r), 0), (6.0, 10.0, 0.06), M.road, base=True)

    # stepped terraces and the tapering pedestal
    for k, (r, h) in enumerate(((8.0, 0.6), (6.4, 0.6), (5.0, 0.6))):
        kit.box("terrace", (cx, cy, 0.1 + k * 0.6), (r * 2, r * 2, h), step, base=True)
    z0 = 1.9
    kit.box("pedestal_base", (cx, cy, z0), (4.6, 4.6, 2.0), white, base=True)
    kit.prism("pedestal", [(-1.9, -1.9), (1.9, -1.9), (1.9, 1.9), (-1.9, 1.9)], 18.0, white, loc=(cx, cy, z0 + 2.0),
              top_scale=0.55)
    for sx in (-1, 1):   # the low wings that flank the shaft at its foot
        kit.box("pedestal_wing", (cx + sx * 2.8, cy, z0), (1.2, 2.6, 4.5), white, base=True)
    kit.box("pedestal_cap", (cx, cy, z0 + 20.0), (2.6, 2.6, 0.5), white, base=True)
    kit.ico("globe", (cx, cy, z0 + 20.5 + 1.7), 1.75, globe)
    for a in range(0, 360, 60):   # gold bands of the continents
        r = math.radians(a)
        kit.ico("continent", (cx + 1.45 * math.cos(r), cy + 1.45 * math.sin(r), z0 + 22.4 + (a % 120) / 200),
                0.6, kit.mat("continent", "#C9B77E", 0.6), squash=0.4)
    # Christ standing on the globe, arms slightly open
    sz = z0 + 23.9
    kit.cyl("robe", (cx, cy, sz + 1.6), 0.55, 3.2, white, 10, r2=0.4)
    kit.ico("head", (cx, cy, sz + 3.6), 0.38, white)
    for sx in (-1, 1):
        kit.beam("arm", (cx + sx * 0.35, cy, sz + 2.9), (cx + sx * 1.1, cy - 0.3, sz + 2.0), 0.22, white)

    for k in range(10):   # trees round the island edge
        a = 2 * math.pi * (k + 0.5) / 10
        x, y = cx + 9.6 * math.cos(a), cy + 9.6 * math.sin(a)
        if abs(y - cy) > 8.5:
            continue
        kit.tree(x, y, rnd.uniform(0.75, 0.9))
    kit.set_walls(["#E8DFCF", "#D6CDBE", "#EFE8DA", "#C9D3D3"])
    for (x, y, h) in ((-21.0, -12.0, 8.0), (21.0, -12.0, 10.0), (-21.0, 15.0, 12.0), (21.0, 15.0, 9.0),
                      (-12.0, 22.0, 7.0), (12.0, 22.0, 8.0)):
        kit.building(x, y, 7.0, 6.0, h, rooftop_tank=0.4, stair_room=0.3)
    wash(kit, (cx, cy, 1.9), 24.0, 4.0, energy=0.4)
    lamps(kit, ((-9, -16.5), (9, -16.5), (-17, 1), (17, 1)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-4, 1, "#2B2D33"), (10, 0, "#C9302C", "bus"), (21, 1, "#E8C547")])
    kit.vehicle(cx + 13.0, cy - 2.0, math.pi / 2, "#2E5E9E")
    kit.vehicle(cx - 13.0, cy + 3.0, -math.pi / 2, "#E7E2D6")
