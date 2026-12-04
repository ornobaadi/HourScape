"""Chicago: Willis Tower's stepped bundle of black tubes, the elevated
"L" train on its steel structure, river-front towers.

Proportions (Structurae, Designing Buildings; tube heights checked):
442 m (527 m to the antenna tips); nine 23 m square tubes in a 3x3
bundle, ending at floors 50, 66, 90 and 108 (two tubes reach the top),
black aluminium and bronze-tinted glass, two white antennas.
Scale: 1 unit = 8.2 m. Rights note: name and image are trademarks."""
import math

from cities._common import lamps

CITY = {
    "id": "chicago",
    "title": "Willis Tower",
    "places": ["chicago-us"],
    "lat": 41.8789,
    "lon": -87.6359,
    "tz_hours": -6,
    "north_deg": 0.0,
    "ortho_scale": 104,
    "target": (2.0, 0, 24),
}

S = 1 / 8.2


def build(kit):
    M, rnd = kit.M, kit.rnd
    black = kit.building_mat("willis_black", "#2A2B2F", pitch=0.9, floor=0.75)
    kit.set_walls(["#B9A68C", "#C9C3B6", "#8F98A6", "#D9D4CB", "#A9746A"])
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.water(-21.5, 4, 6, 44)              # the Chicago River on the left
    kit.box("ground", (4, 2, 0), (40, 38, 0.06), M.plaza, base=True)
    willis(kit, 4.0, 6.0, black)
    for x, y, w, h in [(-13, 18, 6, 22), (-13, 8, 6, 16), (16, 18, 6.5, 28), (18, 6, 5.5, 18), (16, -6, 5.5, 14),
                       (-10, -4, 5, 12)]:
        kit.building(x, y, w, w, h, rooftop_tank=0.3, stair_room=0.3)
    # the elevated "L": steel trestle along the front with a train
    for x in range(-24, 25, 4):
        kit.box("l_column", (x, -15.0, 0), (0.4, 0.4, 5.0), M.iron, base=True)
        kit.beam("l_brace", (x, -15.0, 2.0), (x + 4, -15.0, 5.0), 0.15, M.iron)
    kit.box("l_deck", (0, -15.0, 5.0), (52, 3.0, 0.6), M.iron, base=True)
    l_car = kit.mat("l_train", "#C9CED4", 0.4)
    for k in range(3):
        kit.box("l_car", (-10 + k * 5.4, -15.0, 5.6), (5.0, 2.4, 2.4), l_car, base=True)
        kit.box("l_windows", (-10 + k * 5.4, -15.0, 6.6), (4.6, 2.45, 0.8), kit.M.window_glow, base=True)
    lamps(kit, ((-14, -17.5), (2, -17.5), (16, -17.5)))
    kit.floodlight((12, -8, 0.6), (4, 6, 40), energy=12000, cone_deg=20)
    kit.vehicle(-12, -21.2, 0, "#F2C230", "taxi")
    kit.vehicle(10, -23.8, math.pi, "#3B4A5E", "bus")


def willis(kit, x, y, black):
    t = 23 * S
    # floors where each of the nine tubes stops (3x3 grid, row-major from -Y)
    # rows south -> north, columns west -> east. Two tubes stop at floor 50 (NW, SE),
    # two at 66 (NE, SW), three at 90 (N, E, S); the centre and west tubes reach 108.
    tops = [[66, 90, 50], [108, 108, 90], [50, 90, 66]]
    fh = 442 / 108
    for i in range(3):
        for j in range(3):
            h = tops[i][j] * fh * S
            cx, cy = x + (j - 1) * t, y + (i - 1) * t
            kit.box("tube", (cx, cy, 0), (t - 0.05, t - 0.05, h), black, base=True)
            kit.box("tube_band", (cx, cy, h - 0.6), (t + 0.02, t + 0.02, 0.5), kit.mat("mech_band", "#3A3B40", 0.5),
                    base=True)
    top = 108 * fh * S
    for dx in (-0.6, 0.6):
        kit.cyl("antenna", (x - t / 2 + dx, y, top + 4.0), 0.18, 8.0, kit.mat("antenna_white", "#EDEDED", 0.5), 8)
        kit.ico("antenna_beacon", (x - t / 2 + dx, y, top + 8.1), 0.18, kit.M.bulb)
    kit.box("skydeck_ledge", (x - 1.0, y - t / 2 - 0.25, 103 * fh * S), (1.2, 0.5, 0.9), kit.M.window_glow, base=True)
