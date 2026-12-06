"""Shared set dressing for city files: the standard front street, side
blocks, lamps and traffic. Keeps each city file about its landmark.
(Files starting with "_" are not cities; dryrun --all skips them.)"""
import math


def street(kit, plaza_hex=None, plaza=(0, -2, 44, 30)):
    """Diorama tile, the road along the front edge, kerb, and a plaza."""
    M = kit.M
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    if plaza:
        x, y, w, d = plaza
        mat = kit.mat("plaza_" + plaza_hex, plaza_hex) if plaza_hex else M.plaza
        kit.box("plaza", (x, y, 0), (w, d, 0.06), mat, base=True)


def side_blocks(kit, roof="mansard", sides=(-1, 1), y0=-16.0, y1=17.0, h=(6.5, 9.0), roof_h=1.8,
                roof_mat=None, x=22.8, depth=5.4):
    """Rows of period buildings down the left/right edges of the tile."""
    rnd = kit.rnd
    for sx in sides:
        y = y0
        while y < y1 - 0.5:
            d = min(rnd.uniform(5.0, 7.0), y1 - y)
            if roof == "flat":
                kit.building(sx * x, y + d / 2, depth, d - 0.4, rnd.uniform(*h), rooftop_tank=0, stair_room=0.3)
            else:
                kit.roofed(sx * x, y + d / 2, depth, d - 0.4, rnd.uniform(*h), roof, roof_h=roof_h, roof_mat=roof_mat)
            y += d


def lamps(kit, pts=((-14, -16.5), (14, -16.5), (-14, 13), (14, 13)), height=5.0):
    for p in pts:
        kit.lamp(*p, height=height)


def flood(kit, target, spread=9.0, y=-13.0, energy=13000, cone=50, z=0.6):
    tx = target[0]
    for sx in (-1, 1):
        kit.floodlight((tx + sx * spread, y, z), target, energy=energy, cone_deg=cone)


def wash(kit, center, height, radius, energy=1.0):
    """Night floodlighting that actually lights the landmark: three spots on
    the camera side, set back and raised, aimed at mid-height, with cones
    sized to cover the whole building. Ground-level spots right next to a
    plinth only make hot spots on the plinth.
    center: (x, y, base_z); height/radius: the landmark's size in units."""
    cx, cy, z0 = center
    target = (cx, cy, z0 + height * 0.5)
    dist = radius * 2.2 + 6.0
    for ang in (-120, -65, -15):   # degrees: the arc facing the camera (+X, -Y)
        a = math.radians(ang)
        pos = (cx + math.cos(a) * dist, cy + math.sin(a) * dist, z0 + max(2.0, height * 0.25))
        cone = math.degrees(2 * math.atan((max(height, radius * 1.4) * 0.62) / dist))
        kit.floodlight(pos, target, energy=9000 * energy * (dist / 14.0) ** 2, cone_deg=min(85, cone))


def traffic(kit, cars):
    """cars: [(x, lane 0|1, colour, kind, extra-kwargs)]; lane 0 heads +X."""
    for c in cars:
        x, lane, col = c[0], c[1], c[2]
        kind = c[3] if len(c) > 3 else "car"
        kw = c[4] if len(c) > 4 else {}
        kit.vehicle(x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, col, kind, **kw)


def trees(kit, pts, s=0.85, kind="tree"):
    for x, y in pts:
        getattr(kit, kind)(x, y, s)


