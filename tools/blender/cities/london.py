"""London: Elizabeth Tower (Big Ben) at the north end of the Palace of
Westminster, the Thames, red double-deckers and black cabs.

Proportions from UK Parliament figures: 96.3 m tall; the lower 61 m is
limestone-clad brick (clock stage on top of it), the rest is the cast-iron
spire. Dials are 7 m across. Scale: 1 unit = 1.75 m (tower 55 units)."""
import math

CITY = {
    "id": "london",
    "national_of": "GB",
    "title": "Elizabeth Tower",
    "places": ["london-gb"],
    "lat": 51.5007,
    "lon": -0.1246,
    "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (2.0, 0, 20),
}

S = 1 / 1.75
STONE = "#D8C49A"       # Anston limestone, honey coloured
IRON = "#39404A"        # spire cast iron, dark slate


def build(kit):
    M, rnd = kit.M, kit.rnd
    stone = kit.mat("anston", STONE, 0.8)
    stone_dark = kit.mat("anston_shade", "#B9A47A", 0.85)
    iron = kit.mat("spire_iron", IRON, 0.5)
    gold = M.gold
    dial = kit.mat("dial", "#F4EEDC", 0.4, "#FFE7B0", 3.5, night=True)
    kit.set_walls(["#D9C7A2", "#E5D6B5", "#CDB991", "#EADFC6"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("yard", (0, -3, 0), (40, 30, 0.06), M.plaza, base=True)

    tx, ty = -7.0, -3.0
    elizabeth_tower(kit, tx, ty, stone, stone_dark, iron, gold, dial)
    palace(kit, stone, stone_dark, iron, gold)

    # the Thames behind, embankment wall
    kit.water(0, 23.0, 52, 6.0)
    kit.box("embankment", (0, 19.6, 0), (52, 0.9, 0.7), stone_dark, base=True)

    # Whitehall-side blocks on the left edge
    y = -15.0
    while y < 15:
        d = min(rnd.uniform(5.5, 7.0), 16 - y)
        kit.roofed(-22.8, y + d / 2, 5.4, d - 0.4, rnd.uniform(6, 8.5), "mansard", roof_h=1.6)
        y += d

    for x in (-17, -12):
        for yy in (-14, -9, 4, 9):
            kit.tree(x + rnd.uniform(-0.5, 0.5), yy, 0.8)
    for p in [(-17, -17), (8, -17), (19, -17), (-17, 13)]:
        kit.lamp(*p)
    kit.floodlight((tx + 9, ty - 9, 1.0), (tx, ty, 26), energy=16000, cone_deg=35)
    kit.floodlight((tx - 6, ty - 10, 1.0), (tx, ty, 26), energy=9000, cone_deg=35)
    kit.floodlight((10, -12, 1.0), (8, 4, 8), energy=9000, cone_deg=60)

    # red double-deckers, black cabs, a red phone box
    kit.vehicle(-12, -21.2, 0, "#C8102E", "doubledecker")
    kit.vehicle(6, -23.8, math.pi, "#C8102E", "doubledecker")
    kit.vehicle(2, -21.2, 0, "#1E1F22", "taxi")
    kit.vehicle(17, -23.8, math.pi, "#1E1F22", "taxi")
    red = kit.mat("phonebox", "#C8102E", 0.5)
    kit.box("phonebox", (14, -17.6, 0.18), (1.0, 1.0, 2.5), red, base=True)
    kit.box("phonebox_glass", (14, -17.6, 0.9), (1.05, 1.05, 1.2), kit.M.window_glow, base=True)
    kit.box("phonebox_cap", (14, -17.6, 2.68), (1.15, 1.15, 0.25), red, base=True)


def elizabeth_tower(kit, x, y, stone, stone_dark, iron, gold, dial):
    w = 12.0 * S                         # shaft is ~12 m square
    e = kit.empty("ElizabethTower", (x, y, 0))
    shaft_top = 50 * S                   # the clock stage starts ~50 m up
    kit.box("plinth", (0, 0, 0), (w + 0.9, w + 0.9, 2.0), stone_dark, e, base=True)
    kit.box("shaft", (0, 0, 0), (w, w, shaft_top), stone, e, base=True)
    # corner buttresses and vertical panelling (the tower's Gothic ribs)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.box("buttress", (sx * w / 2, sy * w / 2, 0), (0.9, 0.9, shaft_top + 0.6), stone_dark, e, base=True)
    for f in range(4):
        rot = (0, 0, f * math.pi / 2)
        face = kit.empty("face", (0, 0, 0), rot, e)
        for k in range(-2, 3):
            kit.box("rib", (k * w / 5.2, -w / 2 - 0.05, 2.0), (0.22, 0.25, shaft_top - 2.6), stone_dark, face, base=True)
        for z in range(4, int(shaft_top), 4):
            kit.box("band", (0, -w / 2 - 0.08, z), (w - 0.6, 0.18, 0.18), stone_dark, face, base=True)

    # clock stage: wider, a dial on each face, pinnacles at the corners
    cw = w + 1.4
    c0, c1 = shaft_top, 61 * S
    kit.box("clock_stage", (0, 0, c0), (cw, cw, c1 - c0), stone, e, base=True)
    kit.box("clock_cornice", (0, 0, c1), (cw + 0.5, cw + 0.5, 0.5), stone_dark, e, base=True)
    r = 3.5 * S
    zc = (c0 + c1) / 2
    for f in range(4):
        face = kit.empty("dialface", (0, 0, 0), (0, 0, f * math.pi / 2), e)
        kit.box("dial_frame", (0, -cw / 2 - 0.05, zc - r - 0.35), (2 * r + 0.7, 0.2, 2 * r + 0.7), gold, face, base=True)
        kit.cyl("dial", (0, -cw / 2 - 0.2, zc), r, 0.12, dial, segs=28, parent=face, rot=(math.pi / 2, 0, 0))
        kit.box("hour", (0.35, -cw / 2 - 0.32, zc + 0.35), (0.18, 0.05, 1.3), kit.M.iron, face, (0, math.radians(-50), 0))
        kit.box("minute", (0, -cw / 2 - 0.34, zc + 0.85), (0.12, 0.05, 1.8), kit.M.iron, face)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.cyl("pinnacle", (sx * cw / 2, sy * cw / 2, c1 + 1.0), 0.45, 2.2, stone, 6, e, r2=0.05)

    # belfry: arcaded, then the steep cast-iron roof, lantern and spire
    b0, b1 = c1 + 0.5, c1 + 0.5 + 6.0
    bw = cw - 0.6
    kit.box("belfry", (0, 0, b0), (bw, bw, b1 - b0), iron, e, base=True)
    for f in range(4):
        face = kit.empty("belfryface", (0, 0, 0), (0, 0, f * math.pi / 2), e)
        for k in (-1, 0, 1):
            kit.box("bay", (k * bw / 3.2, -bw / 2 - 0.05, b0 + 0.6), (bw / 4.2, 0.12, 3.4), dial, face, base=True)
            kit.arch("bay_arch", (k * bw / 3.2, -bw / 2 - 0.1, b0 + 4.0), bw / 4.2, 0.18, 0.2, gold, face, pointed=True, segs=8)
    kit.prism("roof", [(-bw / 2, -bw / 2), (bw / 2, -bw / 2), (bw / 2, bw / 2), (-bw / 2, bw / 2)],
              9.5, iron, z=b1, parent=e, top_scale=0.3)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.cyl("roof_pinnacle", (sx * bw * 0.42, sy * bw * 0.42, b1 + 1.6), 0.25, 3.2, gold, 6, e, r2=0.03)
    l0 = b1 + 9.5
    kit.box("lantern", (0, 0, l0), (bw * 0.3, bw * 0.3, 1.6), dial, e, base=True)
    kit.prism("spire", [(-1.0, -1.0), (1.0, -1.0), (1.0, 1.0), (-1.0, 1.0)], 3.8, iron, z=l0 + 1.6, parent=e,
              top_scale=0.05)
    kit.cyl("finial", (0, 0, l0 + 6.0), 0.12, 1.4, gold, 6, e)


def palace(kit, stone, stone_dark, iron, gold):
    """The river front of the Palace: long Gothic range with pinnacles and a
    dark pitched roof, stepping back to the right of the tower."""
    for (x, y, w, d, h) in [(8.0, 2.0, 21, 9, 11), (2.0, 10.5, 14, 6, 13), (14.5, 12, 10, 7, 9)]:
        kit.box("range", (x, y, 0), (w, d, h), stone, base=True)
        kit.gable("range_roof", (x, y, h), w, d + 0.4, 2.6, iron)
        n = int(w / 2.2)
        for i in range(n + 1):
            px = x - w / 2 + i * w / n
            kit.box("pier", (px, y - d / 2 - 0.15, 0), (0.45, 0.4, h + 0.4), stone_dark, base=True)
            kit.cyl("pinnacle", (px, y - d / 2 - 0.15, h + 1.3), 0.22, 1.8, stone, 6, r2=0.03)
            if i < n:
                kit.box("window", (px + w / n / 2, y - d / 2 - 0.05, 2.5), (w / n * 0.45, 0.12, h - 4.5),
                        kit.M.window_glow, base=True)
    # Central Tower stub (octagonal lantern with spire) for the skyline
    kit.cyl("central_tower", (2.0, 10.5, 13 + 3.5), 2.2, 7, stone, 8)
    kit.cyl("central_spire", (2.0, 10.5, 20 + 2.5), 2.2, 5, iron, 8, r2=0.1)
