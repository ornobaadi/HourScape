"""Hong Kong: the Tsim Sha Tsui Clock Tower and a Star Ferry on Victoria
Harbour, the island's dense towers and the Peak behind.

Proportions (from memory of published figures, not verified this session): 1915 clock tower, 44 m, red brick with
granite bands, clock faces on three sides, a lantern and lightning rod;
Star Ferries are green-and-white double-ended boats. The backdrop towers
are generic. Scale: 1 unit = 1.5 m (tower ~29 units)."""
import math

CITY = {
    "id": "hong_kong",
    "national_of": "HK",
    "title": "Clock Tower and Victoria Harbour",
    "places": ["hong-kong-hk"],
    "lat": 22.2935,
    "lon": 114.1694,
    "tz_hours": 8,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (2.5, 0, 20),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    brick = kit.mat("hk_brick", "#B5533C", 0.85)
    granite = kit.mat("hk_granite", "#E0DAD0", 0.8)
    hills = kit.mat("peak_green", "#4F8A4D", 0.95)
    kit.set_walls(["#C9D3DD", "#A9B8C6", "#D9D4CB", "#B6C5D2", "#E2DED6", "#8FA3B8"])

    kit.diorama(52)
    kit.water(0, 0, 52, 52)
    # the Kowloon promenade in front
    kit.box("promenade", (-4, -17.5, 0), (44, 17, 0.8), M.plaza, base=True)
    clock_tower(kit, -8.0, -16.0, brick, granite)
    # Hong Kong Island across the harbour: the Peak and a wall of towers
    kit.lathe("peak", [(24, 0), (19, 5), (12, 11), (5, 15), (0, 16)], hills, 14, (2, 22.0, 0), sx=1.0, sy=0.17)
    rnd_heights = [14, 22, 30, 18, 26, 34, 20, 24, 16, 28, 19]
    x = -25.0
    for h in rnd_heights:
        w = rnd.uniform(3.6, 4.6)
        kit.building(x + w / 2, 18.0 + rnd.uniform(-1, 1), w - 0.4, 4.5, h, rooftop_tank=0, stair_room=0)
        x += w
    kit.box("island_shore", (0, 18.5, 0), (52, 7, 0.6), M.stone, base=True)
    # Star Ferries crossing
    star_ferry(kit, 4.0, -2.0, 0.15)
    star_ferry(kit, -12.0, 6.0, math.pi + 0.1)
    kit.boat(16, 6, 1.2, 5.0, "#C94A3A")
    junk(kit, 15.0, -7.0)
    for p in [(-18, -11), (-2, -11), (10, -11)]:
        kit.lamp(*p)
    kit.floodlight((-2, -20, 1.0), (-8, -16, 18), energy=11000, cone_deg=40)
    for x in (2, 8, 14):
        kit.palm(x, -20.5, 0.75)


def clock_tower(kit, x, y, brick, granite):
    e = kit.empty("ClockTower", (x, y, 0.8))
    kit.box("base", (0, 0, 0), (4.6, 4.6, 2.4), granite, e, base=True)
    shaft_h = 19.0
    kit.box("shaft", (0, 0, 2.4), (4.0, 4.0, shaft_h), brick, e, base=True)
    for z in range(5, int(shaft_h), 4):
        kit.box("granite_band", (0, 0, 2.4 + z), (4.15, 4.15, 0.5), granite, e, base=True)
    for f in range(4):
        face = kit.empty("face", (0, 0, 0), (0, 0, f * math.pi / 2), e)
        for k in range(3):
            kit.opening("slit", (0, -1.75, 4.0 + k * 4.2), 0.6, 2.0, 0.3, kit.M.dark, face, pointed=False)
    z = 2.4 + shaft_h
    kit.box("clock_stage", (0, 0, z), (4.4, 4.4, 3.4), granite, e, base=True)
    clock = kit.mat("hk_clock", "#F4F1EA", 0.4, "#FFE7B0", 2.0, night=True)
    for f in range(3):
        face = kit.empty("clockface", (0, 0, 0), (0, 0, f * math.pi / 2), e)
        kit.cyl("clock", (0, -2.26, z + 1.7), 1.25, 0.12, clock, 20, face, rot=(math.pi / 2, 0, 0))
    kit.box("cornice", (0, 0, z + 3.4), (4.8, 4.8, 0.4), granite, e, base=True)
    # octagonal lantern with columns, small dome, lightning rod
    kit.cyl("lantern", (0, 0, z + 5.0), 1.5, 2.8, brick, 8, e)
    for k in range(8):
        a = 2 * math.pi * (k + 0.5) / 8
        kit.cyl("col", (math.cos(a) * 1.55, math.sin(a) * 1.55, z + 5.0), 0.15, 2.8, granite, 6, e)
    kit.dome("lantern_dome", (0, 0, z + 6.4), 1.7, granite, h=1.4, segs=12, parent=e)
    kit.cyl("rod", (0, 0, z + 9.0), 0.06, 3.0, kit.M.iron, 6, e)


def star_ferry(kit, x, y, yaw):
    e = kit.empty("star_ferry", (x, y, 0.02), (0, 0, yaw))
    green = kit.mat("ferry_green", "#2F7A45", 0.6)
    white = kit.mat("ferry_white", "#F4F1EA", 0.6)
    pts = [(-6, -1.2), (-4.8, -1.8), (4.8, -1.8), (6, -1.2), (6, 1.2), (4.8, 1.8), (-4.8, 1.8), (-6, 1.2)]
    kit.prism("hull", pts, 1.0, green, parent=e)
    kit.box("deck1", (0, 0, 1.0), (9.0, 3.2, 1.4), white, e, base=True)
    kit.box("deck1_win", (0, 0, 1.4), (8.6, 3.3, 0.6), kit.M.window_glow, e, base=True)
    kit.box("deck2", (0, 0, 2.4), (7.6, 3.0, 1.2), white, e, base=True)
    kit.box("roof", (0, 0, 3.6), (8.2, 3.4, 0.2), green, e, base=True)
    kit.cyl("funnel", (0, 0, 4.4), 0.35, 1.4, kit.M.dark, 8, e)


def junk(kit, x, y):
    e = kit.empty("junk", (x, y, 0.02), (0, 0, 0.6))
    wood = kit.mat("junk_wood", "#6B4A32", 0.8)
    sail = kit.mat("junk_sail", "#B8322B", 0.8)
    kit.prism("hull", [(-3.5, -1.0), (3.0, -1.0), (4.0, 0), (3.0, 1.0), (-3.5, 1.0)], 1.0, wood, parent=e)
    for mx, h in [(-1.0, 6.0), (1.8, 4.5)]:
        kit.cyl("mast", (mx, 0, 1.0 + h / 2), 0.08, h, wood, 6, e)
        kit.box("sail", (mx + 0.9, 0, 1.6), (1.8, 0.08, h - 1.0), sail, e, base=True)
        for k in range(4):
            kit.box("batten", (mx + 0.9, 0, 1.6 + (k + 1) * (h - 1.0) / 5), (1.9, 0.12, 0.06), wood, e, base=True)
