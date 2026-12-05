"""Istanbul: Hagia Sophia (Ayasofya) in Sultanahmet, red tram, Ottoman
wooden houses.

Proportions (from memory of published figures, not verified this session): ~82 x 73 m; main dome 31 m across with
its crown 55.6 m above the floor, ringed by 40 windows, carried by
massive buttresses N and S and by semi-domes E and W; four minarets
(~60 m), the two on the east side thicker. Walls in ochre-pink plaster,
domes in lead. Scale: 1 unit = 3 m."""
import math

CITY = {
    "id": "istanbul",
    "national_of": "TR",
    "title": "Hagia Sophia",
    "places": ["istanbul-tr"],
    "lat": 41.0086,
    "lon": 28.9802,
    "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}

S = 1 / 3


def build(kit):
    M, rnd = kit.M, kit.rnd
    pink = kit.mat("ayasofya_plaster", "#D89A7C", 0.85)
    pink_dark = kit.mat("ayasofya_shade", "#BE7F62", 0.85)
    lead = kit.mat("lead", "#7D8794", 0.55)
    stone = kit.mat("minaret_stone", "#E8E1D3", 0.8)
    kit.set_walls(["#E7C9A6", "#D9B48C", "#C78E6A", "#E9D8BC", "#B8C9C4"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("square", (0, -2, 0), (44, 30, 0.06), M.plaza, base=True)

    hagia_sophia(kit, 1.0, 1.0, pink, pink_dark, lead, stone)

    # Ottoman wooden houses (painted, bay windows, red tile roofs)
    tiles = M.terracotta
    y = -15.0
    while y < 17:
        d = min(rnd.uniform(4.5, 6.0), 18 - y)
        kit.roofed(-22.8, y + d / 2, 5.2, d - 0.3, rnd.uniform(5.5, 8.0), "hip", roof_h=1.6, roof_mat=tiles)
        y += d
    for x in (-15, -9):
        kit.roofed(x, 20.5, 5.5, 7, rnd.uniform(6, 8), "hip", roof_h=1.6, roof_mat=tiles)
    for x, yy in [(22, -14), (22, -8), (21.5, 9), (22, 15), (18, 20)]:
        kit.conifer(x, yy, 1.1)
    for x in (-14, -8, 8, 14):
        kit.tree(x, -15.5, 0.8)
    for p in [(-17, -17), (17, -17), (-17, 13), (17, 13)]:
        kit.lamp(*p)
    for sx in (-1, 1):
        kit.floodlight((1 + sx * 12, -13, 0.8), (1, 1, 14), energy=14000, cone_deg=55)

    kit.vehicle(-6, -21.2, 0, "#D33A2C", "tram")
    kit.vehicle(13, -23.8, math.pi, "#F2C230", "taxi")
    kit.vehicle(-19, -23.8, math.pi, "#E8E4DA", "car")


def hagia_sophia(kit, x, y, pink, shade, lead, stone):
    e = kit.empty("HagiaSophia", (x, y, 0))
    W, D = 76 * S, 68 * S
    kit.box("base_block", (0, 0, 0), (W * 0.82, D * 0.86, 22 * S), pink, e, base=True)
    kit.box("cornice", (0, 0, 22 * S), (W * 0.84, D * 0.88, 0.35), shade, e, base=True)
    for row in range(2):
        for k in range(9):
            wx = -W * 0.36 + k * W * 0.09
            kit.opening("win", (wx, -D * 0.43 + 0.25, 1.4 + row * 3.0), 1.0, 2.0, 0.35, kit.M.window_glow, e,
                        pointed=False)
    # the square core that carries the dome, with its N/S buttress towers
    core = 34 * S
    zc = 40 * S
    kit.box("core", (0, 0, 0), (core, core, zc), pink, e, base=True)
    for sy in (-1, 1):
        for sx in (-1, 1):
            kit.box("buttress", (sx * core * 0.38, sy * (core / 2 + 1.0), 0), (3.2, 2.6, zc - 1.2), shade, e, base=True)
    # semi-domes east and west, smaller exedra domes beyond them
    r = 15.5 * S
    for sx in (-1, 1):
        kit.box("tympanum", (sx * (core / 2 - 0.2), 0, zc - 3.5), (0.6, core * 0.9, 3.5), pink, e, base=True)
        kit.shell("semidome", (sx * core / 2, 0, zc - 3.8), r, lead, cut=0.0, part=0.5, parent=e,
                  rot=(0, 0, math.pi / 2 if sx > 0 else -math.pi / 2), segs=14, rings=6)
        for sy in (-1, 1):
            kit.dome("exedra", (sx * (core / 2 + 4.2), sy * 3.4, 22 * S + 0.3), 2.4, lead, h=1.6, segs=12, parent=e)
    # drum with the ring of 40 windows, then the shallow main dome
    kit.cyl("drum", (0, 0, zc + 0.8), r + 0.3, 1.6, pink, 40, e)
    kit.lathe("drum_windows", [(r + 0.34, zc + 0.35), (r + 0.34, zc + 1.25)], kit.M.window_glow, 40, (0, 0, 0), e,
              caps=False)
    for k in range(40):
        a = 2 * math.pi * k / 40
        kit.box("rib", (math.cos(a) * (r + 0.35), math.sin(a) * (r + 0.35), zc), (0.35, 0.35, 1.6), pink, e, base=True,
                rot=(0, 0, a))
    kit.dome("main_dome", (0, 0, zc + 1.6), r + 0.2, lead, h=(55.6 - 40) * S * 0.95, segs=32, parent=e, steps=7)
    kit.cyl("crescent_pole", (0, 0, zc + 1.6 + 5.0 + 0.6), 0.08, 1.2, kit.M.gold, 6, e)
    # four minarets: thick brick ones on the east, slender stone ones on the west
    for sx, sy, rr in [(1, 1, 0.95), (1, -1, 0.95), (-1, 1, 0.7), (-1, -1, 0.7)]:
        mx, my = sx * W * 0.47, sy * D * 0.47
        mat = pink if rr > 0.8 else stone
        h = 58 * S
        kit.cyl("minaret", (mx, my, h / 2), rr, h, mat, 12, e)
        for bz in (h * 0.62, h * 0.82):
            kit.cyl("serefe", (mx, my, bz), rr + 0.45, 0.35, stone, 12, e)
        kit.cyl("cap", (mx, my, h + 1.6), rr + 0.1, 3.2, lead, 12, e, r2=0.04)
