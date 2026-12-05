"""Berlin: Brandenburg Gate on Pariser Platz, the Fernsehturm behind,
yellow tram, linden trees.

Gate proportions (visitBerlin, Structurae): 62.5 m wide, 11 m deep,
20.3 m to the top of the attic, ~26 m to the top of the quadriga.
Two rows of six Doric columns (13.5 m tall, 1.73 m across) form five
passages: the middle one 5.65 m, the others 3.80 m.
Gate scale: 1 unit = 1.7 m. The TV tower (368 m) is stylised to 52 units."""
import math

CITY = {
    "id": "berlin",
    "national_of": "DE",
    "title": "Brandenburg Gate",
    "places": ["berlin-de"],
    "lat": 52.5163,
    "lon": 13.3777,
    "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (2.0, 0, 18),
}

S = 1 / 1.7


def build(kit):
    M, rnd = kit.M, kit.rnd
    sand = kit.mat("elbe_sandstone", "#E2D5B8", 0.85)
    sand_dark = kit.mat("elbe_sandstone_shade", "#C9BA98", 0.85)
    copper = M.verdigris
    kit.set_walls(["#E8DCC4", "#D7C3A3", "#EEE7DA", "#C9B79C", "#E2D2C0"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("pariser_platz", (0, -6, 0), (44, 24, 0.07), M.plaza, base=True)

    gate(kit, 0, 0, sand, sand_dark, copper)
    tv_tower(kit, -15.5, 15.5)

    # Pariser Platz / Unter den Linden blocks
    y = 8.0
    for x0, x1 in [(-9.0, 26)]:
        kit.building_row(x0, x1, 17.0, 9.0, (8, 12), rooftop_tank=0, stair_room=0.2)
    y = -16.0
    while y < 6:
        d = min(rnd.uniform(5.5, 7.5), 6.5 - y)
        kit.roofed(-22.8, y + d / 2, 5.4, d - 0.4, rnd.uniform(6.5, 8.5), "mansard", roof_h=1.8)
        kit.roofed(22.8, y + d / 2, 5.4, d - 0.4, rnd.uniform(6.5, 8.5), "mansard", roof_h=1.8)
        y += d

    for x in (-17, -13.5, 13.5, 17):
        for yy in (-15, -11, -7):
            kit.tree(x, yy, 0.8)
    for p in [(-12, -17), (12, -17), (-12, 6), (12, 6)]:
        kit.lamp(*p)
    kit.floodlight((6, -12, 0.8), (0, 0, 8), energy=12000, cone_deg=55)
    kit.floodlight((-6, -12, 0.8), (0, 0, 8), energy=12000, cone_deg=55)

    kit.vehicle(-8, -21.2, 0, "#F2C200", "tram")
    kit.vehicle(10, -23.8, math.pi, "#E8E4DA", "car")
    kit.vehicle(19, -21.2, 0, "#3B4A5E", "car")


def gate(kit, x, y, stone, shade, copper):
    e = kit.empty("BrandenburgGate", (x, y, 0))
    col_h, col_r = 13.5 * S, 1.73 * S / 2
    depth = 11 * S
    mid, side = 5.65 * S, 3.80 * S
    # column centres along X (six per row)
    c1 = mid / 2 + col_r
    c2 = c1 + 2 * col_r + side
    c3 = c2 + 2 * col_r + side
    xs = [-c3, -c2, -c1, c1, c2, c3]
    half = c3 + col_r + 0.3
    kit.box("stylobate", (0, 0, 0), (2 * half + 0.8, depth + 0.8, 0.5), shade, e, base=True)
    for cx in xs:
        # passage walls between the front and back columns
        kit.box("wall", (cx, 0, 0.5), (col_r * 1.6, depth - 2 * col_r, col_h), stone, e, base=True)
        for cy in (-depth / 2 + col_r, depth / 2 - col_r):
            kit.cyl("column", (cx, cy, 0.5 + col_h / 2), col_r, col_h, stone, 12, e, r2=col_r * 0.86)
            kit.box("capital", (cx, cy, 0.5 + col_h), (col_r * 2.3, col_r * 2.3, 0.35), stone, e, base=True)
    z = 0.5 + col_h + 0.35
    # entablature: architrave, triglyph frieze, cornice
    kit.box("architrave", (0, 0, z), (2 * half, depth, 1.1), stone, e, base=True)
    kit.box("frieze", (0, 0, z + 1.1), (2 * half, depth, 1.0), shade, e, base=True)
    for i in range(int(2 * half / 0.9)):
        tx = -half + 0.45 + i * 0.9
        kit.box("triglyph", (tx, -depth / 2 - 0.05, z + 1.15), (0.35, 0.12, 0.9), stone, e, base=True)
    kit.box("cornice", (0, 0, z + 2.1), (2 * half + 0.6, depth + 0.6, 0.4), stone, e, base=True)
    # stepped attic with relief panel
    a = z + 2.5
    kit.box("attic_low", (0, 0, a), (2 * half, depth - 0.6, 0.9), stone, e, base=True)
    kit.box("attic", (0, 0, a + 0.9), (2 * c1 + 4.2, depth - 1.4, 1.4), stone, e, base=True)
    kit.box("relief", (0, -(depth - 1.4) / 2 - 0.05, a + 1.05), (2 * c1 + 2.6, 0.12, 1.0), shade, e, base=True)
    kit.box("attic_step", (0, 0, a + 2.3), (2 * c1 + 2.2, depth - 2.6, 0.6), stone, e, base=True)
    quadriga(kit, e, a + 2.9, copper)

    # flanking guardhouse wings, each a small Doric temple front
    for sx in (-1, 1):
        wx = sx * (half + 4.6)
        kit.box("wing", (wx, 0.6, 0), (8.0, depth - 1.0, 6.2), stone, e, base=True)
        kit.box("wing_cornice", (wx, 0.6, 6.2), (8.4, depth - 0.6, 0.4), shade, e, base=True)
        kit.gable("wing_pediment", (wx, 0.6, 6.6), depth - 0.6, 8.4, 1.4, stone, e, rot=(0, 0, math.pi / 2))
        for k in range(4):
            px = wx - 2.7 + k * 1.8
            kit.cyl("wing_col", (px, -depth / 2 - 0.2, 3.1), 0.38, 6.2, stone, 10, e)


def quadriga(kit, parent, z, mat):
    """Victoria in a chariot drawn by four horses, facing the city (-Y)."""
    q = kit.empty("quadriga", (0, 0, z), parent=parent)
    kit.box("plinth", (0, 0, 0), (4.2, 3.0, 0.5), mat, q, base=True)
    for i, hx in enumerate((-1.35, -0.45, 0.45, 1.35)):
        splay = (hx / 1.35) * 0.18
        h = kit.empty("horse", (hx, -0.4, 0.5), (0, 0, splay), q)
        kit.box("body", (0, -0.3, 0.95), (0.42, 1.5, 0.6), mat, h, base=True)
        kit.box("neck", (0, -1.05, 1.35), (0.3, 0.45, 0.75), mat, h, base=True, rot=(math.radians(-25), 0, 0))
        kit.box("head", (0, -1.4, 1.95), (0.26, 0.55, 0.28), mat, h, base=True, rot=(math.radians(-35), 0, 0))
        for lx in (-0.13, 0.13):
            for ly in (-0.85, 0.3):
                kit.box("leg", (lx, ly, 0), (0.12, 0.12, 0.98), mat, h, base=True)
        if i in (1, 2):  # the inner pair rears slightly
            h.rotation_euler = (math.radians(8), 0, splay)
    kit.box("chariot", (0, 1.0, 0.5), (1.6, 0.9, 0.9), mat, q, base=True)
    kit.cyl("victoria", (0, 1.05, 1.4 + 0.9), 0.32, 1.8, mat, 8, q, r2=0.2)
    kit.ico("victoria_head", (0, 1.05, 3.35), 0.24, mat, q)
    for sx in (-1, 1):
        kit.box("wing", (sx * 0.45, 1.2, 2.9), (0.6, 0.12, 1.1), mat, q, base=True, rot=(0, sx * math.radians(-25), 0))
    kit.beam("staff", (0.35, 0.9, z + 1.6), (0.55, 0.7, z + 4.6), 0.07, mat)
    kit.cyl("wreath", (0.55, 0.7, 4.8 + z), 0.3, 0.08, mat, 12, rot=(math.pi / 2, 0, 0))
    kit.box("cross", (0.55, 0.68, 4.0 + z), (0.12, 0.08, 0.5), mat, base=True)


def tv_tower(kit, x, y):
    """Fernsehturm: tapering concrete shaft, the steel sphere at ~56% height,
    red-and-white antenna."""
    concrete = kit.mat("tv_concrete", "#DADAD4", 0.8)
    sphere = kit.mat("tv_sphere", "#BFC6CF", 0.35)
    red = kit.mat("tv_red", "#C8322A", 0.6)
    kit.lathe("tv_shaft", [(2.6, 0), (2.1, 6), (1.55, 16), (1.15, 27), (1.05, 32)], concrete, 16, (x, y, 0))
    zc, r = 31.0, 3.1
    prof = [(math.cos(math.radians(a)) * r, zc + math.sin(math.radians(a)) * r) for a in range(-90, 91, 15)]
    prof[0], prof[-1] = (0, zc - r), (0, zc + r)
    kit.lathe("tv_sphere", prof, sphere, 20, (x, y, 0))
    kit.lathe("tv_ring", [(r + 0.05, zc - 0.25), (r + 0.05, zc + 0.25)], kit.M.landmark_glow, 20, (x, y, 0))
    kit.lathe("tv_upper", [(0.9, zc + r - 0.2), (0.75, zc + r + 4.5)], concrete, 12, (x, y, 0))
    z = zc + r + 4.5
    for i in range(6):
        kit.cyl("antenna", (x, y, z + 1.0 + i * 2.0), 0.4 - i * 0.04, 2.0, red if i % 2 == 0 else concrete, 8)
    kit.ico("beacon", (x, y, z + 12.2), 0.2, kit.M.bulb)
