"""New York: the Empire State Building in Midtown, yellow cabs, rooftop
wooden water towers.

Proportions from the NRHP nomination / CTBUH: 443 m to the antenna tip,
381 m roof, five-storey base filling a 129 x 57 m lot, setbacks at floors
5, 21, 25, 30, 72, 81 and 85, then the mooring mast.
Scale: 1 unit = 7.1 m (antenna tip at 62 units)."""
import math

CITY = {
    "id": "new_york",
    "title": "Empire State Building",
    "places": ["new-york-us", "new-york-city-us", "manhattan-us"],
    "lat": 40.7484,
    "lon": -73.9857,
    "tz_hours": -5,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 22),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    limestone = kit.building_mat("esb_limestone", "#D3CCBC", pitch=1.1, floor=1.25)
    trim = kit.mat("esb_trim", "#B9B3A6", 0.6)
    crown = kit.mat("esb_crown", "#E4DFD2", 0.5, "#FFE0A0", 2.6, night=True)
    kit.set_walls(["#C9B7A2", "#B98F78", "#D8CFC2", "#A9746A", "#CFC8BA", "#8F98A6"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("sidewalk", (0, -4, 0), (44, 28, 0.08), M.plaza, base=True)
    # a cross street (34th St style) on the right
    kit.box("cross_street", (17.5, 0, 0), (5, 40, 0.07), M.road, base=True)

    empire_state(kit, limestone, trim, crown)

    # Midtown neighbours: tall but well under the hero
    x = -19.5
    while x < 14:
        w = rnd.uniform(5, 7.5)
        h = rnd.uniform(12, 27)
        kit.building(x + w / 2, 15.5, w - 0.6, 8.5, h, rooftop_tank=0, stair_room=0.3)
        if rnd.random() < 0.6:
            water_tower(kit, x + w / 2 + rnd.uniform(-1, 1), 14.5, h)
        x += w
    y = -15.0
    while y < 11:
        d = min(rnd.uniform(5.5, 7.5), 11.5 - y)
        h = rnd.uniform(6, 11) if y < 0 else rnd.uniform(9, 17)
        kit.building(-22.6, y + d / 2, 5.6, d - 0.5, h, rooftop_tank=0, stair_room=0.3)
        if rnd.random() < 0.7:
            water_tower(kit, -22.6, y + d / 2, h)
        y += d
    y = -15.0
    while y < 18:
        d = min(rnd.uniform(5.5, 7.5), 19 - y)
        h = rnd.uniform(9, 22)
        kit.building(23.0, y + d / 2, 5.0, d - 0.5, h, rooftop_tank=0, stair_room=0.3)
        if rnd.random() < 0.6:
            water_tower(kit, 23.0, y + d / 2, h)
        y += d

    for x in (-15, -9, 9):
        kit.tree(x, -16.6, 0.7)
    for p in [(-17, -17), (13, -17), (13, 9), (-17, 9)]:
        kit.lamp(*p)
    for sx in (-1, 1):
        kit.floodlight((sx * 7, -9, 1.0), (0, 0, 40), energy=14000, cone_deg=30)

    cab = "#F2C230"
    for x, lane in [(-16, 0), (-6, 0), (5, 1), (14, 1), (21, 0)]:
        kit.vehicle(x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, cab, "taxi", top="#FFF4D0")
    kit.vehicle(17.5, -8, math.pi / 2, cab, "taxi", top="#FFF4D0")
    kit.vehicle(16.3, 4, -math.pi / 2, "#3C5A8A", "bus")


def tier(kit, name, z0, z1, w, d, mat, trim, piers=True):
    kit.box(name, (0, 0, z0), (w, d, z1 - z0), mat, base=True)
    kit.box(name + "_cap", (0, 0, z1), (w + 0.25, d + 0.25, 0.3), trim, base=True)
    if piers:  # vertical aluminium/limestone piers that give the shaft its lines
        n = max(2, int(w / 0.9))
        for i in range(1, n):
            x = -w / 2 + w * i / n
            kit.box("pier", (x, -d / 2 - 0.04, z0 + 0.3), (0.14, 0.12, z1 - z0 - 0.3), trim, base=True)
        n = max(2, int(d / 0.9))
        for i in range(1, n):
            y = -d / 2 + d * i / n
            kit.box("pier", (w / 2 + 0.04, y, z0 + 0.3), (0.12, 0.14, z1 - z0 - 0.3), trim, base=True)


def empire_state(kit, mat, trim, crown):
    S = 1 / 7.1
    # five-storey base fills the lot
    kit.box("base", (0, 0, 0), (129 * S, 57 * S, 23 * S), mat, base=True)
    kit.box("base_cap", (0, 0, 23 * S), (129 * S + 0.3, 57 * S + 0.3, 0.3), trim, base=True)
    # entrance bay on Fifth Avenue side
    kit.box("entrance", (0, -57 * S / 2 - 0.1, 0), (2.6, 0.3, 2.6), crown, base=True)
    # stepped tower (floor heights ~3.7 m)
    levels = [  # (z0 m, z1 m, width m, depth m)
        (23, 85, 92, 50),
        (85, 100, 82, 46),
        (100, 118, 72, 43),
        (118, 268, 61, 39),
        (268, 300, 47, 33),
        (300, 320, 37, 28),
    ]
    for i, (z0, z1, w, d) in enumerate(levels):
        tier(kit, f"tier{i}", z0 * S, z1 * S, w * S, d * S, mat if i < 4 else crown, trim)
    # the central projecting bays and recessed wings of the main shaft
    for sy in (-1, 1):
        kit.box("bay", (0, sy * (39 * S / 2 + 0.2), 118 * S), (22 * S, 0.5, 150 * S), mat, base=True)
    for sx in (-1, 1):
        kit.box("bay", (sx * (61 * S / 2 + 0.2), 0, 118 * S), (0.5, 16 * S, 150 * S), mat, base=True)
    # observation deck and the mooring mast
    z = 320 * S
    kit.box("deck", (0, 0, z), (40 * S, 31 * S, 0.35), trim, base=True)
    mast = [(15, 0), (15, 14), (12.5, 15), (12.5, 30), (10, 31), (10, 45), (7, 46), (6, 53), (3.5, 61)]
    kit.lathe("mast", [(r * S, z + 0.35 + h * S) for r, h in mast], crown, segs=8)
    for k in range(8):  # art deco fins on the mast
        a = k * math.pi / 4 + math.pi / 8
        kit.box("fin", (math.cos(a) * 13 * S, math.sin(a) * 13 * S, z + 0.35), (0.25, 0.25, 30 * S), trim,
                base=True, rot=(0, 0, a))
    top = z + 0.35 + 61 * S
    kit.cyl("antenna", (0, 0, top + 62 * S / 2), 0.16, 62 * S, kit.M.steel, segs=6)
    kit.ico("beacon", (0, 0, top + 62 * S), 0.22, kit.M.bulb)


def water_tower(kit, x, y, h):
    """New York's wooden rooftop water tank on a steel stand."""
    wood = kit.mat("tank_wood", "#8A6244", 0.9)
    s = 0.9
    for dx in (-0.6, 0.6):
        for dy in (-0.6, 0.6):
            kit.box("tank_leg", (x + dx * s, y + dy * s, h), (0.12, 0.12, 1.1), kit.M.iron, base=True)
    kit.cyl("tank", (x, y, h + 1.1 + 0.95), 0.95, 1.9, wood, segs=12)
    kit.cyl("tank_roof", (x, y, h + 3.0 + 0.4), 1.05, 0.8, kit.M.dark, segs=12, r2=0.05)
