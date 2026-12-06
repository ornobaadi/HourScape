"""Pyongyang: the Ryugyong Hotel.

Drawn from general knowledge of published photos and figures, shapes and
colours only: a 105-storey, 330 m pyramid of three long wings meeting at
120 degrees, each wing stepping down in terraces from the apex to the
ground; blue-grey glass cladding (fitted 2011); a broad cylindrical crown
of stacked rings near the top under a short cone. Around it the wide
empty avenues of Pyongyang and its pastel slab apartment blocks.
1 unit = 6 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "pyongyang",
    "national_of": "KP",
    "title": "Ryugyong Hotel",
    "places": ["pyongyang-kp"],
    "lat": 39.0365, "lon": 125.7310, "tz_hours": 9,
    "north_deg": 0.0,
    "ortho_scale": 104,
    "target": (0.0, 2, 22),
}

H = 48.0     # apex of the wings


def wing(kit, ang, L, w, glass, parent):
    """One wing: a stepped wedge from the apex at the centre down to the
    ground at r = L, extruded across its width."""
    steps = 9
    rs = [L * (1 - k / steps) for k in range(steps + 1)]
    zs = [3.0 + (H - 3.0) * k / steps for k in range(steps + 1)]
    prof = [(0.0, 0.0), (L, 0.0), (L, 3.0)]
    for k in range(steps):
        prof += [(rs[k], zs[k + 1]), (rs[k + 1], zs[k + 1])]
    prof = [p for i, p in enumerate(prof) if i == 0 or p != prof[i - 1]]
    # side polygons at y = -w/2 and y = +w/2, then the band of quads around
    n = len(prof)
    verts = [(r, -w / 2, z) for r, z in prof] + [(r, w / 2, z) for r, z in prof]
    faces = [list(range(n)), [n + i for i in reversed(range(n))]]
    faces += [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
    kit.mesh("ryugyong_wing", verts, faces, glass, parent, rot=(0, 0, ang))


def build(kit):
    M, rnd = kit.M, kit.rnd
    glass = kit.mat("ryugyong_glass", "#7E97AB", 0.25)
    frame = kit.mat("ryugyong_frame", "#C9CED3", 0.5)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plaza", (0, 1.0, 0), (36.0, 34.0, 0.06), kit.mat("ryugyong_plaza", "#C9C4BA", 0.9), base=True)

    e = kit.empty("ryugyong", (0, 4.0, 0.06))
    for ang in (0.0, 120.0, -120.0):
        wing(kit, math.radians(ang), 15.0, 7.0, glass, e)
    # a pale band at each terrace edge so the steps read from afar
    for ang in (0.0, 120.0, -120.0):
        a = math.radians(ang)
        for k in range(1, 9):
            r = 15.0 * (1 - k / 9)
            z = 3.0 + (H - 3.0) * k / 9
            kit.box("terrace_edge", (math.cos(a) * r, math.sin(a) * r, z - 0.25), (0.3, 7.1, 0.25), frame, e,
                    base=True, rot=(0, 0, a))
    # the crown: stacked rings, then the cone
    kit.cyl("crown_core", (0, 0, H + 2.0), 3.2, 4.0, glass, 24, e)
    for k in range(4):
        kit.cyl("crown_ring", (0, 0, H - 2.0 + k * 1.6), 5.2 - k * 0.5, 0.45, frame, 24, e)
    kit.cyl("crown_drum", (0, 0, H + 5.0), 4.2, 2.0, glass, 24, e)
    kit.cyl("crown_cone", (0, 0, H + 6.0 + 1.6), 4.2, 3.2, frame, 24, e, r2=1.0)
    kit.cyl("spire", (0, 0, H + 9.2 + 1.0), 0.4, 2.0, frame, 8, e, r2=0.1)
    # lit window bands up the front wings for the night
    for ang in (0.0, -120.0):
        a = math.radians(ang)
        n = (-math.sin(a), math.cos(a))   # wing side normal
        for k in range(1, 8, 2):
            r = 15.0 * (1 - (k + 0.5) / 9)
            z = 3.0 + (H - 3.0) * (k + 0.5) / 9 - 1.4
            for sgn in (-1, 1):
                kit.box("lit_band", (math.cos(a) * r * 0.5 + sgn * n[0] * 3.53,
                                     4.0 + math.sin(a) * r * 0.5 + sgn * n[1] * 3.53, z),
                        (r, 0.06, 0.5), M.window_glow, base=True, rot=(0, 0, a))

    # pastel slab apartment blocks at the edges, kept low at the front
    kit.set_walls(["#E9D7C0", "#CFE0D8", "#E8C9C4", "#DADDE6", "#F0E3B8"])
    for (x, y, w, d, h) in ((-21.0, -12.0, 7, 5, 6.0), (21.0, -12.0, 7, 5, 6.0), (-21.0, 4.0, 7, 12, 14.0),
                            (21.0, 6.0, 7, 12, 16.0), (-14.0, 22.0, 14, 6, 18.0), (14.0, 22.0, 14, 6, 15.0)):
        kit.building(x, y, w, d, h, rooftop_tank=0.0, stair_room=0.2)
    for (x, y) in ((-14, -13), (-8, -13), (8, -13), (14, -13), (-16, -4), (16, -4)):
        kit.tree(x, y, rnd.uniform(0.8, 0.95))
    wash(kit, (0, 4.0, 0.06), 40.0, 12.0, energy=0.25)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-15, -8), (15, -9)))
    traffic(kit, [(-12, 0, "#2E5E9E", "tram"), (14, 1, "#2B2D33")])
