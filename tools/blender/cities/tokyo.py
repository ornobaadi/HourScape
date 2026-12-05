"""Tokyo: Tokyo Tower rising behind Zojoji's vermilion gate, cherry trees,
FootTown at the tower's feet.

Proportions (Tokyo Tower / Wikipedia): 333 m lattice tower painted
international orange and white; two-storey Main Deck at 150 m, Top Deck at
249.6 m; four-storey FootTown building between the legs.
Scale: 1 unit = 5.55 m (tower 60 units)."""
import math

CITY = {
    "id": "tokyo",
    "national_of": "JP",
    "title": "Tokyo Tower",
    "places": ["tokyo-jp"],
    "lat": 35.6586,
    "lon": 139.7454,
    "tz_hours": 9,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 22),
}

S = 1 / 5.55
ORANGE, WHITE = "#E8501E", "#F1EFEA"
# (z m, half-width m): tapering truss
PROFILE = [(0, 44), (25, 34), (55, 25), (100, 17), (150, 11.5), (200, 7.5), (250, 4.2)]
# paint bands (start height m, colour): orange body with white bands
BANDS = [(0, 0), (40, 1), (52, 0), (98, 1), (110, 0), (150, 1), (160, 0), (178, 1), (190, 0), (208, 1),
         (220, 0), (236, 1), (248, 0), (262, 1), (274, 0), (288, 1), (300, 0), (314, 1), (324, 0)]


