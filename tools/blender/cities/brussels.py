"""Brussels: the Atomium (1958 World's Fair, André Waterkeyn).

Checked against a Wikipedia photo (5 Dec 2026), shapes and colours only:
nine polished steel spheres (published 18 m across) at the corners and
centre of a cube standing on one corner, the body diagonal upright,
joined by tubes along the twelve edges and from the centre to each corner;
the bottom sphere sits just above the ground on a column, and three pairs
of legs carry the lower ring; tree-lined lawns and paths around it.
Published height 102 m. 1 unit = 2.8 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "brussels",
    "national_of": "BE",
    "title": "Atomium",
    "places": ["brussels-be"],
    "lat": 50.8949, "lon": 4.3415, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (2.5, 0, 17),
}

A = 8.6     # half the cube's edge
R = 3.2     # sphere radius
LIFT = 3.6  # the bottom sphere's lowest point above the ground
YAW = math.radians(18)


def _rot(v, k, th):
    """Rodrigues: rotate v about the unit axis k by th."""
    c, s = math.cos(th), math.sin(th)
    kx, ky, kz = k
    vx, vy, vz = v
    cross = (ky * vz - kz * vy, kz * vx - kx * vz, kx * vy - ky * vx)
    dot = kx * vx + ky * vy + kz * vz
    return tuple(v[i] * c + cross[i] * s + k[i] * dot * (1 - c) for i in range(3))


def atom_points(cx, cy):
    """The nine sphere centres: a cube on its corner, body diagonal up."""
    axis = (1 / math.sqrt(2), -1 / math.sqrt(2), 0.0)   # (1,1,1) x Z, normalised
    th = math.acos(1 / math.sqrt(3))
    pts = [(0.0, 0.0, 0.0)]
    pts += [(sx * A, sy * A, sz * A) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    out = []
    for p in pts:
        x, y, z = _rot(p, axis, th)
        x, y = x * math.cos(YAW) - y * math.sin(YAW), x * math.sin(YAW) + y * math.cos(YAW)
        out.append((x, y, z))
    zmin = min(p[2] for p in out)
    return [(cx + x, cy + y, z - zmin + LIFT + R) for x, y, z in out]


def sphere(kit, name, c, r, mat):
    prof = [(r * math.cos(a), r * math.sin(a)) for a in [math.radians(-90 + 15 * i) for i in range(13)]]
    prof[0], prof[-1] = (0, -r), (0, r)
    return kit.lathe(name, prof, mat, 28, c)


def build(kit):
    M, rnd = kit.M, kit.rnd
    steel = kit.mat("atomium_steel", "#C9CED6", 0.22)
    tube = kit.mat("atomium_tube", "#AEB5BF", 0.3)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("esplanade", (0, -12.5, 0), (14, 11, 0.06), M.plaza, base=True)
    kit.box("plaza", (0, 2, 0), (26, 18, 0.06), M.plaza, base=True)

    cx, cy = 0.0, 3.0
    pts = atom_points(cx, cy)
    for i, p in enumerate(pts):
        sphere(kit, "AtomiumSphere", p, R, steel)
    corners = pts[1:]
    for i in range(8):           # the cube's twelve edges
        for j in range(i + 1, 8):
            a, b = corners[i], corners[j]
            if abs(math.dist(a, b) - 2 * A) < 0.01:
                kit.beam("edge_tube", a, b, 1.15, tube)
    for p in corners:            # centre to every corner
        kit.beam("diag_tube", pts[0], p, 1.15, tube)
    bottom = min(pts, key=lambda p: p[2])
    kit.cyl("column", (bottom[0], bottom[1], (bottom[2] - R) / 2 + 0.05), 1.0, bottom[2] - R + 0.1, tube, 16)
    # three pairs of legs to the lowest ring of spheres
    ring = sorted(corners, key=lambda p: p[2])[1:4]
    for p in ring:
        dx, dy = p[0] - cx, p[1] - cy
        d = math.hypot(dx, dy) or 1.0
        foot = (cx + dx / d * (d + 2.5), cy + dy / d * (d + 2.5))
        for side in (-1, 1):
            off = (-dy / d * 1.2 * side, dx / d * 1.2 * side)
            kit.beam("leg", (foot[0] + off[0], foot[1] + off[1], 0.0), (p[0], p[1], p[2] - R * 0.7), 0.7, tube)
    wash(kit, (cx, cy, 0.0), 30.0, 12.0, energy=0.3)
    for k, p in enumerate(pts):  # the small window lights each sphere carries at night
        kit.ico("sphere_light", (p[0], p[1] - R * 0.98, p[2] + 0.6), 0.16, M.bulb)

    for x in range(-22, 23, 4):
        if abs(x) < 8:
            continue
        kit.tree(x, -14.0, rnd.uniform(0.9, 1.05))
        kit.tree(x, 18.0, rnd.uniform(0.9, 1.05))
    for y in range(-10, 17, 5):
        kit.tree(-21.0, y, 1.0)
        kit.tree(21.0, y, 1.0)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-6, -6), (6, -6)))
    traffic(kit, [(-14, 0, "#E8E4DA"), (2, 1, "#3D6E9E"), (15, 0, "#C8322A", "bus")])
