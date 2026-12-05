"""Rome: the Colosseum with its broken south side, the Arch of Constantine,
umbrella pines.

Proportions (from memory of published figures, not verified this session): ellipse
189 x 156 m, 48 m tall; three arcaded storeys (Tuscan, Ionic, Corinthian
half-columns, 80 arches each) and an attic with small windows. On the
south side the outer ring is lost and the inner ring shows.
Scale: 1 unit = 4.8 m. Arches simplified from 80 to 56 per ring."""
import math

CITY = {
    "id": "rome",
    "national_of": "IT",
    "title": "Colosseum",
    "places": ["rome-it"],
    "lat": 41.8902,
    "lon": 12.4922,
    "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}

S = 1 / 4.8
A, B = 189 / 2 * S, 156 / 2 * S        # outer semi-axes
N = 56                                  # arches per ring
TIERS = [(0.0, 10.5), (10.5, 22.4), (22.4, 34.0)]  # arcade storeys (m)
ATTIC = (34.0, 48.0)


def build(kit):
    M, rnd = kit.M, kit.rnd
    trav = kit.mat("travertine", "#E3D4B6", 0.85)
    trav_dark = kit.mat("travertine_shade", "#C9B691", 0.85)
    brick = M.brick
    kit.set_walls(["#E7C9A0", "#D9A77C", "#EBD9B8", "#C98F6A", "#E3B892"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("piazza", (0, 0, 0), (50, 36, 0.06), kit.mat("sampietrini", "#B8AE9E"), base=True)

    cx, cy = 1.0, 0.5
    colosseum(kit, cx, cy, trav, trav_dark, brick)
    arch_of_constantine(kit, -18.5, -13.0, trav, trav_dark)

    for x, yy in [(-22, 3), (-21, 10), (-15, 18), (19, -15), (22, -9), (22, 12), (17, 19)]:
        kit.stone_pine(x, yy, rnd.uniform(0.85, 1.05))
    for p in [(-12, -17), (12, -17), (-21, -6), (21, 2)]:
        kit.lamp(*p)
    for ang in (-1.9, -1.2, 2.6):
        px, py = cx + math.cos(ang) * (A + 4), cy + math.sin(ang) * (B + 4)
        kit.floodlight((px, py, 0.8), (cx, cy, 6), energy=15000, cone_deg=60)

    for x, lane, col in [(-13, 0, "#9FC3D9"), (-1, 1, "#E0D6C4"), (11, 0, "#C3352D"), (20, 1, "#F4F1E6")]:
        kit.vehicle(x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, col)


def ring_points(a, b, n):
    pts = []
    for i in range(n):
        t = 2 * math.pi * (i + 0.5) / n
        px, py = a * math.cos(t), b * math.sin(t)
        tang = math.atan2(b * math.cos(t), -a * math.sin(t))
        pts.append((t, px, py, tang))
    return pts


def broken(t, tier):
    """Is the outer ring missing here? (south side, i.e. -Y, facing the camera)
    Returns how many tiers survive at angle t (jagged edge)."""
    s = math.sin(t)
    if s > -0.35:
        return 4
    edge = (-s - 0.35) / 0.65            # 0 at the break edge, 1 at due south
    return 1 if edge > 0.25 else 2 if edge > 0.1 else 3


def colosseum(kit, cx, cy, trav, shade, brick):
    e = kit.empty("Colosseum", (cx, cy, 0))
    # arena floor, hypogeum walls, cavea (seating slope)
    sand = kit.mat("arena_sand", "#D7C29A")
    ai, bi = A * 0.45, B * 0.45
    kit.lathe("arena", [(ai, 0.0), (ai, 0.25)], sand, 32, (0, 0, 0), e, sx=1.0, sy=bi / ai)
    for k in range(-4, 5):
        kit.box("hypogeum", (k * ai / 5, 0, 0.2), (0.35, bi * 1.5, 1.2), brick, e, base=True)
    for k in (-1, 1):
        kit.box("hypogeum", (0, k * bi * 0.35, 0.2), (ai * 1.6, 0.35, 1.2), brick, e, base=True)
    kit.lathe("cavea", [(ai * 1.04, 1.4), (A * 0.84, 7.6)], shade, 40, (0, 0, 0), e, sx=1.0, sy=(B * 0.84) / (A * 0.84),
              caps=False)
    kit.lathe("podium_wall", [(ai * 1.04, 0), (ai * 1.04, 1.4)], brick, 40, (0, 0, 0), e, sx=1.0, sy=bi / ai, caps=False)

    # inner ring (visible where the outer one has fallen)
    ia, ib = A * 0.86, B * 0.86
    for t, px, py, tang in ring_points(ia, ib, N):
        kit.box("inner_pier", (px, py, 0), (0.9, 0.9, 8.0), brick, e, base=True, rot=(0, 0, tang))
    kit.lathe("inner_band", [(ia, 7.6), (ia, 8.4)], brick, 48, (0, 0, 0), e, sx=1.0, sy=ib / ia, caps=False)

    # outer facade: piers with half-columns, arches, cornices; attic with pilasters
    span = 2 * math.pi * (A + B) / 2 / N
    for t, px, py, tang in ring_points(A, B, N):
        keep = broken(t, 0)
        for tier, (z0, z1) in enumerate(TIERS[:min(keep, 3)]):
            h = (z1 - z0) * S
            zb = z0 * S
            kit.box("pier", (px, py, zb), (span * 0.36, 1.2, h), trav, e, base=True, rot=(0, 0, tang))
            # engaged half-column on the outer face
            nx, ny = math.cos(tang - math.pi / 2), math.sin(tang - math.pi / 2)
            kit.cyl("half_col", (px - nx * 0.6, py - ny * 0.6, zb + h / 2), 0.22, h * 0.92, trav, 8, e)
            # arch head between this pier and the next
            t2 = t + math.pi / N
            ax, ay = A * math.cos(t2), B * math.sin(t2)
            kit.arch("arch", (ax, ay, zb + h * 0.58), span * 0.62, 0.22, 1.1, trav, e,
                     rot=(0, 0, math.atan2(B * math.cos(t2), -A * math.sin(t2))), segs=6)
            kit.box("cornice", (ax, ay, zb + h - 0.35), (span * 1.02, 1.3, 0.35), shade, e, base=True,
                    rot=(0, 0, math.atan2(B * math.cos(t2), -A * math.sin(t2))))
        if keep >= 4:
            z0, z1 = ATTIC[0] * S, ATTIC[1] * S
            t2 = t + math.pi / N
            ang = math.atan2(B * math.cos(t2), -A * math.sin(t2))
            ax, ay = A * math.cos(t2), B * math.sin(t2)
            kit.box("attic", (ax, ay, z0), (span * 1.02, 1.2, z1 - z0), trav, e, base=True, rot=(0, 0, ang))
            kit.box("pilaster", (px, py, z0), (0.3, 1.35, z1 - z0), shade, e, base=True, rot=(0, 0, tang))
            if int(t * N / (2 * math.pi)) % 2 == 0:
                kit.box("attic_window", (ax, ay, z0 + (z1 - z0) * 0.45), (span * 0.25, 1.25, 0.55), kit.M.dark, e,
                        base=True, rot=(0, 0, ang))
    # broken wall end: ragged brick buttress on each side of the gap
    for t in (math.radians(-160), math.radians(-20)):
        px, py = A * 0.97 * math.cos(t), B * 0.97 * math.sin(t)
        kit.box("buttress", (px, py, 0), (2.2, 2.4, 10.5), brick, e, base=True, rot=(0, 0, t))


def arch_of_constantine(kit, x, y, stone, shade):
    e = kit.empty("ArchOfConstantine", (x, y, 0), (0, 0, math.radians(15)))
    kit.box("body", (0, 0, 0), (8.0, 2.6, 5.4), stone, e, base=True)
    kit.box("attic", (0, 0, 5.4), (8.0, 2.6, 1.8), shade, e, base=True)
    for fy in (-1, 1):
        f = kit.empty("face", (0, fy * 1.32, 0), (0, 0, 0 if fy < 0 else math.pi), e)
        kit.opening("main", (0, 0.4, 0), 2.6, 4.2, 0.5, kit.M.dark, f, pointed=False)
        for sx in (-1, 1):
            kit.opening("side", (sx * 2.85, 0.4, 0), 1.2, 2.6, 0.5, kit.M.dark, f, pointed=False)
            for cx in (sx * 1.75, sx * 3.75):
                kit.cyl("col", (cx, -0.25, 2.6), 0.22, 4.8, stone, 8, f)
