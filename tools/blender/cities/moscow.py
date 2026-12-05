"""Moscow: St Basil's Cathedral on Red Square, the Spasskaya Tower and the
Kremlin wall behind.

Proportions (from memory of published figures, not verified this session): central tented church
47.5 m, ringed by four large octagonal churches on the cardinal axes and
four smaller ones on the diagonals, each crowned by a differently painted
onion dome; red brick with white stone trim. Spasskaya Tower 71 m with a
green tent and a ruby star. Scale: 1 unit = 1.65 m (cathedral 29 units)."""
import math

CITY = {
    "id": "moscow",
    "national_of": "RU",
    "title": "St Basil's Cathedral",
    "places": ["moscow-ru"],
    "lat": 55.7525,
    "lon": 37.6231,
    "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}

DOMES = ["#2F8C5A", "#D4A72C", "#2E62B5", "#C2362B", "#3FA07E", "#E0C04A", "#4A7FC8", "#D8582E"]
STRIPE = ["#F2EEE2", "#2F8C5A", "#F2EEE2", "#F2EEE2", "#C2362B", "#2F8C5A", "#F2EEE2", "#2F8C5A"]


def build(kit):
    M, rnd = kit.M, kit.rnd
    brick = kit.mat("moscow_brick", "#B8412D", 0.85)
    white = kit.mat("white_stone", "#EFE9DC", 0.8)
    green_roof = kit.mat("kremlin_green", "#3E7D5A", 0.6)
    cobble = kit.mat("red_square", "#8E8A86")
    kit.set_walls(["#E8D9B5", "#D9C49A", "#EADFC9", "#C9A88A"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("red_square", (0, -1, 0), (52, 36, 0.06), cobble, base=True)

    st_basil(kit, 2.0, -2.0, brick, white)
    # Kremlin wall with swallowtail merlons along the back, Spasskaya Tower
    kit.box("kremlin_wall", (0, 19.5, 0), (52, 2.2, 8.0), brick, base=True)
    for k in range(34):
        mx = -25.5 + k * 1.55
        kit.prism("merlon", [(mx - 0.45, 18.6), (mx + 0.45, 18.6), (mx + 0.45, 20.4), (mx - 0.45, 20.4)], 1.4, brick,
                  z=8.0)
    spasskaya(kit, -17.0, 19.5, brick, white, green_roof)
    for x in (12.0, 24.0):
        kit.box("wall_tower", (x, 19.5, 0), (3.4, 3.4, 11), brick, base=True)
        kit.prism("wall_tower_tent", [(x - 1.9, 17.6), (x + 1.9, 17.6), (x + 1.9, 21.4), (x - 1.9, 21.4)], 5.0,
                  green_roof, z=11, top_scale=0.05)

    # GUM-style arcade block on the right
    kit.box("gum", (22.5, -3, 0), (6, 28, 9), M.buildings[0], base=True)
    kit.gable("gum_roof", (22.5, -3, 9), 28, 6.4, 2.0, M.roof, rot=(0, 0, math.pi / 2))
    for p in [(-17, -16), (12, -16), (-8, 12), (14, 12)]:
        kit.lamp(*p)
    for sx in (-1, 1):
        kit.floodlight((2 + sx * 11, -14, 0.8), (2, -2, 14), energy=14000, cone_deg=55)
    for x in (-20, -14, 8, 14):
        kit.conifer(x, -16.5, 0.9)
    kit.vehicle(-10, -21.2, 0, "#2B2F36", "car")
    kit.vehicle(8, -23.8, math.pi, "#F2C230", "taxi")


def st_basil(kit, x, y, brick, white):
    e = kit.empty("StBasil", (x, y, 0))
    kit.box("gallery", (0, 0, 0), (21, 21, 4.0), brick, e, base=True)
    kit.box("gallery_trim", (0, 0, 4.0), (21.4, 21.4, 0.4), white, e, base=True)
    # central tented church
    kit.cyl("central_base", (0, 0, 4.4 + 5.0), 3.4, 10.0, brick, 8, e)
    kit.cyl("central_trim", (0, 0, 14.6), 3.7, 0.5, white, 8, e)
    for k in range(8):  # kokoshnik gables around the tent's foot
        a = 2 * math.pi * (k + 0.5) / 8
        kit.gable("kokoshnik", (math.cos(a) * 3.0, math.sin(a) * 3.0, 14.8), 2.2, 0.6, 1.6, white, e,
                  rot=(0, 0, a + math.pi / 2))
    kit.lathe("tent", [(3.2, 14.8), (2.6, 18), (1.6, 23.5), (0.7, 26.0)], kit.mat("tent_tiles", "#D9C26A", 0.6), 8,
              (0, 0, 0), e)
    kit.cyl("tent_drum", (0, 0, 26.6), 0.6, 1.2, brick, 8, e)
    kit.onion("tent_onion", (0, 0, 27.2), 0.85, 1.8, kit.M.gold, 12, e)
    kit.cyl("tent_cross", (0, 0, 29.4), 0.07, 1.2, kit.M.gold, 6, e)
    # eight surrounding churches with their painted onion domes
    for k in range(8):
        big = k % 2 == 0
        a = math.radians(-90 + 45 * k)
        d = 6.6 if big else 6.8
        cx, cy = math.cos(a) * d, math.sin(a) * d
        r, h = (2.2, 9.5) if big else (1.4, 6.5)
        kit.cyl("church", (cx, cy, 4.4 + h / 2), r, h, brick, 8, e)
        kit.cyl("church_trim", (cx, cy, 4.4 + h), r + 0.25, 0.4, white, 8, e)
        drum_h = 2.0 if big else 1.5
        kit.cyl("drum", (cx, cy, 4.6 + h + drum_h / 2), r * 0.62, drum_h, brick, 12, e)
        zt = 4.6 + h + drum_h
        dome = kit.mat(f"onion{k}", DOMES[k], 0.45)
        band = kit.mat(f"onion_band{k}", STRIPE[k], 0.45)
        o_r, o_h = (r * 0.95, r * 2.0)
        kit.onion("onion", (cx, cy, zt), o_r, o_h, dome, 16, e)
        # a contrasting band round the bulge suggests the striped/faceted patterns
        kit.lathe("onion_band", [(o_r * 1.065, zt + o_h * 0.26), (o_r * 1.07, zt + o_h * 0.36)], band, 16, (cx, cy, 0), e,
                  caps=False)
        kit.cyl("cross", (cx, cy, zt + o_h + 0.5), 0.06, 1.0, kit.M.gold, 6, e)
    # bell tower (separate tented belfry) on the south-east corner
    kit.box("belfry", (9.5, -9.5, 0), (3.0, 3.0, 13.0), brick, e, base=True)
    kit.lathe("belfry_tent", [(1.9, 13.0), (0.5, 18.5)], kit.mat("belfry_tent", "#3E7D5A", 0.6), 8, (9.5, -9.5, 0), e)
    kit.onion("belfry_onion", (9.5, -9.5, 18.5), 0.6, 1.3, kit.M.gold, 10, e)


def spasskaya(kit, x, y, brick, white, green):
    e = kit.empty("Spasskaya", (x, y, 0), scale=0.72)  # kept below St Basil's, the hero
    kit.box("base", (0, 0, 0), (6.5, 6.5, 14.0), brick, e, base=True)
    kit.box("clock_tier", (0, 0, 14.0), (5.0, 5.0, 5.0), brick, e, base=True)
    clock = kit.mat("kremlin_clock", "#1E2A44", 0.4, "#FFD58A", 1.5, night=True)
    for f in range(4):
        face = kit.empty("face", (0, 0, 0), (0, 0, f * math.pi / 2), e)
        kit.cyl("clock", (0, -2.56, 16.5), 1.6, 0.12, clock, 20, face, rot=(math.pi / 2, 0, 0))
        kit.cyl("clock_ring", (0, -2.53, 16.5), 1.8, 0.08, kit.M.gold, 20, face, rot=(math.pi / 2, 0, 0))
    kit.box("belfry", (0, 0, 19.0), (3.8, 3.8, 3.0), white, e, base=True)
    kit.prism("tent", [(-2.0, -2.0), (2.0, -2.0), (2.0, 2.0), (-2.0, 2.0)], 7.5, green, z=22.0, parent=e, top_scale=0.06)
    star = kit.mat("ruby_star", "#C2182B", 0.3, "#FF3040", 4.0, night=True)
    pts = []
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5
        rr = 1.0 if i % 2 == 0 else 0.42
        pts.append((math.cos(a) * rr, math.sin(a) * rr))
    kit.prism("star", pts, 0.25, star, parent=kit.empty("star_holder", (0, 0.12, 30.6), (math.pi / 2, 0, 0), e))