def three_wheeler(kit, x, y, yaw, colour, canopy="#2A2A30"):
    """Auto-rickshaw / CNG / tuk-tuk: short body, one front wheel, two rear
    wheels, a rounded canopy. Faces +X before yaw."""
    M = kit.M
    e = kit.empty("three_wheeler", (x, y, 0.06), (0, 0, yaw))
    body = kit.mat(f"tw_{colour}", colour, 0.45)
    top = kit.mat(f"tw_top_{canopy}", canopy, 0.6)
    kit.box("tub", (-0.2, 0, 0.35), (2.2, 1.3, 0.75), body, e, base=True)
    kit.box("nose", (1.1, 0, 0.35), (0.6, 0.7, 0.9), body, e, base=True)
    kit.box("screen", (0.75, 0, 1.1), (0.08, 1.1, 0.7), kit.mat("glass", "#2C3A4E", 0.2), e, base=True)
    kit.shell("canopy", (-0.25, 0, 1.0), 1.0, top, parent=e, rot=(0, 0, math.pi / 2), sx=1.25, sy=0.7, sz=0.95,
              part=1.0)
    kit.cyl("fwheel", (1.2, 0, 0.32), 0.32, 0.2, M.tire, 10, e, (math.pi / 2, 0, 0))
    for sy in (-0.62, 0.62):
        kit.cyl("rwheel", (-0.8, sy, 0.32), 0.32, 0.2, M.tire, 10, e, (math.pi / 2, 0, 0))
    return e


def eave_roof(kit, center, w, d, h, mat, parent=None, flare=1.2, top_scale=0.35, tip_mat=None):
    """Chinese/Vietnamese hipped roof: a tapered hip plus four upturned
    corner tips. center = (x, y, z) of the eave line."""
    x, y, z = center
    kit.prism("eave_roof", [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)], h, mat,
              loc=(x, y, z), parent=parent, top_scale=top_scale)
    tm = tip_mat or mat
    for sx in (-1, 1):
        for sy in (-1, 1):
            p0 = (x + sx * w / 2 * 0.92, y + sy * d / 2 * 0.92, z + 0.1)
            p1 = (x + sx * (w / 2 + flare * 0.7), y + sy * (d / 2 + flare * 0.7), z + flare)
            kit.beam("eave_tip", p0, p1, 0.35, tm, parent)


def loft(kit, name, levels, material, parent=None, loc=(0, 0, 0)):
    """Solid through closed outlines at several heights:
    levels = [(z, [(x, y), ...]), ...], every outline with the same number
    of points, counter-clockwise, bottom first."""
    n = len(levels[0][1])
    verts = [(px, py, z) for z, pts in levels for px, py in pts]
    faces = [list(reversed(range(n))), [len(levels) * n - n + i for i in range(n)]]
    for li in range(len(levels) - 1):
        a, b = li * n, (li + 1) * n
        faces += [[a + i, a + (i + 1) % n, b + (i + 1) % n, b + i] for i in range(n)]
    return kit.mesh(name, verts, faces, material, parent, loc)


def hill(kit, name, cx, cy, rx, ry, h, material, n=14, levels=6, rough=0.12, top=0.12, cap=None, cap_from=0.62,
         power=1.25):
    """A natural hill or peak: a loft of jagged ellipses shrinking to a small
    top. rough jitters each outline point; top is the summit radius as a
    fraction of the base; cap (a material) adds a snow/rock cap from
    cap_from (fraction of h) upward, following the same slopes."""
    rnd = kit.rnd
    jit = [1.0 + rnd.uniform(-rough, rough) for _ in range(n)]

    def ring(t, grow=1.0):
        f = (top + (1 - top) * (1 - t) ** power) * grow
        out = []
        for i in range(n):
            a = 2 * math.pi * i / n
            out.append((cx + math.cos(a) * rx * f * jit[i], cy + math.sin(a) * ry * f * jit[i]))
        return out

    ts = [i / (levels - 1) for i in range(levels)]
    loft(kit, name, [(h * t, ring(t)) for t in ts], material)
    if cap is not None:
        cts = [cap_from + (1 - cap_from) * i / 3 for i in range(4)]
        loft(kit, name + "_cap", [(h * t - 0.05, ring(t, 1.025)) for t in cts[:-1]] + [(h + 0.12, ring(1.0, 1.03))],
             cap)


def hill_z(cx, cy, rx, ry, h, x, y, top=0.12, power=1.25):
    """Ground height of a hill() (ignoring its jitter) at (x, y); 0 outside."""
    rho = math.hypot((x - cx) / rx, (y - cy) / ry)
    if rho >= 1.0:
        return 0.0
    if rho <= top:
        return h
    return h * (1 - ((rho - top) / (1 - top)) ** (1 / power))
