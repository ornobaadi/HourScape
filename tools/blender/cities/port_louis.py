"""Port Louis: Government House and the Place d'Armes.

Drawn from general knowledge of published photos, shapes and colours
only (Aapravasi Ghat checked on Wikipedia 6 Dec 2026 and set aside as too
low to read on a tile): the French colonial Government House of the
1730s, a grey basalt ground floor with arches under a white wooden upper
veranda of slender columns and a hipped roof, the statue of Queen
Victoria in front, and the Place d'Armes, a wide promenade running down
to the harbour between double rows of tall royal palms. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "port_louis",
    "national_of": "MU",
    "title": "Government House",
    "places": ["port-louis-mu"],
    "lat": -20.1619, "lon": 57.5012, "tz_hours": 4,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 3, 8),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    basalt = kit.mat("basalt", "#5E6166", 0.9)
    white = kit.mat("veranda_white", "#F5F4EF", 0.6)
    wall = kit.mat("house_wall", "#EDE6D3", 0.8)
    roof = kit.mat("house_roof", "#5B6E6A", 0.65)
    bronze = kit.mat("statue_bronze", "#4E5C52", 0.4)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("promenade", (0, -6.0, 0), (12.0, 24.0, 0.06), M.plaza, base=True)

    fy = 7.0
    W, D = 26.0, 10.0
    # ground floor: grey basalt with an arcade
    kit.box("ground_floor", (0, fy + D / 2, 0.06), (W, D, 5.0), basalt, base=True)
    for k in range(9):
        x = -11.2 + k * 2.8
        kit.opening("ground_arch", (x, fy + 0.05, 0.06), 1.8, 3.8, 0.3, M.window_glow if k == 4 else M.dark,
                    pointed=False)
    # upper floor behind its white wooden veranda
    kit.box("upper_floor", (0, fy + D / 2 + 0.6, 5.06), (W, D - 1.2, 4.6), wall, base=True)
    kit.box("veranda_floor", (0, fy + 0.6, 5.06), (W + 0.4, 1.6, 0.3), white, base=True)
    for k in range(14):
        x = -12.8 + k * 25.6 / 13
        kit.cyl("veranda_column", (x, fy - 0.1, 5.36 + 2.1), 0.13, 4.2, white, 8)
    kit.box("veranda_rail", (0, fy - 0.1, 6.3), (W, 0.1, 0.1), white, base=True)
    for k in range(9):
        kit.box("upper_window", (-11.2 + k * 2.8, fy + 1.15, 6.0), (1.2, 0.12, 2.8), M.window_glow, base=True)
    kit.prism("roof", [(-W / 2 - 0.8, -D / 2 - 1.4), (W / 2 + 0.8, -D / 2 - 1.4), (W / 2 + 0.8, D / 2 + 0.6),
                       (-W / 2 - 0.8, D / 2 + 0.6)], 4.0, roof, loc=(0, fy + D / 2, 9.66), top_scale=0.4)
    kit.box("flagpole", (0, fy + 3.0, 13.6), (0.15, 0.15, 3.5), M.pole, base=True)
    kit.box("flag", (0.8, fy + 3.0, 16.0), (1.6, 0.06, 1.0), kit.mat("mu_flag", "#C8302F", 0.7), base=True)

    # Queen Victoria on her pedestal in front
    vy = fy - 5.5
    kit.box("victoria_plinth", (0, vy, 0.06), (2.8, 2.8, 3.2), kit.mat("plinth_stone", "#C9C3B6", 0.7), base=True)
    kit.cyl("victoria_robe", (0, vy, 3.26 + 1.3), 1.0, 2.6, bronze, 12, r2=0.55)
    kit.ico("victoria_head", (0, vy, 6.1), 0.42, bronze)
    kit.cyl("victoria_crown", (0, vy, 6.6), 0.3, 0.3, bronze, 8)

    # the double rows of royal palms down the Place d'Armes
    for k in range(4):   # stop short of Queen Victoria so she stays in view
        y = -15.0 + k * 3.6
        for x in (-8.5, -5.5, 5.5, 8.5):
            kit.palm(x, y, 1.2 + rnd.uniform(0.0, 0.1), lean=0.02)
    kit.set_walls(["#E6DCC9", "#D3CBBF", "#E9D7B9", "#CBD3CE"])
    for sx in (-1, 1):
        for (y, h) in ((-12.0, 8.0), (-3.0, 10.0), (19.0, 12.0)):
            kit.building(sx * 20.0, y, 9.0, 7.0, h, rooftop_tank=0.4, stair_room=0.3)
    wash(kit, (0, fy, 0.06), 12.0, 13.0, energy=0.35)
    lamps(kit, ((-12, -16.5), (12, -16.5), (-12, 2), (12, 2)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#2E5E9E"), (10, 0, "#C9302C", "bus"), (21, 1, "#E8C547")])
