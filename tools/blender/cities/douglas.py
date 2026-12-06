"""Douglas: the Tower of Refuge and the promenade.

Drawn from general knowledge of published photos, shapes and colours
only: the little mock-medieval castle (1832) on Conister Rock in Douglas
Bay, a pale stone round tower with a taller turret, crenellated walls
round it; across the water the long Victorian promenade, a curve of
tall cream and white terraced hotels with bay windows and dormers; the
horse tram trotting along the front. 1 unit = 1.5 m."""
import math

CITY = {
    "id": "douglas",
    "national_of": "IM",
    "title": "Tower of Refuge",
    "places": ["douglas-im"],
    "lat": 54.1494, "lon": -4.4759, "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 1, 8),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    tower_stone = kit.mat("refuge_stone", "#D8D1C2", 0.85)
    rock = kit.mat("conister_rock", "#5C5A55", 0.95)
    sea = kit.mat("douglas_bay", "#3B7BA0", 0.12)
    slate = kit.mat("douglas_slate", "#4F5964", 0.7)
    kit.diorama(52)
    kit.box("bay", (0, -14.0, 0), (52, 24.0, 0.07), sea, base=True)
    kit.box("sea_wall", (0, -1.6, 0), (52, 0.8, 1.2), M.stone, base=True)
    kit.box("promenade", (0, 0.4, 0), (52, 3.2, 0.2), M.plaza, base=True)
    kit.box("prom_road", (0, 5.0, 0), (52, 6.0, 0.06), M.road, base=True)
    kit.box("tram_rail", (0, 3.6, 0.06), (52, 0.1, 0.03), M.steel, base=True)
    kit.box("tram_rail", (0, 2.8, 0.06), (52, 0.1, 0.03), M.steel, base=True)

    # Conister Rock and the Tower of Refuge, out in the bay
    rx, ry = 6.0, -15.0
    kit.prism("conister", [(-8, -4), (7, -5), (9, 1), (3, 5), (-6, 4), (-9, 0)], 1.4, rock, loc=(rx, ry, 0),
              top_scale=0.85)
    z = 1.4
    kit.cyl("refuge_wall", (rx, ry, z + 1.2), 4.6, 2.4, tower_stone, 20)
    for k in range(16):
        a = 2 * math.pi * k / 16
        kit.box("crenel", (rx + 4.4 * math.cos(a), ry + 4.4 * math.sin(a), z + 2.4), (0.7, 0.5, 0.6), tower_stone,
                base=True, rot=(0, 0, a))
    kit.cyl("refuge_tower", (rx - 0.5, ry + 0.5, z + 3.5), 2.4, 7.0, tower_stone, 16)
    for k in range(10):
        a = 2 * math.pi * k / 10
        kit.box("crenel", (rx - 0.5 + 2.3 * math.cos(a), ry + 0.5 + 2.3 * math.sin(a), z + 7.0), (0.6, 0.4, 0.6),
                tower_stone, base=True, rot=(0, 0, a))
    kit.cyl("refuge_turret", (rx + 1.4, ry - 0.8, z + 5.0), 0.9, 10.0, tower_stone, 12)
    kit.cyl("turret_cap", (rx + 1.4, ry - 0.8, z + 10.3), 1.05, 0.6, tower_stone, 12)
    kit.opening("refuge_door", (rx - 0.5, ry - 4.55, z), 1.2, 1.9, 0.2, M.dark, pointed=True)
    for k in range(3):
        a = math.radians(-120 + k * 35)
        kit.box("tower_slit", (rx - 0.5 + 2.38 * math.cos(a), ry + 0.5 + 2.38 * math.sin(a), z + 4.4),
                (0.15, 0.4, 1.0), M.window_glow, base=True, rot=(0, 0, a))

    # the Victorian hotels along the promenade
    kit.set_walls(["#F2EEE4", "#EDE3CF", "#E6E0D6", "#F3E9D2", "#DCE3E8"])
    x = -24.5
    while x < 24.0:
        w = rnd.uniform(5.0, 6.5)
        h = rnd.uniform(11.0, 13.0)
        m = rnd.choice(M.buildings)
        hx = x + w / 2
        kit.box("hotel", (hx, 13.0, 0.0), (w - 0.2, 8.0, h), m, base=True)
        kit.gable("hotel_roof", (hx, 13.0, h), w - 0.1, 8.2, 2.4, slate)
        kit.box("dormer", (hx, 9.6, h + 0.2), (1.6, 1.4, 1.6), m, base=True)
        kit.box("bay_window", (hx - w / 4, 8.6, 1.0), (1.8, 0.8, h - 3.0), m, base=True)
        kit.box("bay_glass", (hx - w / 4, 8.18, 1.6), (1.4, 0.06, h - 4.2), M.window_glow, base=True)
        x += w
    hill = kit.mat("douglas_hill", "#5F8A52", 0.95)
    for (x0, x1, h) in ((-26.0, 0.0, 9.0), (-6.0, 26.0, 12.0)):
        kit.prism("hill", [(x0, 18.5), (x1, 18.5), (x1, 25.8), (x0, 25.8)], h, hill, top_scale=0.3)
    # the horse tram
    hx, hy = -6.0, 3.2
    kit.box("tram_body", (hx, hy, 0.6), (5.0, 2.0, 2.2), kit.mat("horse_tram", "#7A2E2A", 0.6), base=True)
    kit.box("tram_roof", (hx, hy, 2.8), (5.6, 2.2, 0.2), kit.mat("tram_roof", "#F2EEE4", 0.7), base=True)
    kit.box("tram_windows", (hx, hy, 1.5), (4.6, 2.04, 0.9), M.window_glow, base=True)
    for wx in (-1.6, 1.6):
        for wy in (-0.9, 0.9):
            kit.cyl("tram_wheel", (hx + wx, hy + wy, 0.38), 0.38, 0.2, M.tire, 10, rot=(math.pi / 2, 0, 0))
    horse = kit.mat("horse", "#6B4A32", 0.8)
    kit.box("horse_body", (hx + 4.2, hy, 1.3), (2.0, 0.7, 0.9), horse, base=True)
    kit.box("horse_neck", (hx + 5.2, hy, 2.0), (0.5, 0.5, 1.0), horse, base=True, rot=(0, -0.5, 0))
    for lx in (3.5, 4.9):
        for ly in (-0.25, 0.25):
            kit.box("horse_leg", (hx + lx, hy + ly, 0.06), (0.2, 0.2, 1.25), horse, base=True)
    for x in (-18.0, -8.0, 2.0, 12.0, 22.0):
        kit.lamp(x, -0.6, 4.5)
    for (x, y, yaw) in ((-16, -10, 0.2), (-8, -20, -0.1), (18, -8, 0.3)):
        kit.boat(x, y, yaw, 5.0, "#F2F0EA")
    for ang in (-120, -60):
        a = math.radians(ang)
        kit.floodlight((rx + math.cos(a) * 14, ry + 3 + math.sin(a) * 14, 2.0), (rx, ry, 5.0), energy=3000,
                       cone_deg=45)
    for x, col in ((10, "#F2F0EA"), (-18, "#2E5E9E")):
        kit.vehicle(x, 6.4, math.pi, col)
