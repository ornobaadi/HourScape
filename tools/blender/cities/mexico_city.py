"""Mexico City: the Angel of Independence on its roundabout on Paseo de la
Reforma, jacarandas, Reforma towers behind.

Proportions (from memory of published figures, not verified this session): 1910 victory column, ~45 m including the
6.7 m gilded winged Victory; a stepped quarry-stone base with bronze
statues at the corners, a fluted shaft with rings, a Corinthian capital
and drum under the figure. Scale: 1 unit = 1.5 m (column ~30 units)."""
import math

CITY = {
    "id": "mexico_city",
    "national_of": "MX",
    "title": "Angel of Independence",
    "places": ["mexico-city-mx"],
    "lat": 19.4270,
    "lon": -99.1677,
    "tz_hours": -6,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 19),
}

S = 1 / 1.5


def build(kit):
    M, rnd = kit.M, kit.rnd
    cantera = kit.mat("cantera", "#D8D0C0", 0.8)
    bronze = kit.mat("bronze", "#4A4236", 0.5)
    kit.set_walls(["#B9C8D6", "#D8D2C6", "#A9BCCB", "#E3DCCD", "#C9B79C"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("reforma", (0, 0, 0), (52, 30, 0.07), M.road, base=True)
    kit.lathe("roundabout", [(10.5, 0), (10.5, 0.25)], M.plaza, 32, (0, 0, 0))
    kit.lathe("roundabout_lawn", [(9.0, 0.25), (9.0, 0.35)], M.grass, 32, (0, 0, 0))

    angel(kit, 0, 0, cantera, bronze)

    # Reforma towers and mid-rise blocks behind; jacarandas in bloom
    for x, yy, w, h in [(-18, 19, 6, 26), (-9, 21, 5.5, 18), (9, 20, 6, 30), (18, 18, 5.5, 22), (23, 6, 5, 16),
                        (-22, 6, 5, 14)]:
        kit.building(x, yy, w, w, h, rooftop_tank=0.2, stair_room=0.3)
    jac = [kit.mat("jacaranda", "#9A7FCB"), kit.mat("jacaranda2", "#8C6FC0")]
    for x in range(-22, 23, 5):
        for yy in (-17.5, 15.5):
            if abs(x) < 3:
                continue
            kit.cyl("trunk", (x, yy, 1.1), 0.22, 2.2, M.trunk, segs=6)
            kit.ico("jacaranda", (x, yy, 3.3), rnd.uniform(1.6, 2.0), rnd.choice(jac), squash=0.8)
    for p in [(-12, -14), (12, -14), (-12, 12), (12, 12)]:
        kit.lamp(*p)
    for k in range(4):
        a = math.radians(45 + 90 * k)
        kit.floodlight((math.cos(a) * 9, math.sin(a) * 9, 0.5), (0, 0, 22), energy=8000, cone_deg=30)
    for x, yy, yaw, col in [(-16, -5, 0, "#C93A6B"), (-4, 7, math.pi, "#E8E4DA"), (15, -6, 0, "#C93A6B"),
                            (16, 7, math.pi, "#9E2F23")]:
        kit.vehicle(x, yy, yaw, col, "taxi" if col == "#C93A6B" else "bus" if col == "#9E2F23" else "car",
                    roof="#F4F1EA" if col == "#C93A6B" else None)


def angel(kit, x, y, stone, bronze):
    e = kit.empty("Angel", (x, y, 0))
    # stepped square base with corner statues
    for i, (half, h) in enumerate([(6.0, 0.6), (5.2, 0.6), (4.4, 0.6)]):
        kit.box("step", (0, 0, 0.35 + i * 0.6), (2 * half, 2 * half, h), stone, e, base=True)
    z = 0.35 + 1.8
    kit.box("pedestal", (0, 0, z), (6.2, 6.2, 4.2), stone, e, base=True)
    kit.box("pedestal_cornice", (0, 0, z + 4.2), (6.8, 6.8, 0.5), stone, e, base=True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.box("statue_plinth", (sx * 4.6, sy * 4.6, z), (1.6, 1.6, 1.4), stone, e, base=True)
            kit.cyl("statue", (sx * 4.6, sy * 4.6, z + 2.5), 0.45, 2.2, bronze, 8, e, r2=0.3)
            kit.ico("statue_head", (sx * 4.6, sy * 4.6, z + 3.8), 0.32, bronze, e)
    kit.box("lion", (0, -4.2, z), (2.6, 1.4, 1.3), bronze, e, base=True)
    z += 4.7
    kit.box("drum_base", (0, 0, z), (4.6, 4.6, 1.6), stone, e, base=True)
    z += 1.6
    shaft_h = 22.0
    kit.lathe("shaft", [(1.25, z), (1.15, z + shaft_h)], stone, 16, (0, 0, 0), e)
    for k in range(16):  # flutes
        a = 2 * math.pi * (k + 0.5) / 16
        kit.beam("flute", (math.cos(a) * 1.24, math.sin(a) * 1.24, z), (math.cos(a) * 1.14, math.sin(a) * 1.14, z + shaft_h),
                 0.1, kit.mat("flute_shade", "#C2B9A6", 0.8), e)
    for rz in (z + 4.0, z + 9.5, z + 15.0):
        kit.cyl("ring", (0, 0, rz), 1.45, 0.6, bronze, 16, e)
    z += shaft_h
    kit.cyl("capital", (0, 0, z + 0.6), 1.7, 1.2, kit.M.gold, 12, e, r2=1.2)
    kit.box("abacus", (0, 0, z + 1.2), (3.2, 3.2, 0.4), stone, e, base=True)
    kit.cyl("drum", (0, 0, z + 2.3), 1.0, 1.8, stone, 12, e)
    z += 3.2
    # winged Victory: body, raised arm with laurel, outspread wings
    gold = kit.mat("angel_gold", "#E0B23C", 0.3, "#FFD58A", 1.5, night=True)
    kit.box("globe_base", (0, 0, z), (1.0, 1.0, 0.3), gold, e, base=True)
    kit.cyl("figure", (0, 0, z + 1.9), 0.45, 3.2, gold, 8, e, r2=0.25)
    kit.ico("figure_head", (0, 0, z + 3.8), 0.32, gold, e)
    kit.beam("arm", (0.2, 0, z + 3.2), (0.9, -0.2, z + 4.9), 0.18, gold, e)
    kit.cyl("laurel", (0.95, -0.22, z + 5.1), 0.35, 0.1, gold, 10, e, rot=(math.pi / 2, 0, 0))
    for sx in (-1, 1):
        kit.prism("wing", [(0, 0), (sx * 2.2, 1.6), (sx * 1.9, 0.2), (sx * 0.9, -0.6)], 0.12, gold,
                  parent=kit.empty("wing_holder", (0, 0.25, z + 2.6), (math.pi / 2, 0, 0), e))
