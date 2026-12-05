"""San Jose (Costa Rica): the National Theatre.

Checked against Wikipedia (National Theatre of Costa Rica; 6 Dec 2026)
and its photo, shapes and colours only: a grey-cream neoclassical front
of paired columns over an arcaded ground floor, tall arched windows,
three allegorical statues standing on the centre of the parapet and a
dark grey-green roof behind; the open plaza before it paved in a black
and white chequer, a wrought-iron fence and lamps. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "san_jose",
    "national_of": "CR",
    "title": "National Theatre of Costa Rica",
    "places": ["san-jose-san-jose-cr"],
    "lat": 9.9334, "lon": -84.0773, "tz_hours": -6,
    "north_deg": 0.0,
    "ortho_scale": 92,
    "target": (0.0, 2, 8),
}


def statue(kit, x, y, z, mat):
    kit.cyl("statue_plinth", (x, y, z + 0.4), 0.6, 0.8, mat, 8)
    kit.cyl("statue_body", (x, y, z + 0.8 + 1.0), 0.45, 2.0, mat, 8, r2=0.3)
    kit.ico("statue_head", (x, y, z + 3.1), 0.32, mat)
    kit.beam("statue_arm", (x, y - 0.1, z + 2.4), (x + 0.4, y - 0.3, z + 3.6), 0.18, mat)


def build(kit):
    M, rnd = kit.M, kit.rnd
    stone = kit.mat("theatre_stone", "#D9D2C2", 0.8)
    trim = kit.mat("theatre_trim", "#C4BBA7", 0.85)
    roof = kit.mat("theatre_roof", "#4E5C57", 0.6)
    bronze = kit.mat("statue_bronze", "#C8C3B6", 0.6)
    black = kit.mat("chequer_black", "#2D2E31", 0.8)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plaza", (0, -8.0, 0), (36.0, 18.0, 0.06), kit.mat("chequer_white", "#E9E6DF", 0.8), base=True)
    for i in range(-8, 9):   # the chequer
        for j in range(-4, 4):
            if (i + j) % 2 == 0:
                kit.box("chequer", (i * 2.0, -8.0 + j * 2.0 + 1.0, 0.06), (2.0, 2.0, 0.02), black, base=True)

    # the theatre: front (-Y) at y = 1
    fy = 1.0
    kit.box("theatre", (0, fy + 9.0, 0.06), (26.0, 18.0, 10.0), stone, base=True)
    kit.box("theatre_cornice", (0, fy + 9.0, 10.06), (26.6, 18.6, 0.6), trim, base=True)
    kit.prism("theatre_roof", [(-13, -9), (13, -9), (13, 9), (-13, 9)], 3.2, roof, loc=(0, fy + 9.0, 10.66),
              top_scale=0.7)
    kit.box("fly_tower", (0, fy + 13.0, 10.66), (12.0, 8.0, 5.5), stone, base=True)
    kit.prism("fly_roof", [(-6, -4), (6, -4), (6, 4), (-6, 4)], 1.6, roof, loc=(0, fy + 13.0, 16.16), top_scale=0.6)
    # the centre frontispiece: arcade below, paired columns above, parapet with statues
    kit.box("frontispiece", (0, fy - 0.8, 0.06), (12.0, 1.6, 11.4), stone, base=True)
    for k in range(5):
        x = -4.8 + k * 2.4
        kit.opening("arcade", (x, fy - 1.55, 0.06), 1.7, 3.8, 0.2, M.window_glow, pointed=False)
        kit.opening("upper_window", (x, fy - 1.55, 5.4), 1.3, 3.4, 0.2, M.window_glow, pointed=False)
    for k in range(6):
        x = -5.6 + k * 2.24
        for o in (-0.3, 0.3):
            kit.cyl("column", (x + o, fy - 1.9, 4.8 + 2.4), 0.24, 4.8, trim, 10)
    kit.box("balcony", (0, fy - 1.2, 4.4), (12.6, 1.6, 0.4), trim, base=True)
    kit.box("entablature", (0, fy - 1.3, 9.6), (12.6, 2.4, 0.9), trim, base=True)
    kit.box("parapet", (0, fy - 0.8, 10.5), (12.0, 1.6, 1.0), stone, base=True)
    for k, x in enumerate((-2.6, 0.0, 2.6)):
        statue(kit, x, fy - 0.8, 11.5 + (0.6 if k == 1 else 0.0), bronze)
    for sx in (-1, 1):   # side bays with tall arched windows
        for k in range(3):
            x = sx * (7.6 + k * 1.9)
            kit.opening("side_window", (x, fy + 0.05, 1.0), 1.1, 3.0, 0.2, M.window_glow, pointed=False)
            kit.opening("side_window", (x, fy + 0.05, 5.4), 1.1, 3.0, 0.2, M.window_glow, pointed=False)

    # the iron fence along the plaza and the street blocks
    for k in range(19):
        x = -18.0 + k * 2.0
        kit.box("fence_post", (x, -16.8, 0.06), (0.15, 0.15, 1.6), M.iron, base=True)
    kit.box("fence_rail", (0, -16.8, 1.5), (36.0, 0.12, 0.12), M.iron, base=True)
    kit.set_walls(["#E6DCC8", "#D4C8B6", "#C8D2CE", "#E9D6C0"])
    for sx in (-1, 1):
        for (y, h) in ((-12.0, 7.0), (-4.0, 9.0), (5.0, 8.0), (14.0, 10.0)):
            kit.building(sx * 22.5, y, 6.0, 7.0, h, rooftop_tank=0.3, stair_room=0.2)
    for (x, y) in ((-16, -3), (16, -3), (-15, 20), (15, 20)):
        kit.tree(x, y, 0.9)
    wash(kit, (0, fy, 0.06), 15.0, 13.0, energy=0.4)
    lamps(kit, ((-13, -14.5), (13, -14.5), (-7, -14.5), (7, -14.5)))
    traffic(kit, [(-15, 0, "#E8C547"), (-2, 1, "#C9302C"), (12, 0, "#F2F0EA"), (21, 1, "#2B2D33")])
