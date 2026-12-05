"""Georgetown: St. George's Cathedral.

Checked against Wikipedia (St. George's Cathedral, Georgetown; 6 Dec
2026) and its photo, shapes and colours only: one of the tallest wooden
churches in the world, a white-painted Gothic-revival cathedral with a
steep grey roof, gabled transepts and aisles crowded with tall lancet
windows, and a slender tower with a needle spire over the crossing; a
white picket fence, lawns, and the white wooden town around.
1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "georgetown",
    "national_of": "GY",
    "title": "St. George's Cathedral",
    "places": ["georgetown-gy"],
    "lat": 6.8114, "lon": -58.1587, "tz_hours": -4,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (0.0, 4, 13),
}


def lancets(kit, x0, x1, y, z, n, mat, w=0.9, h=4.2):
    """A row of lancets on a -Y face at y."""
    for k in range(n):
        x = x0 + (x1 - x0) * (k + 0.5) / n
        kit.opening("lancet", (x, y + 0.05, z), w, h, 0.2, mat)


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("cathedral_white", "#F4F3EE", 0.7)
    roof = kit.mat("cathedral_roof", "#6B7078", 0.6)
    glow = M.window_glow
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)

    # nave along X (long side to the street), transepts toward the camera
    cy = 5.0
    L, W = 28.0, 9.0
    kit.box("nave", (0, cy, 0.06), (L, W, 11.0), white, base=True)
    kit.gable("nave_roof", (0, cy, 11.06), L + 0.6, W + 0.8, 6.5, roof)
    for sy in (-1, 1):   # lean-to aisles
        kit.box("aisle", (0, cy + sy * 6.0, 0.06), (L - 2.0, 3.2, 6.0), white, base=True)
        kit.prism("aisle_roof", [(-L / 2 + 1, -1.8), (L / 2 - 1, -1.8), (L / 2 - 1, 1.8), (-L / 2 + 1, 1.8)], 1.6,
                  roof, loc=(0, cy + sy * 6.0, 6.06), top_scale=0.9)
    lancets(kit, -12.0, -4.0, cy - 7.6, 1.2, 4, glow)
    lancets(kit, 4.0, 12.0, cy - 7.6, 1.2, 4, glow)
    lancets(kit, -12.0, 12.0, cy - W / 2, 7.6, 10, glow, w=0.8, h=2.6)
    # the transept toward the street, gable end facing -Y
    kit.box("transept", (0, cy - 5.0, 0.06), (8.0, 8.0, 11.0), white, base=True)
    kit.gable("transept_roof", (0, cy - 5.0, 11.06), 8.6, 8.8, 5.6, roof, rot=(0, 0, math.pi / 2))
    kit.gable("transept_front", (0, cy - 9.35, 11.06), 0.06, 8.0, 5.0, white, rot=(0, 0, math.pi / 2))
    lancets(kit, -3.0, 3.0, cy - 9.0, 1.2, 3, glow, w=1.1, h=6.5)
    kit.cyl("transept_rose", (0, cy - 9.42, 13.0), 1.2, 0.12, glow, 16, rot=(math.pi / 2, 0, 0))
    # the end gable facing the camera (+X)
    for y in (cy - 2.4, cy, cy + 2.4):
        kit.opening("end_lancet", (L / 2 - 0.05, y, 2.0), 1.0, 6.8, 0.2, glow, rot=(0, 0, math.pi / 2))

    # the crossing tower and needle spire
    kit.box("tower", (0, cy, 11.06), (3.6, 3.6, 9.0), white, base=True)
    for sx in (-1, 1):
        kit.opening("belfry", (sx * 0.9, cy - 1.75, 15.0), 0.9, 3.0, 0.2, glow)
    kit.cyl("spire", (0, cy, 20.06 + 6.5), 2.3, 13.0, roof, 8, r2=0.0, rot=(0, 0, math.pi / 8))
    kit.cyl("spire_cross", (0, cy, 33.6), 0.08, 1.2, M.gold, 6)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.cyl("pinnacle", (sx * 1.6, cy + sy * 1.6, 20.06 + 1.0), 0.25, 2.0, white, 6, r2=0.0)
            kit.cyl("corner_pinnacle", (sx * (L / 2 - 0.3), cy + sy * (W / 2 - 0.3), 11.06 + 1.2), 0.3, 2.4,
                    white, 6, r2=0.0)

    # the picket fence, lawns and the white wooden town
    for k in range(25):
        kit.box("picket", (-18.0 + k * 1.5, -13.0, 0.06), (0.12, 0.12, 1.1), white, base=True)
    kit.box("fence_rail", (0, -13.0, 0.8), (36.0, 0.08, 0.1), white, base=True)
    kit.box("church_path", (0, -10.0, 0), (3.0, 6.0, 0.06), M.plaza, base=True)
    for sx in (-1, 1):
        for (y, h) in ((-4.0, 6.0), (16.0, 7.0)):
            x = sx * 21.0
            kit.box("town_house", (x, y, 0.06), (7.5, 7.0, h), white, base=True)
            kit.prism("town_roof", [(-3.9, -3.6), (3.9, -3.6), (3.9, 3.6), (-3.9, 3.6)], 2.2, roof,
                      loc=(x, y, h + 0.06), top_scale=0.4)
            kit.box("town_windows", (x, y - 3.56, 1.3), (5.5, 0.12, 1.4), glow, base=True)
    for (x, y) in ((-21, -14), (21, -14), (-14, 21), (14, 21)):
        kit.tree(x, y, rnd.uniform(0.9, 1.05))
    wash(kit, (0, cy, 0.06), 24.0, 14.0, energy=0.35)
    lamps(kit, ((-10, -16.5), (10, -16.5), (-16, -9), (16, -9)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#E8C547"), (11, 0, "#2B2D33"), (20, 1, "#C9302C", "bus")])
