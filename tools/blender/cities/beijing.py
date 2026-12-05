"""Beijing: the Hall of Prayer for Good Harvests at the Temple of Heaven,
on its three-tier white marble terrace, cypress groves around.

Proportions (from memory of published figures, not verified this session): round hall 38 m tall, 32 m across, three
conical eaves of deep-blue glazed tile, red lacquered columns and walls,
gilded finial; the Qiniandian terrace has three white marble tiers with
balustrades. Scale: 1 unit = 1.75 m (hall ~22 units)."""
import math

CITY = {
    "id": "beijing",
    "national_of": "CN",
    "title": "Temple of Heaven",
    "places": ["beijing-cn"],
    "lat": 39.8822,
    "lon": 116.4066,
    "tz_hours": 8,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    marble = kit.mat("han_marble", "#F1EEE6", 0.7)
    red = kit.mat("lacquer_red", "#A8251E", 0.6)
    blue = kit.mat("glazed_blue", "#2B4C8F", 0.35)
    teal = kit.mat("eave_paint", "#2E7C72", 0.6)
    gold = M.gold
    kit.set_walls(["#B8412D", "#C9573F"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("court", (0, 0, 0), (40, 32, 0.06), kit.mat("court_paving", "#CFC7B8"), base=True)
    # the raised walkway (Danbi Bridge) running south
    kit.box("walkway", (0, -12.5, 0), (6, 10, 0.6), marble, base=True)

    hall(kit, 0, 1.5, marble, red, blue, teal, gold)

    # enclosure wall: red with blue tile coping, gate on the south side
    for (cx, cy, w, d) in [(0, 18.5, 40, 1.2), (-20, 0, 1.2, 38), (20, 0, 1.2, 38)]:
        kit.box("wall", (cx, cy, 0), (w, d, 3.2), red, base=True)
        kit.box("wall_cap", (cx, cy, 3.2), (w + 0.4, d + 0.6, 0.5), blue, base=True)
    for sx in (-1, 1):
        kit.box("wall", (sx * 11.5, -17.5, 0), (17, 1.2, 3.2), red, base=True)
        kit.box("wall_cap", (sx * 11.5, -17.5, 3.2), (17.4, 1.8, 0.5), blue, base=True)
    # cypress groves
    for _ in range(18):
        x = rnd.choice([-1, 1]) * rnd.uniform(21.5, 25)
        kit.conifer(x, rnd.uniform(-16, 22), rnd.uniform(0.9, 1.2))
    for x in range(-18, 19, 4):
        kit.conifer(x, 22.5, 1.0)
    for p in [(-14, -15), (14, -15), (-14, 14), (14, 14)]:
        kit.lamp(*p)
    for sx in (-1, 1):
        kit.floodlight((sx * 10, -12, 0.8), (0, 1.5, 12), energy=13000, cone_deg=55)
    kit.vehicle(-12, -21.2, 0, "#E9C13A", "taxi")
    kit.vehicle(6, -23.8, math.pi, "#2B3550", "car")


def hall(kit, x, y, marble, red, blue, teal, gold):
    e = kit.empty("Qiniandian", (x, y, 0))
    # three marble terraces with balustrade posts
    z = 0.0
    for r, h in [(14.5, 1.3), (12.2, 1.3), (10.0, 1.3)]:
        kit.cyl("terrace", (0, 0, z + h / 2), r, h, marble, 40, e)
        n = int(2 * math.pi * r / 1.1)
        for k in range(n):
            a = 2 * math.pi * k / n
            kit.box("baluster", (math.cos(a) * (r - 0.2), math.sin(a) * (r - 0.2), z + h), (0.22, 0.22, 0.55), marble, e,
                    base=True)
        z += h
    # hall body: red drum, three blue conical eaves with painted bands
    tiers = [  # (wall radius, wall height, eave radius, eave rise)
        (7.6, 4.6, 9.4, 2.0),
        (6.1, 2.6, 7.7, 1.9),
        (4.6, 2.4, 6.2, 4.6),
    ]
    for i, (wr, wh, er, rise) in enumerate(tiers):
        kit.cyl("wall", (0, 0, z + wh / 2), wr, wh, red, 24, e)
        if i == 0:
            for k in range(24):  # lattice doors between the columns
                a = 2 * math.pi * (k + 0.5) / 24
                kit.box("door", (math.cos(a) * (wr + 0.02), math.sin(a) * (wr + 0.02), z + 0.3), (0.9, 0.1, wh - 1.2),
                        kit.M.window_glow, e, base=True, rot=(0, 0, a + math.pi / 2))
        kit.cyl("bracket_band", (0, 0, z + wh + 0.3), wr + 0.25, 0.6, teal, 24, e)
        zt = z + wh + 0.6
        if i < 2:
            kit.lathe("eave", [(er, zt), (er * 0.98, zt + 0.25), (wr * 0.92, zt + rise)], blue, 24, (0, 0, 0), e)
        else:
            kit.lathe("roof", [(er, zt), (er * 0.98, zt + 0.25), (er * 0.55, zt + rise * 0.55), (0.6, zt + rise)], blue,
                      24, (0, 0, 0), e)
        z = zt + rise - (0.0 if i == 2 else 0.6)
    kit.ico("finial", (0, 0, z + 0.6), 0.75, gold, e)
    kit.cyl("finial_neck", (0, 0, z + 0.2), 0.35, 0.6, gold, 10, e)
