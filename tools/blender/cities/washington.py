"""Washington, D.C.: the United States Capitol on its hill, the cast-iron
dome with the Statue of Freedom, the reflecting pool and the Mall.

Proportions from memory of published figures, not verified this session:
~229 m long; central rotunda dome ~88 m to the top of the statue, a
colonnaded drum (peristyle) and an upper tholos; Senate and House wings
with Corinthian porticos. Scale: 1 unit = 5.2 m (length compressed)."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "washington",
    "title": "United States Capitol",
    "places": ["washington-us", "washington-district-of-columbia-us"],
    "lat": 38.8899,
    "lon": -77.0091,
    "tz_hours": -5,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}

S = 1 / 5.2


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("capitol_white", "#F2EFE8", 0.7)
    shade = kit.mat("capitol_shade", "#DCD7CC", 0.75)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.water(0, -13.0, 26, 4.5)          # Capitol Reflecting Pool
    kit.box("pool_edge", (0, -13.0, 0), (26.6, 5.1, 0.05), M.stone, base=True)
    kit.box("terrace", (0, 6.0, 0), (46, 18, 1.6), shade, base=True)
    for i in range(5):
        kit.box("steps", (0, -3.5 - i * 0.6, 0), (14, 0.6, 1.6 - i * 0.32), white, base=True)
    capitol(kit, 0, 7.0, white, shade)
    for x in range(-24, 25, 4):
        for y in (-8.0, 19.0):
            if abs(x) > 4:
                kit.tree(x, y, 0.9)
    lamps(kit, ((-15, -16.5), (15, -16.5), (-15, -8), (15, -8)))
    for sx in (-1, 1):
        kit.floodlight((sx * 9, -9, 0.6), (0, 7, 20), energy=16000, cone_deg=45)
    traffic(kit, [(-14, 0, "#1E1F22"), (-2, 1, "#E8E4DA"), (12, 0, "#C8322A", "bus")])


def portico(kit, x, y, z, w, h, n, white, parent, depth=2.0):
    kit.box("portico_floor", (x, y - depth / 2, z), (w, depth, 0.3), white, parent, base=True)
    for k in range(n):
        kit.cyl("col", (x - w / 2 + 0.4 + k * (w - 0.8) / (n - 1), y - depth + 0.4, z + 0.3 + h / 2), 0.25, h, white, 10,
                parent)
    kit.box("entab", (x, y - depth / 2, z + 0.3 + h), (w + 0.2, depth + 0.2, 0.7), white, parent, base=True)
    kit.gable("pediment", (x, y - depth / 2, z + 1.0 + h), w + 0.2, depth + 0.2, 1.4, white, parent)


def capitol(kit, x, y, white, shade):
    e = kit.empty("Capitol", (x, y, 1.6))
    L = 229 * S * 0.8
    kit.box("centre", (0, 0, 0), (16, 10, 7.0), white, e, base=True)
    for sx in (-1, 1):
        cx = sx * (L / 2 - 6.5)
        kit.box("connector", (sx * 11.0, 0, 0), (6.0, 8.0, 6.4), white, e, base=True)
        kit.box("wing", (cx, 0, 0), (13.0, 11.0, 6.6), white, e, base=True)
        kit.box("wing_attic", (cx, 0, 6.6), (13.4, 11.4, 0.7), shade, e, base=True)
        portico(kit, cx, -5.5, 0, 9.0, 4.8, 8, white, e)
        for k in range(10):
            kit.box("window", (cx - 5.4 + k * 1.2, -5.55, 1.6), (0.5, 0.08, 1.6), kit.M.window_glow, e, base=True)
    portico(kit, 0, -5.0, 0, 11.0, 5.6, 10, white, e, depth=2.6)
    kit.box("centre_attic", (0, 0, 7.0), (16.4, 10.4, 0.8), shade, e, base=True)
    # the dome: drum with a peristyle of columns, attic, ribbed cast-iron dome, tholos, statue
    zb = 7.8
    kit.cyl("drum_base", (0, 0, zb + 0.6), 6.8, 1.2, white, 32, e)
    kit.cyl("drum", (0, 0, zb + 1.2 + 2.2), 5.6, 4.4, white, 32, e)
    for k in range(36):
        a = 2 * math.pi * k / 36
        kit.cyl("peristyle", (math.cos(a) * 6.3, math.sin(a) * 6.3, zb + 1.2 + 2.0), 0.17, 4.0, white, 6, e)
    kit.cyl("peristyle_entab", (0, 0, zb + 5.6 + 0.35), 6.6, 0.7, white, 32, e)
    kit.cyl("attic", (0, 0, zb + 6.3 + 1.1), 5.2, 2.2, white, 32, e)
    for k in range(18):
        a = 2 * math.pi * k / 18
        kit.box("attic_win", (math.cos(a) * 5.22, math.sin(a) * 5.22, zb + 6.8), (0.6, 0.08, 1.2), kit.M.window_glow, e,
                base=True, rot=(0, 0, a + math.pi / 2))
    zd = zb + 8.5
    prof = [(5.2, zd), (5.0, zd + 1.6), (4.4, zd + 3.2), (3.4, zd + 4.6), (2.0, zd + 5.6), (1.2, zd + 5.9)]
    kit.lathe("dome", prof, white, 32, (0, 0, 0), e)
    for k in range(18):
        a = 2 * math.pi * k / 18
        pts = [(math.cos(a) * (r + 0.05), math.sin(a) * (r + 0.05), z) for r, z in prof]
        for p0, p1 in zip(pts, pts[1:]):
            kit.beam("rib", p0, p1, 0.16, shade, e)
    kit.cyl("tholos", (0, 0, zd + 6.8), 1.1, 1.8, white, 12, e)
    for k in range(10):
        a = 2 * math.pi * k / 10
        kit.cyl("tholos_col", (math.cos(a) * 1.2, math.sin(a) * 1.2, zd + 6.8), 0.08, 1.8, white, 6, e)
    kit.dome("tholos_dome", (0, 0, zd + 7.7), 1.15, white, h=0.8, segs=12, parent=e)
    bronze = kit.mat("freedom_bronze", "#4A4540", 0.5)
    kit.cyl("freedom_base", (0, 0, zd + 8.7), 0.35, 0.4, bronze, 8, e)
    kit.cyl("freedom", (0, 0, zd + 9.5), 0.25, 1.2, bronze, 8, e, r2=0.15)
    kit.ico("freedom_helmet", (0, 0, zd + 10.2), 0.2, bronze, e)
