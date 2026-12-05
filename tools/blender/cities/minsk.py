"""Minsk: the National Library of Belarus (2006).

Checked against Wikipedia (National Library of Belarus; 5 Dec 2026),
shapes and colours only: a 73 m rhombicuboctahedron of dark blue-green
glass on a wide three-storey podium, the "diamond" faced with panels
that light up in colours at night, an observation deck at the top; a
broad plaza and parkland round it. 1 unit = 2.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "minsk",
    "national_of": "BY",
    "title": "National Library of Belarus",
    "places": ["minsk-by"],
    "lat": 53.9312, "lon": 27.6460, "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 14),
}


def rhombicuboctahedron(kit, name, c, r, mat):
    """Vertices are all permutations of (±1, ±1, ±(1+√2)), scaled to r."""
    s = 1 + math.sqrt(2)
    pts = set()
    for a in (1, -1):
        for b in (1, -1):
            for d in (1, -1):
                for p in ((a, b, d * s), (a, b * s, d), (a * s, b, d)):
                    pts.add(p)
    verts = sorted(pts)
    k = r / math.sqrt(1 + 1 + s * s)
    v = [(c[0] + x * k, c[1] + y * k, c[2] + z * k) for x, y, z in verts]
    # build faces as the convex hull, by hand: every plane that has all points on one side
    import itertools
    faces = set()
    n = len(v)
    for i, j, l in itertools.combinations(range(n), 3):
        a, b, cc = v[i], v[j], v[l]
        u = [b[q] - a[q] for q in range(3)]
        w = [cc[q] - a[q] for q in range(3)]
        nrm = (u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0])
        if sum(x * x for x in nrm) < 1e-9:
            continue
        side = [sum(nrm[q] * (p[q] - a[q]) for q in range(3)) for p in v]
        if all(sd <= 1e-6 for sd in side) or all(sd >= -1e-6 for sd in side):
            on = tuple(sorted(m for m in range(n) if abs(side[m]) <= 1e-6))
            faces.add(on)
    out = []
    for f in faces:   # order each face's points round its centre, outward
        fc = [sum(v[m][q] for m in f) / len(f) for q in range(3)]
        nrm = [fc[q] - c[q] for q in range(3)]
        ax = [v[f[0]][q] - fc[q] for q in range(3)]
        ay = [nrm[1] * ax[2] - nrm[2] * ax[1], nrm[2] * ax[0] - nrm[0] * ax[2], nrm[0] * ax[1] - nrm[1] * ax[0]]

        def ang(m):
            d = [v[m][q] - fc[q] for q in range(3)]
            return math.atan2(sum(d[q] * ay[q] for q in range(3)), sum(d[q] * ax[q] for q in range(3)))
        out.append(sorted(f, key=ang))
    return kit.mesh(name, v, out, mat)


def build(kit):
    M = kit.M
    glass = kit.mat("library_glass", "#2F5C6E", 0.2)
    podium = kit.mat("library_podium", "#D7D9D6", 0.6)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plaza", (0, -4, 0), (40, 26, 0.08), M.plaza, base=True)
    kit.box("park", (0, 16.0, 0.08), (52, 10, 0.08), M.grass, base=True)
    cx, cy = 0.0, 4.0
    # the podium: three stepped storeys of glass bands
    kit.box("podium", (cx, cy, 0), (26, 20, 5.0), podium, base=True)
    for z in (1.0, 2.8):
        kit.box("podium_glass", (cx, cy - 10.05, z), (24, 0.15, 1.2), M.window_glow, base=True)
    kit.box("podium_roof", (cx, cy, 5.0), (26.4, 20.4, 0.4), podium, base=True)
    kit.cyl("diamond_stem", (cx, cy, 5.4 + 1.0), 3.0, 2.0, podium, 8)
    rhombicuboctahedron(kit, "national_library", (cx, cy, 17.4), 12.0, glass)
    kit.cyl("library_deck", (cx, cy, 27.2), 2.2, 1.2, podium, 8)
    kit.cyl("library_mast", (cx, cy, 28.8 + 1.0), 0.1, 2.0, M.steel, 6)
    wash(kit, (cx, cy, 5.4), 26.0, 14.0, energy=0.45)
    for x in range(-22, 23, 4):
        kit.tree(x, 16.0, 0.8)
    for x in (-21, -17, 17, 21):
        kit.tree(x, -12.0, 0.8)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-15, -6), (15, -6)))
    traffic(kit, [(-14, 0, "#F2F0EA"), (2, 1, "#3A8D5C", "bus"), (15, 0, "#C8302B")])
