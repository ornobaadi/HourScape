"""Nouakchott: the Saudi Mosque.

Drawn from general knowledge of published photos, shapes and colours
only: a big pale cream mosque of the 1970s with a white arcaded front,
two tall slender minarets with balconies and pointed caps flanking the
entrance and a low green dome over the prayer hall; sand-coloured
streets, low flat-roofed houses and a few palms of the Sahel city
around. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "nouakchott",
    "national_of": "MR",
    "title": "Saudi Mosque",
    "places": ["nouakchott-mr"],
    "lat": 18.0858, "lon": -15.9785, "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 3, 11),
}


def minaret(kit, x, y, white, green):
    kit.box("minaret_base", (x, y, 0.06), (3.0, 3.0, 7.0), white, base=True)
    kit.cyl("minaret_shaft", (x, y, 7.06 + 7.0), 1.05, 14.0, white, 8)
    for z in (13.0, 20.5):
        kit.cyl("minaret_balcony", (x, y, z), 1.6, 0.5, white, 8)
        kit.cyl("balcony_rail", (x, y, z + 0.5), 1.55, 0.5, green, 8)
    kit.cyl("minaret_lantern", (x, y, 21.06 + 1.4), 0.8, 2.8, white, 8)
    kit.cyl("minaret_cap", (x, y, 23.86 + 1.6), 0.95, 3.2, green, 8, r2=0.0)
    kit.cyl("minaret_crescent", (x, y, 27.8), 0.08, 1.0, kit.M.gold, 6)


def build(kit):
    M, rnd = kit.M, kit.rnd
    cream = kit.mat("mosque_cream", "#E2D2B2", 0.8)
    white = kit.mat("mosque_white", "#E8E2D6", 0.7)
    green = kit.mat("mosque_green", "#3B8A5E", 0.55)
    sand = kit.mat("sahel_sand", "#E3CC9C", 0.95)
    kit.diorama(52)
    kit.box("sand_ground", (0, 0, 0), (52, 52, 0.03), sand, base=True)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("forecourt", (0, -6.0, 0.05), (28.0, 14.0, 0.06), kit.mat("forecourt", "#D6C9AE", 0.9), base=True)

    fy = 1.0
    W, D = 22.0, 18.0
    kit.box("prayer_hall", (0, fy + D / 2, 0.06), (W, D, 8.0), cream, base=True)
    kit.box("hall_parapet", (0, fy + D / 2, 8.06), (W + 0.4, D + 0.4, 0.8), white, base=True)
    kit.cyl("dome_drum", (0, fy + D / 2 + 1.0, 8.86 + 0.8), 4.4, 1.6, white, 16)
    kit.dome("dome", (0, fy + D / 2 + 1.0, 10.46), 4.4, green, h=3.6, segs=16)
    kit.cyl("dome_finial", (0, fy + D / 2 + 1.0, 14.6), 0.1, 1.2, M.gold, 6)
    # the white arcade across the front
    kit.box("arcade", (0, fy - 1.6, 0.06), (W - 4.0, 3.2, 5.6), white, base=True)
    for k in range(7):
        x = -7.5 + k * 2.5
        kit.opening("arcade_arch", (x, fy - 3.15, 0.06), 1.8, 4.2, 0.3, M.window_glow if k == 3 else M.dark,
                    pointed=True)
    for k in range(4):   # windows on the camera-side wall
        y = fy + 3.0 + k * 3.8
        kit.opening("hall_window", (W / 2 - 0.05 + 0.1, y, 2.4), 1.4, 3.6, 0.2, M.window_glow, pointed=True,
                    rot=(0, 0, math.pi / 2))
    for sx in (-1, 1):
        minaret(kit, sx * (W / 2 - 1.0), fy - 1.6, white, green)

    # low flat-roofed houses of the town
    kit.set_walls(["#E9D9B8", "#DCC6A0", "#EFE4CF", "#D2B88E"])
    for (x, y, w, d, h) in ((-21.0, -11.0, 7, 6, 4.0), (21.0, -11.0, 7, 6, 4.5), (-21.0, -2.0, 7, 7, 5.0),
                            (21.0, -2.0, 7, 7, 4.0), (-20.0, 21.0, 9, 7, 5.0), (-7.0, 23.0, 9, 5, 4.0),
                            (7.0, 23.0, 9, 5, 4.5), (20.0, 21.0, 9, 7, 5.5)):
        kit.building(x, y, w, d, h, rooftop_tank=0.5, stair_room=0.4)
    for (x, y) in ((-16, -14), (16, -14), (-15, 11), (15, 13)):
        kit.palm(x, y, rnd.uniform(0.85, 1.0))
    wash(kit, (0, fy, 0.06), 24.0, 11.0, energy=0.4)
    lamps(kit, ((-9, -16.5), (9, -16.5), (-13, -6), (13, -6)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#C9C2B0", "van"), (10, 0, "#2B2D33"), (20, 1, "#E8C547")])
