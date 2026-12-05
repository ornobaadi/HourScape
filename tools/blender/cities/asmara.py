"""Asmara: the Fiat Tagliero Building.

Checked against Wikipedia (Fiat Tagliero Building; 6 Dec 2026) and its
photo, shapes and colours only: a white Futurist filling station of 1938
built like an aeroplane, a rounded central office block with ribbon
windows under a tall tower that carries a slim vertical sign, and two
long thin concrete wings cantilevered out on either side over the
forecourt with no supports; palms and pastel Italian-era blocks around.
1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "asmara",
    "national_of": "ER",
    "title": "Fiat Tagliero Building",
    "places": ["asmara-er"],
    "lat": 15.3333, "lon": 38.9333, "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 2, 7),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("tagliero_white", "#F3F1EC", 0.55)
    band = kit.mat("tagliero_band", "#3E5A73", 0.4)
    red = kit.mat("fiat_red", "#B8242B", 0.5)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("forecourt", (0, -4.0, 0), (40.0, 24.0, 0.06), kit.mat("forecourt", "#D7D2C8", 0.9), base=True)

    cx, cy = 0.0, 4.0
    # the central block: rounded ends (a stadium plan) with ribbon windows
    kit.lathe("office", [(1.0, 0), (1.0, 5.6), (0, 5.6)], white, 24, loc=(cx, cy, 0.06), sx=6.0, sy=4.0)
    for z in (1.4, 3.8):
        kit.lathe("ribbon", [(1.0, 0), (1.0, 0.9), (0, 0.9)], band, 24, loc=(cx, cy, z), sx=6.05, sy=4.05)
    kit.lathe("office_lid", [(1.0, 0), (1.0, 0.45), (0, 0.45)], white, 24, loc=(cx, cy, 5.66), sx=6.6, sy=4.5)
    # the tower and its vertical sign fin
    kit.box("tower", (cx, cy + 1.0, 6.1), (3.0, 3.0, 9.0), white, base=True)
    kit.box("tower_band", (cx, cy + 1.0, 13.0), (3.2, 3.2, 0.8), band, base=True)
    kit.box("sign_fin", (cx, cy - 0.9, 6.1), (0.5, 1.0, 13.0), white, base=True)
    for k in range(4):   # the four red letters down the fin
        kit.box("sign_letter", (cx, cy - 1.45, 15.4 - k * 2.2), (0.55, 0.12, 1.6), red, base=True)
    kit.cyl("tower_spike", (cx, cy + 1.0, 15.1 + 2.5), 0.25, 5.0, white, 8, r2=0.03)

    # the wings: long thin slabs cantilevered from the block, tapering out
    for sx in (-1, 1):
        kit.prism("wing", [(0, -4.6), (sx * 15.0, -1.6), (sx * 15.0, 1.6), (0, 4.6)] if sx > 0 else
                  [(0, 4.6), (-15.0, 1.6), (-15.0, -1.6), (0, -4.6)], 0.45, white, loc=(cx + sx * 5.0, cy, 4.6))
        kit.box("wing_edge", (cx + sx * 20.0, cy, 4.45), (0.4, 3.4, 0.75), white, base=True)
    # pumps on the forecourt under the wings
    for x in (-9.0, -5.0, 5.0, 9.0):
        kit.box("pump", (x, cy - 1.0, 0.06), (0.8, 0.6, 1.8), red, base=True)

    kit.set_walls(["#F0E2C4", "#E7C9B0", "#D7E2D2", "#F1D9A6"])
    for (x, y, w, d, h) in ((-20.0, 18.0, 10.0, 7.0, 9.0), (-6.0, 20.0, 9.0, 6.0, 7.0), (8.0, 20.0, 9.0, 6.0, 8.0),
                            (20.0, 18.0, 10.0, 7.0, 10.0)):
        kit.building(x, y, w, d, h, rooftop_tank=0.2, stair_room=0.2)
    for x in (-22, -16, 16, 22):
        kit.palm(x, -12.0, rnd.uniform(0.9, 1.05))
    for x in (-22, 22):
        kit.palm(x, 6.0, 0.95)
    wash(kit, (cx, cy, 0.06), 15.0, 10.0, energy=0.35)
    lamps(kit, ((-10, -16.5), (10, -16.5), (-14, 10.5), (14, 10.5)))
    traffic(kit, [(-15, 0, "#E8C547"), (-1, 1, "#F2F0EA"), (12, 0, "#2E5E9E"), (20, 1, "#C9302C")])
    kit.vehicle(-7.0, cy - 3.0, 0, "#8C2B2B")
