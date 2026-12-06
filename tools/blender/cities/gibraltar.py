"""Gibraltar: the Rock.

Drawn from general knowledge of published photos, shapes and colours
only: the long limestone ridge of the Rock, a sheer grey cliff at its
north end and a long back sloping south, scrubby green maquis on its
lower flanks; the town packed at its western foot in white and cream
blocks with terracotta roofs; the square crenellated Tower of Homage of
the Moorish Castle on the slope above the town. 1 unit = 18 m for the
Rock (426 m), the town at a kinder scale."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "gibraltar",
    "national_of": "GI",
    "title": "Rock of Gibraltar",
    "places": ["gibraltar-gi"],
    "lat": 36.145, "lon": -5.353, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (0.0, 4, 11),
}


def rock(kit, lime, scrub):
    """Cross-sections along X (north = -X, the cliff end), lofted into one mesh."""
    xs = [-24.0, -20.0, -14.0, -8.0, -2.0, 4.0, 10.0, 16.0, 22.0, 25.0]
    hs = [24.0, 25.5, 24.0, 22.0, 23.0, 20.0, 16.0, 11.0, 6.0, 3.0]
    y0, y1, ym = 6.0, 25.5, 17.0
    secs = []
    for x, h in zip(xs, hs):
        secs.append([(x, y0, 0.0), (x, y0 + 3.5, h * 0.35), (x, ym - 2.0, h * 0.92), (x, ym, h),
                     (x, ym + 2.5, h * 0.8), (x, y1, 0.0)])
    n = len(secs[0])
    verts = [v for s in secs for v in s]
    faces = [list(reversed(range(n))), [len(verts) - n + i for i in range(n)]]
    for k in range(len(secs) - 1):
        a, b = k * n, (k + 1) * n
        faces += [[a + i, b + i, b + i + 1, a + i + 1] for i in range(n - 1)]
        faces.append([a + n - 1, b + n - 1, b, a])
    kit.mesh("the_rock", verts, faces, lime)
    # scrub on the lower western flank
    for k in range(9):
        x = -18.0 + k * 4.6
        h = 24.0 - k * 1.8
        kit.ico("maquis", (x, y0 + 2.4 + (k % 2) * 0.8, h * 0.22), 2.6, scrub, squash=0.45)
        kit.ico("maquis", (x + 2.0, y0 + 5.5, h * 0.56), 2.2, scrub, squash=0.4)
        if k % 2 == 0:
            kit.ico("maquis", (x - 1.0, y0 + 8.5, h * 0.86), 1.8, scrub, squash=0.35)


def build(kit):
    M, rnd = kit.M, kit.rnd
    lime = kit.mat("gibraltar_limestone", "#9C968A", 0.9)
    scrub = kit.mat("gibraltar_scrub", "#5E7F4A", 0.95)
    castle = kit.mat("moorish_castle", "#C9B48E", 0.9)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    rock(kit, lime, scrub)

    # the Moorish Castle's Tower of Homage on the slope, front left
    tx, ty = -17.0, 2.0
    kit.box("castle_platform", (tx, ty, 0.0), (9.0, 7.0, 2.0), castle, base=True)
    kit.box("tower_of_homage", (tx, ty, 2.0), (5.0, 5.0, 9.0), castle, base=True)
    for k in range(4):
        for sgn in (-1, 1):
            kit.box("crenel", (tx - 1.9 + k * 1.25, ty + sgn * 2.3, 11.0), (0.6, 0.4, 0.8), castle, base=True)
            kit.box("crenel", (tx + sgn * 2.3, ty - 1.9 + k * 1.25, 11.0), (0.4, 0.6, 0.8), castle, base=True)
    kit.box("castle_wall", (tx + 7.5, ty + 1.0, 0.0), (8.0, 1.0, 3.5), castle, base=True)
    for k in range(3):
        kit.opening("tower_slit", (tx - 1.2 + k * 1.2, ty - 2.45, 5.0 + k * 0.0), 0.5, 1.4, 0.15, M.window_glow,
                    pointed=False)

    # the town at the foot of the Rock
    kit.set_walls(["#F1ECE2", "#EADBC0", "#F2E6CF", "#E3D8C9", "#EBCFB8"])
    for (x, y, w, d, h) in ((-5.0, -8.0, 6, 5, 6.0), (2.0, -8.5, 6, 5, 7.0), (9.0, -8.0, 6, 5, 6.0),
                            (16.0, -8.5, 6, 5, 7.0), (-4.0, -1.0, 6, 5, 9.0), (3.0, -1.5, 6, 5, 8.0),
                            (10.0, -1.0, 6, 5, 10.0), (17.0, -1.5, 6, 5, 8.0), (22.5, -8.0, 5, 5, 6.0)):
        kit.roofed(x, y, w, d, h, roof="hip", roof_h=1.2, roof_mat=M.terracotta)
        for k in range(3):
            kit.box("window", (x - w / 2 + 1.2 + k * 1.8, y - d / 2 - 0.03, h * 0.55), (0.9, 0.08, 1.2),
                    M.window_glow, base=True)
    for (x, y) in ((-10, -13), (-2, -13.5), (6, -13), (14, -13.5), (21, -13)):
        kit.palm(x, y, rnd.uniform(0.85, 1.0))
    lamps(kit, ((-12, -16.5), (0, -16.5), (12, -16.5), (-9, -5)))
    for ang in (-115, -60):   # the Rock's north face is floodlit at night
        a = math.radians(ang)
        kit.floodlight((-12 + math.cos(a) * 26, 14 + math.sin(a) * 26, 4.0), (-14, 12, 13), energy=7000,
                       cone_deg=40)
    traffic(kit, [(-16, 0, "#C9302C", "doubledecker"), (-2, 1, "#F2F0EA"), (10, 0, "#2B2D33"),
                  (20, 1, "#E8C547")])
