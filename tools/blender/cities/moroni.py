"""Moroni, Comoros: the Old Friday Mosque on the harbour.

Drawn from general knowledge of published photos, shapes and colours
only: the Ancienne Mosquee du Vendredi (1427, rebuilt), a white
two-storey mosque on the edge of the old harbour, a front of round
arches on two levels, and a square white minaret with a crenellated
top and a small dome; the dark lava sea wall and the little dhow
harbour in front; the old Swahili town of coral-stone houses behind;
the broad cone of Mount Karthala on the skyline. 1 unit = 1.2 m."""
import math

from cities._common import hill, lamps

CITY = {
    "id": "moroni",
    "national_of": "KM",
    "title": "Old Friday Mosque",
    "places": ["moroni-km"],
    "lat": -11.7022, "lon": 43.2551, "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 4, 10),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("moroni_white", "#F1EEE6", 0.65)
    lava = kit.mat("lava_wall", "#3A3836", 0.9)
    sea = kit.mat("moroni_sea", "#2B8FB2", 0.12)
    kit.diorama(52)
    kit.box("harbour", (0, -19.0, 0), (52, 14.0, 0.07), sea, base=True)
    kit.box("sea_wall", (0, -11.6, 0), (52, 1.2, 1.4), lava, base=True)
    kit.box("waterfront", (0, 7.5, 0), (52, 37.0, 1.4), kit.mat("lava_paving", "#58534E", 0.9), base=True)
    G = 1.4
    hill(kit, "karthala", 2.0, 24.0, 30.0, 4.0, 18.0, kit.mat("karthala", "#4F6A48", 0.95), rough=0.08, top=0.2,
         power=1.6)

    # the mosque: two storeys of arches facing the harbour, minaret at the right
    fy, W, D = -4.0, 18.0, 10.0
    kit.box("mosque", (0, fy + D / 2, G), (W, D, 8.5), white, base=True)
    kit.box("parapet", (0, fy + D / 2, G + 8.5), (W + 0.2, D + 0.2, 0.5), white, base=True)
    for k in range(int(W / 1.2)):
        kit.box("crenel", (-W / 2 + 0.6 + k * 1.2, fy + 0.0, G + 9.0), (0.6, 0.3, 0.5), white, base=True)
    for row, z in enumerate((G, G + 4.3)):
        for k in range(7):
            x = -7.8 + k * 2.6
            kit.opening("arcade", (x, fy + 0.05, z + 0.3), 1.8, 3.4, 0.2,
                        M.dark if row == 0 else M.window_glow, pointed=False)
    kit.box("floor_band", (0, fy - 0.1, G + 4.0), (W, 0.2, 0.3), kit.mat("band", "#DCD6C8", 0.8), base=True)
    mx, my = W / 2 - 1.5, fy + 2.5
    kit.box("minaret", (mx, my, G), (3.2, 3.2, 16.0), white, base=True)
    kit.box("minaret_gallery", (mx, my, G + 16.0), (3.8, 3.8, 0.5), white, base=True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.box("minaret_crenel", (mx + sx * 1.5, my + sy * 1.5, G + 16.5), (0.6, 0.6, 0.9), white, base=True)
    kit.box("minaret_top", (mx, my, G + 16.5), (2.0, 2.0, 2.2), white, base=True)
    kit.dome("minaret_dome", (mx, my, G + 18.7), 1.1, white, h=1.3, segs=12)
    kit.cyl("crescent_pole", (mx, my, G + 20.4), 0.06, 0.8, M.gold, 6)
    for z in (6.0, 11.0):
        kit.opening("minaret_window", (mx, my - 1.55, G + z), 0.7, 1.6, 0.15, M.window_glow, pointed=False)

    # the old town behind: coral-stone houses
    kit.set_walls(["#E9E2D2", "#D9CDB6", "#F2EEE4", "#CFC3AA"])
    for (x, y, h) in ((-19.0, -2.0, 6.0), (-13.0, 0.0, 7.0), (14.0, 9.0, 6.5), (-20.0, 7.0, 7.5), (-13.0, 10.0, 6.0),
                      (19.0, 2.0, 6.0), (20.0, 11.0, 7.0), (-6.0, 13.0, 6.5), (6.0, 13.5, 6.0)):
        e = kit.empty("old_house", (x, y, G))
        kit.box("house", (0, 0, 0), (5.2, 5.2, h), rnd.choice(M.buildings), e, base=True)
        kit.box("house_parapet", (0, 0, h), (5.4, 5.4, 0.4), M.stone, e, base=True)
        kit.box("house_window", (0, -2.65, h * 0.5), (1.0, 0.1, 1.4), M.window_glow, e, base=True)
    # dhows and boats in the harbour
    for (x, y, yaw, c) in ((-14.0, -16.0, 0.3, "#F2F0EA"), (-4.0, -17.5, -0.2, "#3E78B8"), (8.0, -16.5, 0.1, "#E8C547"),
                           (16.0, -19.0, 0.4, "#F2F0EA")):
        kit.boat(x, y, yaw, 5.0, c, cabin=False)
    for (x, y) in ((-23, -8), (-9, -8), (11, -8), (23, -8)):
        kit.palm(x, y, rnd.uniform(0.95, 1.1))
    for (x, y) in ((-16, -9.5), (-4, -9.5), (6, -9.5), (16, -9.5)):
        kit.lamp(x, y, height=G + 4.0)
    for ang in (-120, -60):
        a = math.radians(ang)
        kit.floodlight((math.cos(a) * 18, fy + math.sin(a) * 18, 2.0), (0, fy, 7.0), energy=3000, cone_deg=45)
