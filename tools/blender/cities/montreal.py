"""Montreal: the Biosphère, Buckminster Fuller's geodesic dome for Expo 67
on Île Sainte-Hélène.

Checked against a Wikipedia photo (5 Dec 2026), shapes and colours only:
a three-quarter sphere (published 76 m across, 62 m tall) of thin steel
struts in a fine triangular geodesic lattice, open since its acrylic skin
burned in 1976, with the museum's terraces and a tower standing inside;
a reflecting pool in front; trees around. 1 unit = 2.2 m.
The lattice is one mesh of thin struts on a frequency-8 icosphere."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "montreal",
    "title": "Biosphère",
    "places": ["montreal-ca"],
    "lat": 45.5140, "lon": -73.5319, "tz_hours": -5,
    "north_deg": 0.0,
    "ortho_scale": 92,
    "target": (2.5, 0, 14),
}

R = 17.0
CUT = -0.63  # the sphere is cut off at this fraction of the radius below its centre
FREQ = 8


def _icosahedron():
    p = (1 + math.sqrt(5)) / 2
    v = [(-1, p, 0), (1, p, 0), (-1, -p, 0), (1, -p, 0), (0, -1, p), (0, 1, p), (0, -1, -p), (0, 1, -p),
         (p, 0, -1), (p, 0, 1), (-p, 0, -1), (-p, 0, 1)]
    f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6),
         (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10),
         (8, 6, 7), (9, 8, 1)]
    return v, f


def _norm(p):
    n = math.sqrt(sum(c * c for c in p))
    return tuple(c / n for c in p)


def geodesic_edges():
    """Unique edges of a frequency-FREQ geodesic sphere, on the unit sphere."""
    v, faces = _icosahedron()
    edges = set()
    key = lambda p: tuple(round(c, 5) for c in p)
    for a, b, c in faces:
        A, B, C = v[a], v[b], v[c]
        grid = {}
        for i in range(FREQ + 1):
            for j in range(FREQ + 1 - i):
                k = FREQ - i - j
                p = tuple((A[n] * i + B[n] * j + C[n] * k) / FREQ for n in range(3))
                grid[(i, j)] = _norm(p)
        for i in range(FREQ + 1):
            for j in range(FREQ + 1 - i):
                for di, dj in ((1, 0), (0, 1), (-1, 1)):
                    q = (i + di, j + dj)
                    if q in grid:
                        e = tuple(sorted((key(grid[(i, j)]), key(grid[q]))))
                        edges.add(e)
    return list(edges)


def lattice(kit, cx, cy, cz, mat, w=0.13):
    verts, faces = [], []
    # Turn the sphere so the icosahedron's 5-fold pole points up.
    for p, q in geodesic_edges():
        if p[1] < CUT or q[1] < CUT:
            continue
        p0 = (cx + p[0] * R, cy + p[2] * R, cz + p[1] * R)
        p1 = (cx + q[0] * R, cy + q[2] * R, cz + q[1] * R)
        d = tuple(b - a for a, b in zip(p0, p1))
        n = _norm(tuple(a - c for a, c in zip(p0, (cx, cy, cz))))
        side = _norm((d[1] * n[2] - d[2] * n[1], d[2] * n[0] - d[0] * n[2], d[0] * n[1] - d[1] * n[0]))
        base = len(verts)
        for end in (p0, p1):
            for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                verts.append(tuple(end[i] + side[i] * s * w + n[i] * t * w for i in range(3)))
        faces += [[base + 0, base + 1, base + 2, base + 3], [base + 7, base + 6, base + 5, base + 4]]
        for i in range(4):
            j = (i + 1) % 4
            faces.append([base + i, base + 4 + i, base + 4 + j, base + j])
    kit.mesh("BiosphereLattice", verts, faces, mat)


def build(kit):
    M, rnd = kit.M, kit.rnd
    steel = kit.mat("biosphere_steel", "#C3C9D0", 0.35)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    cx, cy = 0.0, 4.0
    cz = -CUT * R
    kit.cyl("dome_floor", (cx, cy, 0.05), R * math.sqrt(1 - CUT * CUT) + 0.3, 0.1, M.plaza, 48)
    lattice(kit, cx, cy, cz, steel)
    # the museum inside: stacked terraces and a stair tower
    concrete = kit.mat("biosphere_concrete", "#D8D4CC", 0.8)
    for k, (w, d, z) in enumerate([(16, 12, 0), (13, 9, 5.5), (9, 6, 11)]):
        kit.box("terrace", (cx + 1.0, cy + 1.0, z), (w, d, 0.8), concrete, base=True)
        kit.box("terrace_glass", (cx + 1.0, cy + 1.0, z + 0.8), (w * 0.7, d * 0.7, 2.4), M.window_glow, base=True)
    kit.box("stair_tower", (cx - 6.0, cy - 1.0, 0), (3.0, 3.0, 18.0), concrete, base=True)
    wash(kit, (cx, cy, 0.0), 26.0, 17.0, energy=0.3)
    kit.box("pool", (cx, -12.5, 0.07), (24, 6.0, 0.06), M.water, base=True)
    kit.box("pool_edge", (cx, -12.5, 0), (25, 7.0, 0.05), M.stone, base=True)
    for x, y in [(-22, -10), (-22, 0), (-21, 12), (22, -10), (22, 2), (21, 14), (-12, 22), (12, 22)]:
        if rnd.random() < 0.5:
            kit.conifer(x, y, rnd.uniform(1.0, 1.3))
        else:
            kit.tree(x, y, rnd.uniform(1.0, 1.2))
    lamps(kit, ((-14, -16.5), (14, -16.5)))
    traffic(kit, [(-12, 0, "#E8E4DA"), (10, 1, "#2A2D33")])
