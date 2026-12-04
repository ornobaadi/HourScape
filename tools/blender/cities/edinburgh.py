"""Edinburgh: the Castle on Castle Rock above Princes Street Gardens, the
Scott Monument's Gothic spire in front.

Proportions from memory of published figures, not verified this session:
the castle sits ~130 m up on a volcanic plug with sheer cliffs on three
sides; the Half Moon Battery's curved wall, the Palace, the Great Hall and
barracks crown it. Scott Monument ~61 m, a Gothic spire of dark sandstone.
Heights compressed to fit the tile."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "edinburgh",
    "title": "Edinburgh Castle",
    "places": ["edinburgh-gb"],
    "lat": 55.9486,
    "lon": -3.1999,
    "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 19),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    rock = kit.mat("basalt_rock", "#5E5C58", 0.95)
    rock2 = kit.mat("basalt_rock2", "#4C4A47", 0.95)
    stone = kit.mat("castle_stone", "#9C9384", 0.9)
    stone2 = kit.mat("castle_stone2", "#B2A894", 0.9)
    slate = kit.mat("scots_slate", "#3E4248", 0.6)
    dark_sand = kit.mat("binny_sandstone", "#4E4840", 0.9)
    kit.set_walls(["#B9AE9C", "#A89C88", "#C9BFAE"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)                 # Princes Street
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("gardens", (0, -9.5, 0), (52, 15, 0.08), M.grass, base=True)
    # Castle Rock: steep crags rising to a plateau
    pts = [(-20, -1), (-6, -4), (12, -3), (22, 2), (21, 16), (6, 22), (-14, 21), (-22, 10)]
    kit.prism("rock_low", pts, 6.0, rock, top_scale=0.9)
    kit.prism("rock_mid", [(x * 0.88 + 1.0, y * 0.88 + 2.0) for x, y in pts], 4.0, rock2, z=6.0, top_scale=0.92)
    for k in range(16):
        a = 2 * math.pi * k / 16
        kit.ico("crag", (1 + math.cos(a) * 18, 9 + math.sin(a) * 11, rnd.uniform(2, 7)), rnd.uniform(2.2, 3.2),
                rnd.choice([rock, rock2]), squash=1.3)
    for _ in range(10):
        kit.conifer(rnd.uniform(-22, 22), rnd.uniform(-6, -2.5), rnd.uniform(0.8, 1.1))
    castle(kit, 2.0, 9.5, 10.0, stone, stone2, slate)
    wash(kit, (2.0, 9.5, 10.0), 11.0, 16.0)
    scott_monument(kit, 15.0, -11.0, dark_sand)
    for x in (-18, -12, -6, 4):
        kit.tree(x, -14.0, 0.85)
    lamps(kit, ((-14, -16.8), (2, -16.8), (20, -16.8)))
    kit.floodlight((0, -6, 0.6), (2, 9.5, 14), energy=18000, cone_deg=50)
    kit.floodlight((10, -16, 0.6), (15, -11, 12), energy=8000, cone_deg=40)
    traffic(kit, [(-15, 0, "#8E1E22", "doubledecker"), (-1, 1, "#1E1F22", "taxi"), (10, 0, "#E8E4DA", "tram")])


def castle(kit, x, y, z, stone, stone2, slate):
    e = kit.empty("Castle", (x, y, z))
    # curtain wall following the rock edge
    wall = [(-17, -5), (-4, -8), (10, -7), (18, -2), (17, 9), (5, 11), (-12, 10), (-18, 4)]
    for a, b in zip(wall, wall[1:] + wall[:1]):
        kit.beam("curtain", (a[0], a[1], 1.2), (b[0], b[1], 1.2), 0.9, stone, e, d=2.4)
    # Half Moon Battery: the curved wall facing the city, with the Argyle Tower behind
    kit.lathe("half_moon", [(4.6, 0), (4.4, 5.0), (4.6, 5.2)], stone, 20, (10.0, -4.0, 0), e)
    kit.box("argyle_tower", (9.0, -1.0, 0), (3.4, 3.4, 8.5), stone2, e, base=True)
    kit.prism("argyle_roof", [(7.3, -2.7), (10.7, -2.7), (10.7, 0.7), (7.3, 0.7)], 1.6, slate, z=8.5, parent=e,
              top_scale=0.3)
    # Royal Palace with its tower and the Great Hall on Crown Square
    kit.box("palace", (13.0, 3.0, 0), (6.0, 9.0, 8.0), stone2, e, base=True)
    kit.gable("palace_roof", (13.0, 3.0, 8.0), 9.0, 6.4, 2.6, slate, e, rot=(0, 0, math.pi / 2))
    kit.box("palace_tower", (15.5, -1.4, 0), (2.4, 2.4, 11.0), stone2, e, base=True)
    kit.prism("palace_tower_cap", [(14.2, -2.7), (16.8, -2.7), (16.8, -0.1), (14.2, -0.1)], 2.2, slate, z=11.0, parent=e,
              top_scale=0.2)
    kit.box("great_hall", (6.5, 7.0, 0), (11.0, 4.5, 6.5), stone, e, base=True)
    kit.gable("great_hall_roof", (6.5, 7.0, 6.5), 11.0, 4.9, 2.4, slate, e)
    # barracks blocks stepping down to the west, St Margaret's Chapel
    for k, (bx, bw, bh) in enumerate([(-4.0, 9, 7.5), (-12.0, 7, 6.0)]):
        kit.box("barracks", (bx, 2.5, 0), (bw, 6.5, bh), stone2, e, base=True)
        kit.gable("barracks_roof", (bx, 2.5, bh), bw, 6.9, 1.8, slate, e)
        for i in range(int(bw / 1.3)):
            for j in range(int(bh / 2.0)):
                kit.box("bwin", (bx - bw / 2 + 0.7 + i * 1.3, -0.82, 0.8 + j * 2.0), (0.5, 0.08, 0.9), kit.M.window_glow, e,
                        base=True)
    kit.box("st_margaret", (0.5, 7.5, 0), (3.0, 2.0, 3.0), stone, e, base=True)
    kit.gable("st_margaret_roof", (0.5, 7.5, 3.0), 3.0, 2.2, 1.0, slate, e)
    # the gatehouse and esplanade to the west
    kit.box("gatehouse", (-16.0, -2.0, 0), (5.0, 4.0, 7.0), stone2, e, base=True)
    for k in range(6):
        kit.box("crenel", (-18.2 + k * 0.9, -4.05, 7.0), (0.45, 0.4, 0.6), stone2, e, base=True)
    kit.opening("gate", (-16.0, -4.0 + 0.3, 0), 1.6, 2.8, 0.4, kit.M.dark, e, pointed=False)
    kit.cyl("flagpole", (13.0, 3.0, 13.0), 0.06, 4.0, kit.M.iron, 6, e)


def scott_monument(kit, x, y, mat):
    """Victorian Gothic spire: four arched legs round a canopy, then
    diminishing pinnacled stages."""
    e = kit.empty("ScottMonument", (x, y, 0))
    kit.box("platform", (0, 0, 0), (5.0, 5.0, 0.8), mat, e, base=True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.box("leg", (sx * 1.7, sy * 1.7, 0.8), (1.0, 1.0, 5.0), mat, e, base=True)
            kit.cyl("leg_pin", (sx * 2.2, sy * 2.2, 6.6), 0.2, 2.4, mat, 6, e, r2=0.03)
    for a in (0, math.pi / 2):
        kit.arch("leg_arch", (0, 0, 4.0), 2.4, 0.35, 4.4, mat, e, pointed=True, rot=(0, 0, a))
    kit.box("statue", (0, 0, 0.8), (0.9, 0.9, 1.8), kit.mat("scott_marble", "#EEEBE4", 0.7), e, base=True)
    z = 5.8
    for i, (w, h) in enumerate([(4.2, 3.0), (3.4, 3.0), (2.6, 2.6), (1.8, 2.4)]):
        kit.box("stage", (0, 0, z), (w, w, h), mat, e, base=True)
        for sx in (-1, 1):
            for sy in (-1, 1):
                kit.cyl("pinnacle", (sx * w / 2, sy * w / 2, z + h + 0.7), 0.15, 1.4, mat, 6, e, r2=0.02)
        z += h
    kit.prism("spire", [(-0.9, -0.9), (0.9, -0.9), (0.9, 0.9), (-0.9, 0.9)], 6.0, mat, z=z, parent=e, top_scale=0.05)
