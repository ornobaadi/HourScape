"""Nassau: Government House.

Drawn from general knowledge of published photos, shapes and colours
only: the Georgian mansion (1801) on Mount Fitzwilliam painted flamingo
pink with white quoins, shutters and trim; a two-storey centre block
with a white columned portico and pediment, lower wings either side, a
hipped roof; the statue of Columbus on the broad stair below the front;
royal palms and bougainvillea on the slope, the pastel town around.
1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "nassau",
    "national_of": "BS",
    "title": "Government House",
    "places": ["nassau-bs"],
    "lat": 25.0753, "lon": -77.3426, "tz_hours": -5,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 3, 8),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    pink = kit.mat("flamingo_pink", "#E79AA6", 0.8)
    white = kit.mat("gh_white", "#F6F3EC", 0.6)
    roof = kit.mat("gh_roof", "#8E9298", 0.7)
    shutter = kit.mat("gh_shutter", "#5E8E6E", 0.7)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)

    # the hill: a raised lawn, the stair up the middle
    hz = 3.0
    kit.box("mount", (0, 8.0, 0), (40.0, 26.0, hz), kit.mat("mount_bank", "#7FA65E", 0.95), base=True)
    for k in range(6):
        kit.box("stair", (0, -5.0 - (k + 1) * 0.5 + 0.0, 0), (6.0, (k + 1) * 1.0, hz - k * 0.5), M.stone, base=True)
    # Columbus on his plinth halfway up
    kit.box("columbus_plinth", (0, -4.0, hz), (2.2, 2.2, 2.6), white, base=True)
    bronze = kit.mat("columbus_bronze", "#4E5C52", 0.4)
    kit.cyl("columbus", (0, -4.0, hz + 2.6 + 1.2), 0.6, 2.4, bronze, 10, r2=0.4)
    kit.ico("columbus_head", (0, -4.0, hz + 5.2), 0.38, bronze)

    # the house on top
    fy = 3.0
    z = hz
    kit.box("centre_block", (0, fy + 5.0, z), (14.0, 10.0, 9.0), pink, base=True)
    for sx in (-1, 1):
        kit.box("wing", (sx * 12.5, fy + 5.5, z), (11.0, 9.0, 6.0), pink, base=True)
        kit.prism("wing_roof", [(-5.7, -4.7), (5.7, -4.7), (5.7, 4.7), (-5.7, 4.7)], 2.0, roof,
                  loc=(sx * 12.5, fy + 5.5, z + 6.0), top_scale=0.35)
        for k in range(3):
            x = sx * (9.5 + k * 3.0)
            kit.box("wing_window", (x, fy + 0.95, z + 2.0), (1.1, 0.1, 2.2), M.window_glow, base=True)
            for o in (-0.8, 0.8):
                kit.box("shutter", (x + o, fy + 0.9, z + 2.0), (0.45, 0.1, 2.2), shutter, base=True)
    kit.prism("centre_roof", [(-7.4, -5.4), (7.4, -5.4), (7.4, 5.4), (-7.4, 5.4)], 2.6, roof,
              loc=(0, fy + 5.0, z + 9.0), top_scale=0.3)
    for sx in (-1, 1):   # white quoins on the corners
        kit.box("quoin", (sx * 6.9, fy + 0.1, z), (0.4, 0.4, 9.0), white, base=True)
    for row, zz in enumerate((z + 1.0, z + 5.4)):
        for x in (-5.0, -2.5, 2.5, 5.0):
            kit.box("window", (x, fy - 0.05, zz), (1.1, 0.1, 2.4), M.window_glow, base=True)
            for o in (-0.8, 0.8):
                kit.box("shutter", (x + o, fy - 0.1, zz), (0.45, 0.1, 2.4), shutter, base=True)
    # the portico: four columns and a pediment
    kit.box("portico_floor", (0, fy - 1.6, z), (6.0, 3.2, 0.4), white, base=True)
    for x in (-2.4, -0.8, 0.8, 2.4):
        kit.cyl("column", (x, fy - 2.8, z + 0.4 + 3.6), 0.3, 7.2, white, 12)
    kit.box("entablature", (0, fy - 1.6, z + 7.6), (6.2, 3.4, 0.8), white, base=True)
    kit.gable("pediment", (0, fy - 1.6, z + 8.4), 3.4, 6.2, 1.6, white, rot=(0, 0, math.pi / 2))
    kit.opening("door", (0, fy + 0.05, z), 1.6, 3.0, 0.15, M.window_glow, pointed=False)

    # palms and bougainvillea on the bank, the pastel town at the edges
    bloom = kit.mat("bougainvillea", "#C8387A", 0.8)
    for (x, y) in ((-10, -4.5), (-5, -4.6), (5, -4.6), (10, -4.5), (-15, -4.4), (15, -4.4)):
        kit.ico("bougainvillea", (x, y, hz - 0.2), 1.3, bloom, squash=0.6)
    for (x, y) in ((-9, -8), (9, -8), (-17, -7), (17, -7)):
        kit.palm(x, y, 1.1)
    kit.set_walls(["#F2C9B8", "#B9D7E3", "#F2D27A", "#C9E3C2", "#E7A9A0"])
    for (x, y, h) in ((-21.0, -12.0, 5.5), (21.0, -12.0, 5.5), (-14.0, 23.5, 8.0), (14.0, 23.5, 8.0)):
        kit.roofed(x, y, 7.0, 5.0, h, roof="hip", roof_h=1.2, roof_mat=roof)
    wash(kit, (0, fy + 4.0, z), 11.0, 12.0, energy=0.22)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-4, -10), (4, -10)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#E8C547"), (9, 0, "#3E78B8", "van"), (21, 1, "#C9302C")])
