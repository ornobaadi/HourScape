"""Narayanganj: the monument on the Chashara roundabout, the city's
landmark crossing, with the Shitalakshya river port behind.

Checked against four photos the owner sent (5 Dec 2026), shapes and
colours only: a round traffic island with a low railing; three white
concrete legs that lean inward like a tripod up to a white triangular
ring; from there three red square columns rise, drawing slightly
together, to an open box of beige panels whose corner posts step up
above it; a curved silver band wraps around the columns at mid height;
a memorial plaque (white tablets in a brown frame) stands between the
legs. Height estimated ~ 20 m from the street lamps. Narayanganj is a
river port: double-deck launches on the Shitalakshya behind. Rickshaws
and green CNGs circle the island. 1 unit = 0.6 m for the monument."""
import math

from cities._common import lamps, three_wheeler, wash
from cities.dhaka import RICKSHAW_COLOURS, rickshaw

CITY = {
    "id": "narayanganj",
    "title": "Chashara Square",
    "places": ["narayanganj-bd"],
    "lat": 23.6230, "lon": 90.4995, "tz_hours": 6,
    "north_deg": 0.0,
    "ortho_scale": 92,
    "target": (2.5, 0, 14),
}

CX, CY = 0.0, -3.0


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("chashara_white", "#E6E4DE", 0.7)
    red = kit.mat("chashara_red", "#C8323A", 0.6)
    beige = kit.mat("chashara_beige", "#C9B48E", 0.8)
    kit.set_walls(["#E4DCCB", "#D9CBB0", "#C8D0D6", "#E8D4BE", "#BFC6B6", "#EDE6D8"])
    kit.diorama(52)
    # the roundabout: a ring of road around a grassed island
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.cyl("ring_road", (CX, CY, 0.03), 14.5, 0.06, M.road, 48)
    kit.box("approach", (CX, -14.5, 0), (8.0, 9.0, 0.06), M.road, base=True)
    kit.box("approach", (CX + 17.5, CY, 0), (9.0, 7.0, 0.06), M.road, base=True)
    kit.box("approach", (CX - 17.5, CY, 0), (9.0, 7.0, 0.06), M.road, base=True)
    kit.cyl("island_kerb", (CX, CY, 0.2), 9.0, 0.4, M.stone, 48)
    kit.cyl("island", (CX, CY, 0.42), 8.6, 0.06, kit.mat("chashara_lawn", "#6FA857"), 48)
    railing(kit, 8.3)

    monument(kit, white, red, beige)
    wash(kit, (CX, CY, 0.5), 30.0, 5.0, energy=0.3)

    # the city around the crossing: concrete blocks, billboards
    for x, y, w, d, h in [(-20, -12, 9, 7, 9), (-21, 6, 8, 9, 13), (20, -12, 9, 7, 11), (21, 6, 8, 9, 16),
                          (-15, 15, 8, 6, 10), (16, 15.5, 7, 6, 12)]:
        kit.building(x, y, w, d, h, rooftop_tank=0.8, stair_room=0.6)
    for x, y, col in [(-20, -8.3, "#C8322A"), (20, -8.3, "#2F6FA8"), (-15, 11.8, "#E2B23A")]:
        kit.box("billboard", (x, y, 5.0), (6.0, 0.2, 2.4), kit.mat(f"billboard_{col}", col, 0.6), base=True)
    # the Shitalakshya river port behind
    river = kit.mat("shitalakshya", "#5F807A", 0.12)
    kit.box("river", (0, 22.5, 0.07), (52, 7, 0.06), river, base=True)
    blue = kit.mat("launch_blue", "#2F6FA8", 0.5)
    for x, y, yaw, length in [(-12, 22.0, 0.03, 13.0), (13, 23.5, 3.12, 12.0)]:
        b = kit.boat(x, y, yaw, length, "#F2EFE6", cabin=True)
        kit.box("upper_deck", (-length * 0.1, 0, 1.6), (length * 0.5, length * 0.2, 0.9), M.window_glow, b, base=True)
        kit.box("upper_roof", (-length * 0.1, 0, 2.5), (length * 0.55, length * 0.24, 0.12), blue, b, base=True)

    for x, y in [(-14, 9), (14, 9), (-24, -1), (24, -1)]:
        kit.palm(x, y, rnd.uniform(0.8, 1.0))
    lamps(kit, ((-11, -16.5), (11, -16.5), (-12, 7), (12, 7)), height=7.0)
    # rickshaws and CNGs going round
    for k, col in enumerate(RICKSHAW_COLOURS[:3]):
        a = math.radians(-120 + k * 45)
        rickshaw(kit, CX + math.cos(a) * 11.8, CY + math.sin(a) * 11.8, a + math.pi / 2, col)
    for a_deg, col in [(-20, "#2E8B45"), (35, "#2E8B45"), (160, "#2E8B45")]:
        a = math.radians(a_deg)
        three_wheeler(kit, CX + math.cos(a) * 12.8, CY + math.sin(a) * 12.8, a + math.pi / 2, col)
    for x, lane, col in [(-14, 0, "#2E8B45"), (16, 1, "#E2B23A")]:
        three_wheeler(kit, x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, col)


