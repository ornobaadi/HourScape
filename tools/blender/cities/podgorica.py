"""Podgorica: the Millennium Bridge over the Moraca.

Checked against Wikipedia (Millennium Bridge, Podgorica; 6 Dec 2026),
shapes and colours only: a white cable-stayed road bridge whose single
tall pylon leans back from the river, a fan of stays carrying the deck
across the green Moraca and a second fan of back stays anchored behind;
low riverside parks and blocks of the new town around it. The span is
shortened for the tile. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "podgorica",
    "national_of": "ME",
    "title": "Millennium Bridge",
    "places": ["podgorica-me"],
    "lat": 42.4415, "lon": 19.2531, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (0.0, 0, 11),
}

DECK = 2.2


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("bridge_white", "#F1F1EE", 0.5)
    cable = kit.mat("bridge_cable", "#D8DADC", 0.4)
    river = kit.mat("moraca_water", "#3F8E8A", 0.15)
    bank = kit.mat("river_bank", "#B8B2A2", 0.95)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("river", (0, 2.0, 0), (52, 14.0, 0.07), river, base=True)
    for sy in (-1, 1):
        kit.box("river_wall", (0, 2.0 + sy * 7.4, 0), (52, 0.8, 0.5), bank, base=True)

    # deck along Y across the river, with ramps down to the streets
    kit.box("deck", (0, 2.0, DECK), (5.4, 30.0, 0.6), white, base=True)
    kit.box("deck_road", (0, 2.0, DECK + 0.6), (3.8, 30.0, 0.06), M.road, base=True)
    for sx in (-1, 1):
        kit.box("deck_rail", (sx * 2.55, 2.0, DECK + 0.6), (0.18, 30.0, 0.9), cable, base=True)
    for y0, y1 in ((-13.0, -18.0), (17.0, 22.0)):
        kit.beam("ramp", (0, y0, DECK + 0.3), (0, y1, 0.3), 5.4, white, d=0.6)
    for y in (-11.0, 15.0):
        kit.box("bridge_pier", (0, y, 0), (3.0, 1.4, DECK), white, base=True)

    # the leaning pylon on the near bank, beside the deck, and its two fans
    px = -5.0
    foot = (px, -9.0, 0.0)
    top = (px, -14.0, 36.0)
    kit.beam("pylon", foot, top, 1.6, white, d=2.4)
    kit.box("pylon_base", (px, -9.0, 0), (3.4, 3.4, 1.2), white, base=True)
    for k in range(9):   # forward fan over the river to the deck's edge
        t = k / 8
        a = (px, top[1] + 0.4 + t * 0.2, top[2] - 1.0 - t * 6.0)
        kit.beam("stay", a, (-2.6, -6.0 + t * 20.0, DECK + 0.6), 0.14, cable)
    for k in range(4):   # back stays to a ground anchor behind the pylon
        a = (px, top[1] - 0.4, top[2] - 1.0 - k * 2.0)
        kit.beam("back_stay", a, (px - 1.5 + k * 1.0, -16.6, 0.8), 0.14, cable)
    kit.box("anchor", (px, -16.6, 0), (5.0, 1.6, 0.9), white, base=True)

    # riverside parks and blocks of the new town
    kit.set_walls(["#E9E3D6", "#D8CDB9", "#C9D2D6", "#E5D7C3", "#D3C9C0"])
    for (x, y, w, d, h) in ((-17, 15.5, 9, 6, 11), (-6.5, 16.5, 6, 6, 8), (8.5, 16.5, 6, 6, 9),
                            (18, 15.5, 9, 6, 13), (-19, -11.5, 8, 6, 7), (19, -11.5, 8, 6, 9)):
        kit.building(x, y, w, d, h, rooftop_tank=0.3, stair_room=0.3)
    for x in (-21, -13, -7, 7, 13, 22):
        kit.tree(x, -6.2, rnd.uniform(0.75, 0.9))
    for x in (-22, -11, 12, 23):
        kit.tree(x, 10.6, rnd.uniform(0.75, 0.9))
    kit.boat(-12, 0.0, 0.1, 4.5, "#E8D44D")
    lamps(kit, ((-10, -16.5), (10, -16.5), (-12, 11.5), (12, 11.5)))
    for x, col in ((-1.0, "#E7E2D6"), (1.0, "#2B2D33")):
        kit.vehicle(x, -2.0 if x < 0 else 7.0, math.pi / 2 if x < 0 else -math.pi / 2, col, z=DECK + 0.66)
    traffic(kit, [(-17, 0, "#2E5E9E"), (9, 1, "#F2F0EA"), (19, 0, "#C9302C", "bus")])