def build(kit):
    M, rnd = kit.M, kit.rnd
    orange = kit.mat("tt_orange", ORANGE, 0.55, "#FF9A50", 1.2, night=True)
    white = kit.mat("tt_white", WHITE, 0.55, "#FFE8C8", 1.0, night=True)
    paint = [orange, white]
    kit.set_walls(["#E9E6DF", "#D6D9DE", "#C9CDD3", "#EFE8DA", "#BFC7CF", "#DCD2C4"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("ground", (0, 2, 0), (40, 30, 0.06), M.plaza, base=True)

    tower(kit, 2.0, 5.0, paint)

    # Zojoji Sangedatsumon: vermilion two-storey gate in front-left
    sanmon(kit, -10.5, -10.0)

    # city blocks
    for row_y, hs in [(19.0, (10, 20))]:
        kit.building_row(-25.5, 25.8, row_y, 8.0, hs, rooftop_tank=0, stair_room=0.3)
    y = -16.0
    while y < 13:
        d = min(rnd.uniform(5, 7), 14 - y)
        kit.building(23.0, y + d / 2, 5.5, d - 0.5, rnd.uniform(7, 16), rooftop_tank=0, stair_room=0.4)
        y += d
    kit.building(-22.5, 8.5, 6, 9, 11, rooftop_tank=0, stair_room=0.4)

    # cherry blossom and pines
    blossom = [kit.mat("sakura", "#F3B7C8"), kit.mat("sakura2", "#EFA2B8")]
    for x, yy in [(-20, -13), (-17, -3), (-4, -14), (-1, -10), (12, -13), (16, -8), (-19, 2)]:
        kit.cyl("trunk", (x, yy, 1.1), 0.22, 2.2, M.trunk, segs=6)
        kit.ico("blossom", (x, yy, 3.3), rnd.uniform(1.6, 2.0), rnd.choice(blossom), squash=0.85)
    for p in [(-14, -17), (14, -17), (-14, 13), (14, 13)]:
        kit.lamp(*p)
    for sx in (-1, 1):
        kit.floodlight((2 + sx * 9, -6, 0.8), (2, 5, 30), energy=9000, cone_deg=35)

    for x, lane, col in [(-15, 0, "#2B3550"), (-4, 1, "#F2F0EA"), (8, 0, "#2B3550"), (18, 1, "#D9D3C4")]:
        kit.vehicle(x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, col, "taxi" if col == "#2B3550" else "car",
                    top="#F2C230" if col == "#2B3550" else None)


def hw(z):
    for (z0, w0), (z1, w1) in zip(PROFILE, PROFILE[1:]):
        if z0 <= z <= z1:
            return (w0 + (w1 - w0) * (z - z0) / (z1 - z0)) * S
    return PROFILE[-1][1] * S


def band(z):
    c = 0
    for start, colour in BANDS:
        if z >= start:
            c = colour
    return c


def tower(kit, x, y, paint):
    t = 0.3
    levels = [0, 25, 55, 80, 100, 125, 150, 175, 200, 225, 250]
    for k in range(len(levels) - 1):
        z0, z1 = levels[k], levels[k + 1]
        w0, w1 = hw(z0), hw(z1)
        m = paint[band((z0 + z1) / 2)]
        c0 = [(x - w0, y - w0), (x + w0, y - w0), (x + w0, y + w0), (x - w0, y + w0)]
        c1 = [(x - w1, y - w1), (x + w1, y - w1), (x + w1, y + w1), (x - w1, y + w1)]
        for i in range(4):
            j = (i + 1) % 4
            kit.beam("post", (*c0[i], z0 * S), (*c1[i], z1 * S), t * 1.6, m)
            kit.beam("brace", (*c0[i], z0 * S), (*c1[j], z1 * S), t * 0.6, m)
            kit.beam("brace", (*c0[j], z0 * S), (*c1[i], z1 * S), t * 0.6, m)
            kit.beam("ring", (*c1[i], z1 * S), (*c1[j], z1 * S), t, m)
        # inner core reads solid at widget size
        if z0 >= 55:
            kit.prism("core", [(x - w0 * 0.45, y - w0 * 0.45), (x + w0 * 0.45, y - w0 * 0.45),
                               (x + w0 * 0.45, y + w0 * 0.45), (x - w0 * 0.45, y + w0 * 0.45)],
                      (z1 - z0) * S, m, z=z0 * S, top_scale=w1 / w0)
    # legs end in arches between them, FootTown sits inside
    for rot, pos in [((0, 0, 0), (x, y - hw(10), 0)), ((0, 0, math.pi / 2), (x + hw(10), y, 0))]:
        kit.arch("leg_arch", pos, 2 * hw(10) - 3.2, 0.3, 0.3, paint[0], rot=rot, segs=12)
    kit.box("foottown", (x, y, 0), (2 * hw(20) - 1.0, 2 * hw(20) - 1.0, 3.6), kit.M.buildings[0], base=True)
    # Main Deck (two storeys) and Top Deck
    z = 145 * S
    kit.box("main_deck", (x, y, z), (2 * hw(150) + 1.6, 2 * hw(150) + 1.6, 1.9), paint[1], base=True)
    kit.box("main_deck_glass", (x, y, z + 0.25), (2 * hw(150) + 1.7, 2 * hw(150) + 1.7, 1.2), kit.M.window_glow, base=True)
    z = 248 * S
    kit.box("top_deck", (x, y, z), (2 * hw(250) + 0.9, 2 * hw(250) + 0.9, 1.0), paint[1], base=True)
    kit.box("top_deck_glass", (x, y, z + 0.2), (2 * hw(250) + 1.0, 2 * hw(250) + 1.0, 0.55), kit.M.window_glow, base=True)
    # antenna mast with bands
    zs = list(range(250, 334, 8))
    for z0, z1 in zip(zs, zs[1:] + [333]):
        r = 0.55 - (z0 - 250) / 83 * 0.4
        kit.cyl("mast", (x, y, (z0 + z1) / 2 * S), r, (z1 - z0) * S, paint[band((z0 + z1) / 2)], 8)


def sanmon(kit, x, y):
    """Two-storey vermilion temple gate with dark tiled hip roofs."""
    red = kit.mat("vermilion", "#C8361F", 0.7)
    tile = kit.mat("temple_tile", "#4A4E56", 0.7)
    e = kit.empty("sanmon", (x, y, 0))
    kit.box("base", (0, 0, 0), (11, 6, 0.5), kit.M.stone, e, base=True)
    for px in (-4.5, -1.5, 1.5, 4.5):
        for py in (-2.0, 2.0):
            kit.cyl("pillar", (px, py, 0.5 + 2.4), 0.3, 4.8, red, 10, e)
    kit.box("beam1", (0, 0, 5.2), (10.0, 4.8, 0.6), red, e, base=True)
    kit.prism("roof1", [(-6.6, -3.8), (6.6, -3.8), (6.6, 3.8), (-6.6, 3.8)], 1.1, tile, z=5.8, parent=e, top_scale=0.7)
    kit.box("upper", (0, 0, 6.9), (8.2, 4.0, 2.4), red, e, base=True)
    kit.box("upper_rail", (0, 0, 6.9), (9.0, 4.8, 0.4), red, e, base=True)
    kit.prism("roof2", [(-6.2, -3.6), (6.2, -3.6), (6.2, 3.6), (-6.2, 3.6)], 2.2, tile, z=9.3, parent=e, top_scale=0.3)
    kit.box("ridge", (0, 0, 11.4), (3.8, 0.4, 0.35), tile, e, base=True)