def railing(kit, r):
    rail = kit.mat("chashara_rail", "#9AA0A8", 0.5)
    n = 36
    pts = [(CX + math.cos(2 * math.pi * k / n) * r, CY + math.sin(2 * math.pi * k / n) * r) for k in range(n)]
    for k in range(n):
        (x0, y0), (x1, y1) = pts[k], pts[(k + 1) % n]
        kit.box("rail_post", (x0, y0, 0.45), (0.12, 0.12, 1.0), rail, base=True)
        kit.beam("rail", (x0, y0, 1.4), (x1, y1, 1.4), 0.08, rail)


def _frame(a):
    """Radial (out) and tangent unit vectors for angle a, in counter-clockwise order."""
    return (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))


def _quad(c, u, t, w, d):
    # counter-clockwise: tangent first, then radial
    return [(c[0] + t[0] * s * w / 2 + u[0] * r * d / 2, c[1] + t[1] * s * w / 2 + u[1] * r * d / 2)
            for s, r in ((-1, 1), (1, 1), (1, -1), (-1, -1))]


def monument(kit, white, red, beige):
    from cities._common import loft
    z0 = 0.5
    kit.cyl("plinth", (CX, CY, z0 / 2 + 0.2), 4.8, z0, kit.M.stone, 32)
    angles = [math.radians(a) for a in (-150, -30, 90)]
    ring_z, top_z = z0 + 9.0, z0 + 27.0
    tops = []
    for a in angles:
        u, t = _frame(a)
        b = (CX + u[0] * 4.0, CY + u[1] * 4.0)
        tp = (CX + u[0] * 1.9, CY + u[1] * 1.9)
        # the white leg: wide at the foot, narrowing as it leans in
        loft(kit, "leg", [(z0, _quad(b, u, t, 2.6, 1.3)), (ring_z, _quad(tp, u, t, 1.1, 1.0))], white)
        tops.append(tp)
    # the white triangular ring the legs meet
    tri_out = [(CX + math.cos(a) * 3.0, CY + math.sin(a) * 3.0) for a in angles]
    loft(kit, "ring", [(ring_z - 0.6, tri_out), (ring_z + 0.3, tri_out)], white)
    # three red columns rising and drawing together
    col_top = []
    for a in angles:
        u, _ = _frame(a)
        p0 = (CX + u[0] * 1.9, CY + u[1] * 1.9, ring_z + 0.3)
        p1 = (CX + u[0] * 1.5, CY + u[1] * 1.5, top_z)
        kit.beam("red_column", p0, p1, 1.0, red)
        col_top.append(p1)
    # the silver band wrapping round the columns, tilted
    steel = kit.M.steel
    tilt, rr, zc = math.radians(16), 2.6, ring_z + 7.5
    pts = []
    for k in range(15):
        th = math.radians(-40 + k * 20)
        x, y = math.cos(th) * rr, math.sin(th) * rr
        z = y * math.sin(tilt)
        y = y * math.cos(tilt)
        pts.append((CX + x, CY + y, zc + z))
    for p, q in zip(pts, pts[1:]):
        kit.beam("silver_band", p, q, 0.95, steel, d=0.22)
    # the open beige box on top, its corner posts stepping up
    s, hb, wall = 5.4, 2.8, 0.5
    kit.box("box_floor", (CX, CY, top_z), (s, s, 0.5), beige, base=True)
    for (dx, dy), (w, d) in [((0, -s / 2 + wall / 2), (s, wall)), ((0, s / 2 - wall / 2), (s, wall)),
                             ((-s / 2 + wall / 2, 0), (wall, s)), ((s / 2 - wall / 2, 0), (wall, s))]:
        kit.box("box_wall", (CX + dx, CY + dy, top_z + 0.5), (w, d, hb), beige, base=True)
    for (sx, sy), h in [((-1, -1), 1.2), ((1, -1), 2.6), ((1, 1), 1.6), ((-1, 1), 3.0)]:
        px, py = CX + sx * (s / 2 - 0.4), CY + sy * (s / 2 - 0.4)
        kit.box("corner_post", (px, py, top_z + 0.5), (0.9, 0.9, hb + h), beige, base=True)
        kit.box("corner_step", (px + sx * 0.3, py + sy * 0.3, top_z + 0.5 + hb + h - 0.9), (0.5, 0.5, 0.9), beige,
                base=True)
    # the memorial plaque between the legs, facing the street
    kit.box("plaque_frame", (CX, CY - 1.2, z0), (2.4, 0.35, 3.2), kit.mat("plaque_brown", "#9A5A2E", 0.7), base=True)
    for dx in (-0.55, 0.55):
        kit.box("plaque_tablet", (CX + dx, CY - 1.4, z0 + 0.4), (0.9, 0.06, 2.4), kit.M.marble, base=True)
