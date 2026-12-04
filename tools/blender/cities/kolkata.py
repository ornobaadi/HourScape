"""Kolkata: the Victoria Memorial in white Makrana marble behind its
reflecting pools, yellow Ambassador taxis, a blue-and-white tram.

Proportions (from memory of published figures, not verified this session): 103 x 69 m, 56 m to the
top of the dome, crowned by the 4.9 m bronze Angel of Victory; a central
dome on a tall drum, four corner pavilions with small domes, arched
porches on the long sides. Scale: 1 unit = 3.6 m."""
import math

CITY = {
    "id": "kolkata",
    "title": "Victoria Memorial",
    "places": ["kolkata-in"],
    "lat": 22.5448,
    "lon": 88.3426,
    "tz_hours": 5.5,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}

S = 1 / 3.6


def build(kit):
    M, rnd = kit.M, kit.rnd
    marble = kit.mat("makrana", "#F3F0EA", 0.6)
    shade = kit.mat("makrana_shade", "#DCD6CB", 0.7)
    bronze = kit.mat("angel_bronze", "#3A3530", 0.5)
    kit.set_walls(["#E9D9B8", "#D9C29A", "#E2CDB0", "#C9B79C"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("garden_path", (0, -9.5, 0), (6, 16, 0.07), M.plaza, base=True)
    for sx in (-1, 1):
        kit.water(sx * 10.5, -11.0, 12, 6)
        kit.box("pool_edge", (sx * 10.5, -11.0, 0), (12.6, 6.6, 0.05), M.stone, base=True)

    memorial(kit, 0, 4.0, marble, shade, bronze)

    for x, yy in [(-22, -15), (-21, -6), (-22, 4), (-21, 13), (22, -15), (21, -6), (22, 4), (21, 13)]:
        kit.tree(x, yy, rnd.uniform(0.95, 1.2))
    for x in (-17, -4.5, 4.5, 17):
        kit.palm(x, -15.6, 0.8)
    for p in [(-6, -16), (6, -16), (-17, 14), (17, 14)]:
        kit.lamp(*p)
    for sx in (-1, 1):
        kit.floodlight((sx * 9, -8, 0.6), (0, 4, 12), energy=14000, cone_deg=60)

    for x, lane in [(-16, 0), (-4, 1), (13, 1)]:
        kit.vehicle(x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, "#F2C230", "taxi")
    kit.vehicle(4, -21.2, 0, "#3B6FB5", "tram")


def memorial(kit, x, y, marble, shade, bronze):
    e = kit.empty("VictoriaMemorial", (x, y, 0))
    W, D = 103 * S * 0.92, 69 * S * 0.92
    kit.box("terrace", (0, 0, 0), (W + 2.0, D + 2.0, 1.0), shade, e, base=True)
    kit.box("body", (0, 0, 1.0), (W, D * 0.6, 6.2), marble, e, base=True)
    kit.box("cornice", (0, 0, 7.2), (W + 0.4, D * 0.6 + 0.4, 0.4), shade, e, base=True)
    kit.box("balustrade", (0, 0, 7.6), (W, D * 0.6, 0.5), marble, e, base=True)
    # central block forward, with the arched porch
    kit.box("centre", (0, 0, 1.0), (W * 0.36, D, 8.0), marble, e, base=True)
    kit.box("centre_cornice", (0, 0, 9.0), (W * 0.36 + 0.4, D + 0.4, 0.4), shade, e, base=True)
    for fy in (-1, 1):
        f = kit.empty("porch", (0, fy * (D / 2 + 0.02), 1.0), (0, 0, 0 if fy < 0 else math.pi), e)
        for k in (-1, 0, 1):
            kit.opening("porch_arch", (k * 2.4, 0.3, 0.2), 1.8 if k else 2.2, 5.0 if k else 6.0, 0.4, kit.M.window_glow, f,
                        pointed=False)
        kit.gable("pediment", (0, -0.1, 8.4), W * 0.3, 0.6, 1.6, marble, f)
    # windows along the wings
    for fy in (-1, 1):
        for k in range(10):
            wx = -W / 2 + 1.5 + k * (W - 3) / 9
            if abs(wx) < W * 0.2:
                continue
            kit.opening("win", (wx, fy * (D * 0.3 - 0.1), 2.2), 1.0, 2.8, 0.3, kit.M.window_glow, e, pointed=False,
                        rot=(0, 0, 0 if fy < 0 else math.pi))
    # four corner pavilions with small domes
    for sx in (-1, 1):
        for sy in (-1, 1):
            px, py = sx * (W / 2 - 1.8), sy * (D * 0.3 - 1.0)
            kit.box("pavilion", (px, py, 1.0), (4.0, 4.0, 8.4), marble, e, base=True)
            kit.cyl("pav_drum", (px, py, 10.0), 1.5, 1.2, marble, 12, e)
            kit.onion("pav_dome", (px, py, 10.6), 1.6, 2.6, marble, 14, e)
            kit.cyl("pav_finial", (px, py, 13.5), 0.06, 0.6, kit.M.gold, 6, e)
    # central drum, dome, lantern and the Angel of Victory
    kit.cyl("drum_base", (0, 0, 9.4 + 0.9), 5.2, 1.8, marble, 24, e)
    kit.cyl("drum", (0, 0, 11.2 + 1.7), 4.4, 3.4, marble, 24, e)
    for k in range(16):
        a = 2 * math.pi * k / 16
        kit.box("drum_col", (math.cos(a) * 4.45, math.sin(a) * 4.45, 11.2), (0.35, 0.35, 3.4), shade, e, base=True,
                rot=(0, 0, a))
    prof = [(4.5, 14.6), (4.7, 15.6), (4.5, 16.8), (3.8, 18.0), (2.6, 19.0), (1.0, 19.6), (0.6, 19.7)]
    kit.lathe("dome", prof, marble, 28, (0, 0, 0), e)
    kit.cyl("lantern", (0, 0, 20.1), 0.6, 0.9, shade, 10, e)
    kit.cyl("angel_plinth", (0, 0, 20.75), 0.4, 0.4, bronze, 10, e)
    kit.cyl("angel", (0, 0, 21.4), 0.22, 1.0, bronze, 8, e, r2=0.12)
    kit.box("angel_wings", (0, 0, 21.4), (1.0, 0.08, 0.5), bronze, e, base=True, rot=(0, math.radians(15), 0))
    kit.beam("angel_trumpet", (0.1, 0, 21.8), (0.6, -0.2, 22.3), 0.06, bronze, e)
