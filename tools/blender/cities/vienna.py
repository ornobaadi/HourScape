"""Vienna: St. Stephen's Cathedral (Stephansdom) with its south tower and
the steep roof patterned in glazed tiles, a Fiaker carriage on the square.

Proportions from memory of published figures, not verified this session:
south tower ~136 m, a tapering Gothic spire with pinnacles; the roof is
~38 m high above the nave and covered in a zig-zag chevron pattern of
yellow, green, black and white tiles; the unfinished north tower carries
a Renaissance cap. Scale: 1 unit = 3.8 m (nave shortened)."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "vienna",
    "national_of": "AT",
    "title": "St. Stephen's Cathedral",
    "places": ["vienna-at"],
    "lat": 48.2085,
    "lon": 16.3731,
    "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (2.5, 0, 20),
}

S = 1 / 3.8


def build(kit):
    M, rnd = kit.M, kit.rnd
    stone = kit.mat("stephansdom_stone", "#B5A88F", 0.9)
    stone_dark = kit.mat("stephansdom_dark", "#8E826C", 0.9)
    tiles = [kit.mat("tile_yellow", "#E2B23C", 0.4), kit.mat("tile_green", "#2F7A55", 0.4),
             kit.mat("tile_black", "#24272B", 0.4), kit.mat("tile_white", "#EEEAE0", 0.4)]
    kit.set_walls(["#F0E2C4", "#E9D3B0", "#EDE6D8", "#D9C3A5", "#E3D7C3"])
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("stephansplatz", (0, -1, 0), (52, 32, 0.06), kit.mat("granite_setts", "#A8A399"), base=True)

    cathedral(kit, 0.0, 6.0, stone, stone_dark, tiles)
    for sx in (-1, 1):
        y = -16.0
        while y < 18:
            d = rnd.uniform(5.0, 6.5)
            kit.roofed(sx * 23.0, y + d / 2, 5.0, d - 0.3, rnd.uniform(9, 12), "mansard", roof_h=2.0)
            y += d
    fiaker(kit, -4.0, -12.0)
    lamps(kit, ((-14, -16.5), (2, -16.5), (16, -16.5), (-14, -6)))
    kit.floodlight((10, -10, 0.6), (8, 1, 30), energy=16000, cone_deg=30)
    kit.floodlight((-8, -10, 0.6), (0, 6, 10), energy=12000, cone_deg=60)
    traffic(kit, [(-14, 0, "#C8322A", "tram", {"roof": "#F4F1EA"}), (6, 1, "#E8E4DA"), (16, 0, "#1E1F22", "taxi")])


def cathedral(kit, x, y, stone, dark, tiles):
    e = kit.empty("Stephansdom", (x, y, 0))
    L, W, H = 26.0, 11.0, 7.5
    kit.box("nave", (0, 0, 0), (L, W, H), stone, e, base=True)
    for k in range(8):  # buttresses and tall Gothic windows on the south side
        bx = -L / 2 + 1.6 + k * (L - 3.2) / 7
        kit.box("buttress", (bx, -W / 2 - 0.4, 0), (0.7, 0.9, H + 0.6), dark, e, base=True)
        kit.cyl("buttress_pin", (bx, -W / 2 - 0.4, H + 1.3), 0.22, 1.4, dark, 6, e, r2=0.03)
        if k < 7:
            kit.opening("window", (bx + (L - 3.2) / 14, -W / 2 + 0.25, 1.5), 1.2, 5.0, 0.35, kit.M.window_glow, e)
    # the great roof: chevrons (zig-zag stripes) of coloured tiles
    rh = 38 * S
    kit.gable("roof", (0, 0, H), L, W + 0.4, rh, tiles[2], e)
    n = 11
    for k in range(n):  # one chevron band per step along the roof
        cx = -L / 2 + (k + 0.5) * L / n
        col = tiles[0] if k % 2 == 0 else tiles[1]
        for side in (-1, 1):
            # a strip lying on the roof slope, tilted like a "V" in plan
            ang = math.atan2(rh, (W + 0.4) / 2)
            yy = side * (W + 0.4) / 4
            zz = H + rh / 2
            kit.box("chevron", (cx, yy, zz), (L / n * 0.42, (W + 0.4) / 2 * 1.12, 0.06), col, e,
                    rot=(side * -ang, 0, side * math.radians(20)))
            kit.box("chevron_w", (cx + L / n * 0.45, yy, zz), (L / n * 0.12, (W + 0.4) / 2 * 1.1, 0.05), tiles[3], e,
                    rot=(side * -ang, 0, side * math.radians(20)))
    # west front with the Giant's Door and the two Heathen Towers
    kit.box("west_front", (-L / 2 - 1.2, 0, 0), (2.4, W, H + 4.0), stone, e, base=True)
    kit.opening("giants_door", (-L / 2 - 2.4 + 0.3, 0, 0), 2.6, 5.0, 0.4, kit.M.dark, e, rot=(0, 0, -math.pi / 2))
    for sy in (-1, 1):
        kit.prism("heathen_tower", [(-L / 2 - 2.4, sy * 3.0 - 1.1), (-L / 2 - 0.2, sy * 3.0 - 1.1),
                                    (-L / 2 - 0.2, sy * 3.0 + 1.1), (-L / 2 - 2.4, sy * 3.0 + 1.1)], 14.0, stone, parent=e)
        kit.prism("heathen_cap", [(-L / 2 - 2.6, sy * 3.0 - 1.3), (-L / 2 - 0.0, sy * 3.0 - 1.3),
                                  (-L / 2 - 0.0, sy * 3.0 + 1.3), (-L / 2 - 2.6, sy * 3.0 + 1.3)], 2.6, dark, z=14.0,
                  parent=e, top_scale=0.2)
    # the south tower ("Steffl"): square base, octagonal tapering stages, spire
    tx, ty = 8.0, -W / 2 - 2.6
    kit.box("steffl_base", (tx, ty, 0), (6.0, 6.0, 12.0), stone, e, base=True)
    z = 12.0
    for i, (r, h) in enumerate([(2.8, 6.0), (2.3, 6.0), (1.8, 6.0)]):
        kit.cyl("steffl_stage", (tx, ty, z + h / 2), r, h, stone, 8, e, r2=r * 0.9)
        for k in range(8):
            a = 2 * math.pi * k / 8
            kit.cyl("stage_pin", (tx + math.cos(a) * r, ty + math.sin(a) * r, z + h + 0.6), 0.16, 1.4, dark, 6, e, r2=0.02)
            kit.box("gable_wimperg", (tx + math.cos(a) * r * 0.95, ty + math.sin(a) * r * 0.95, z + h - 2.0),
                    (0.9, 0.2, 2.0), dark, e, base=True, rot=(0, 0, a + math.pi / 2))
        z += h
    kit.cyl("steffl_spire", (tx, ty, z + 5.0), 1.5, 10.0, stone, 8, e, r2=0.08)
    kit.ico("steffl_top", (tx, ty, z + 10.3), 0.25, kit.M.gold, e)
    # the unfinished north tower with its Renaissance cap
    nx, ny = 8.0, W / 2 + 2.4
    kit.box("north_tower", (nx, ny, 0), (5.4, 5.4, 15.0), stone, e, base=True)
    kit.dome("north_cap", (nx, ny, 15.0), 2.3, kit.mat("cap_copper", "#5FA58E", 0.6), h=2.2, segs=8, parent=e)
    kit.cyl("north_lantern", (nx, ny, 18.0), 0.5, 1.6, kit.M.gold, 8, e)


def fiaker(kit, x, y):
    e = kit.empty("fiaker", (x, y, 0.06))
    black = kit.mat("fiaker_black", "#1A1B1E", 0.4)
    kit.box("carriage", (0, 0, 0.8), (2.4, 1.4, 1.2), black, e, base=True)
    kit.box("hood", (-0.5, 0, 2.0), (1.2, 1.4, 0.8), black, e, base=True)
    for wx in (-0.8, 0.8):
        for wy in (-0.75, 0.75):
            kit.cyl("wheel", (wx, wy, 0.6), 0.6, 0.08, black, 12, e, (math.pi / 2, 0, 0))
    for hy in (-0.35, 0.35):
        kit.box("horse", (2.6, hy, 1.0), (1.5, 0.4, 0.6), kit.mat("horse_brown", "#5C3A26", 0.8), e, base=True)
        kit.box("horse_neck", (3.3, hy, 1.4), (0.35, 0.3, 0.8), kit.mat("horse_brown", "#5C3A26", 0.8), e, base=True)
        for lx in (2.1, 3.1):
            kit.box("horse_leg", (lx, hy, 0), (0.12, 0.12, 1.0), kit.mat("horse_brown", "#5C3A26", 0.8), e, base=True)
