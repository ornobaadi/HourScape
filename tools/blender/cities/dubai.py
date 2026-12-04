"""Dubai: Burj Khalifa over the Dubai Fountain lake, Downtown towers, palms.

Proportions (from memory of published figures, not verified this session): 828 m. Y-shaped plan of three wings around a
hexagonal core; the wings step back in a spiral (27 setbacks) until the
core continues alone as the spire. Scale: 1 unit = 12.9 m (64 units)."""
import math

CITY = {
    "id": "dubai",
    "title": "Burj Khalifa",
    "places": ["dubai-ae"],
    "lat": 25.1972,
    "lon": 55.2744,
    "tz_hours": 4,
    "north_deg": 0.0,
    "ortho_scale": 104,
    "target": (2.0, 0, 24),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    glass = kit.building_mat("burj_glass", "#C4CFD9", pitch=0.9, floor=1.0)
    steel = kit.mat("burj_steel", "#D5DCE3", 0.35, "#FFF1D6", 1.4, night=True)
    sand = kit.mat("desert_sand", "#E6D3AE")
    kit.set_walls(["#C9D6E0", "#B7C7D4", "#D8D2C6", "#A9BCCB", "#E3DCCD"])

    kit.diorama(52)
    kit.box("sand", (0, 0, 0), (52, 52, 0.05), sand, base=True)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # Dubai Fountain lake in front of the tower
    kit.water(-4, -9.5, 34, 13)
    kit.box("lake_edge", (-4, -16.3, 0), (34.6, 0.6, 0.35), M.stone, base=True)
    jet = kit.mat("fountain", "#F4F8FF", 0.2, "#DDEBFF", 2.0, night=True)
    for i in range(9):
        fx = -16 + i * 3.0
        kit.cyl("jet", (fx, -9.5 + math.sin(i * 0.9) * 2.5, 1.6), 0.16, 3.2, jet, 6)

    burj(kit, 3.0, 6.0, glass, steel)

    # Downtown towers, low mall
    kit.box("mall", (-15, 12, 0), (16, 10, 4.0), M.buildings[4], base=True)
    for x, yy, w, h in [(-21.5, -2, 5, 22), (-21.5, 5, 5, 16), (21.5, -4, 5.5, 26), (21.5, 4, 5, 19),
                        (16, 18, 6, 24), (-4, 20, 6, 14), (22, 13, 5, 30)]:
        kit.building(x, yy, w, w, h, rooftop_tank=0, stair_room=0)
        kit.cyl("crown", (x, yy, h + 0.6), w * 0.35, 1.2, M.steel, 8, r2=w * 0.2)

    for x in (-24, -20, -16, -12, -8, 0, 4, 8, 12, 16):
        kit.palm(x, -17.3, 0.75)
    for x, yy in [(14, -12), (18, -14), (14, -6)]:
        kit.palm(x, yy, 0.9)
    for p in [(-21, -14.5), (11, -14.5), (11, 14), (-9, 14)]:
        kit.lamp(*p)
    for sx in (-1, 1):
        kit.floodlight((3 + sx * 8, -1, 0.8), (3, 6, 40), energy=14000, cone_deg=25)

    for x, lane, col in [(-15, 0, "#F4F4F2"), (-3, 1, "#1E1F22"), (9, 0, "#C9CED4"), (19, 1, "#F4F4F2")]:
        kit.vehicle(x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, col, "van" if col == "#F4F4F2" else "car")


def burj(kit, x, y, glass, steel):
    S = 1 / 12.9
    core_r = 26 * S
    kit.prism("podium", [(x - 7, y - 6), (x + 7, y - 6), (x + 7, y + 6), (x - 7, y + 6)], 1.2, kit.M.stone)
    # three wings at 120°, each stepping back at its own heights (the spiral)
    wing_w = 30 * S
    wing_len = 72 * S
    wing_tops = [585, 540, 495]          # metres where each wing ends
    for k, top in enumerate(wing_tops):
        a = math.radians(90 + 120 * k + 20)
        steps = 9
        for s in range(steps):
            z0 = top * s / steps
            z1 = top * (s + 1) / steps
            L = wing_len * (1 - 0.72 * (s / steps) ** 1.25)
            seg = kit.box("wing", (x + math.cos(a) * L / 2, y + math.sin(a) * L / 2, z0 * S + 1.2),
                          (L, wing_w * (1 - 0.15 * s / steps), (z1 - z0) * S), glass, base=True, rot=(0, 0, a))
            kit.box("fin", (x + math.cos(a) * L, y + math.sin(a) * L, z0 * S + 1.2),
                    (0.35, wing_w * 0.6, (z1 - z0) * S + 0.15), steel, base=True, rot=(0, 0, a))
            _ = seg
    # hexagonal core continues to the spire
    hexagon = [(x + math.cos(math.radians(60 * i + 20)) * core_r, y + math.sin(math.radians(60 * i + 20)) * core_r)
               for i in range(6)]
    kit.prism("core", hexagon, 600 * S, glass, z=1.2, top_scale=0.85)
    z = 600 * S + 1.2
    kit.lathe("upper_core", [(core_r * 0.85, z), (core_r * 0.7, z + 40 * S), (core_r * 0.55, z + 40 * S),
                             (core_r * 0.5, z + 75 * S)], steel, 6, (x, y, 0))
    kit.cyl("spire", (x, y, z + 75 * S + 77 * S), core_r * 0.32, 154 * S, steel, 8, r2=0.05)
