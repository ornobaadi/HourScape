"""Ljubljana: the Franciscan Church and the Triple Bridge.

Drawn from general knowledge of published photos, shapes and colours
only: the salmon-pink Baroque front of the Franciscan Church of the
Annunciation with white pilasters, a curved gable and a statue on top,
on Preseren Square; in front, the three bridges side by side over the
green Ljubljanica, white stone with rows of balusters and lamps; the
statue of the poet Preseren. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "ljubljana",
    "national_of": "SI",
    "title": "Triple Bridge",
    "places": ["ljubljana-si"],
    "lat": 46.0513, "lon": 14.5061, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (1.0, 2, 9),
}


def bridge(kit, x, y0, y1, w, z, stone, rail):
    kit.box("bridge_deck", (x, (y0 + y1) / 2, z), (w, y1 - y0, 0.7), stone, base=True)
    kit.box("bridge_pier", (x, (y0 + y1) / 2, 0.0), (w * 0.7, 2.2, z), stone, base=True)
    for sx in (-1, 1):
        kit.box("bridge_rail", (x + sx * (w / 2 - 0.2), (y0 + y1) / 2, z + 0.7), (0.4, y1 - y0, 0.25), rail, base=True)
        n = int((y1 - y0) / 0.7)
        for i in range(n):
            kit.cyl("baluster", (x + sx * (w / 2 - 0.2), y0 + 0.35 + i * 0.7, z + 0.7 + 0.5), 0.13, 1.0, rail, 6)
        kit.box("bridge_handrail", (x + sx * (w / 2 - 0.2), (y0 + y1) / 2, z + 1.7), (0.45, y1 - y0, 0.2), rail,
                base=True)


def build(kit):
    M = kit.M
    pink = kit.mat("franciscan_pink", "#D9837A", 0.8)
    white = kit.mat("franciscan_white", "#F2EEE6", 0.7)
    stone = kit.mat("bridge_stone", "#E8E3D6", 0.8)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # the river crosses the tile along X, sunk between embankments
    kit.box("ljubljanica", (0, -9.0, -0.05), (52, 9, 0.1), kit.mat("ljubljanica", "#4E7F6A", 0.12), base=True)
    for y in (-13.8, -4.2):
        kit.box("embankment", (0, y, 0.0), (52, 0.6, 1.4), M.stone, base=True)
    kit.box("preseren_square", (0, 5.0, 0), (52, 18, 0.06), kit.mat("square_paving", "#D5CDBF", 0.9), base=True)
    # the three bridges fanning out
    bridge(kit, 0.0, -14.2, -3.8, 5.0, 1.4, stone, white)
    for sx in (-1, 1):
        bridge(kit, sx * 4.6, -14.2, -3.8, 2.6, 1.4, stone, white)
    for x in (-5.8, 0, 5.8):
        kit.lamp(x, -3.4, height=4.0)

    # the Franciscan church across the square
    cx, cy = -2.0, 13.0
    kit.box("church_nave", (cx, cy + 4, 0.06), (13, 12, 12.0), pink, base=True)
    kit.box("church_front", (cx, cy - 2.6, 0.06), (14, 1.6, 15.0), pink, base=True)
    for x in (-6.2, -2.4, 2.4, 6.2):
        kit.box("pilaster", (cx + x, cy - 3.45, 0.06), (0.9, 0.2, 14.0), white, base=True)
    kit.box("front_cornice", (cx, cy - 3.0, 10.0), (14.6, 2.4, 0.6), white, base=True)
    kit.prism("front_gable", [(-5.5, 0), (5.5, 0), (4.0, 2.8), (0, 4.4), (-4.0, 2.8)], 1.6, pink,
              loc=(cx, cy - 1.8, 15.06), rot=(math.pi / 2, 0, 0))
    kit.cyl("gable_statue", (cx, cy - 2.6, 19.46 + 1.0), 0.4, 2.0, white, 8, r2=0.25)
    kit.opening("church_door", (cx, cy - 3.35, 0.06), 2.4, 4.6, 0.12, M.dark, pointed=False)
    for sx in (-1, 1):
        kit.opening("front_niche", (cx + sx * 4.3, cy - 3.37, 6.0), 1.2, 2.8, 0.1, white, pointed=False)
    kit.opening("front_window", (cx, cy - 3.37, 11.4), 1.6, 2.6, 0.1, M.window_glow, pointed=False)
    wash(kit, (cx, cy, 0), 20.0, 8.0, energy=0.9)
    # the Preseren statue on the square
    kit.box("preseren_plinth", (9.0, 2.0, 0.06), (2.4, 2.4, 3.0), M.stone, base=True)
    kit.cyl("preseren", (9.0, 2.0, 4.3), 0.5, 2.6, kit.mat("preseren_bronze", "#4D5A4C", 0.4), 8, r2=0.35)
    # old town fronts either side
    for sx in (-1, 1):
        for k in range(2):
            x = sx * (13.5 + k * 7.0)
            col = ["#F1E3B6", "#E6DCC6", "#C9D6C3", "#F0D2B4"][k + (sx > 0) * 2]
            kit.roofed(x, 15.0, 6.6, 10, kit.rnd.uniform(10, 13), "mansard", roof_h=2.0, roof_mat=M.terracotta)
    lamps(kit, ((-14, -16.5), (14, -16.5)))
    traffic(kit, [(-15, 0, "#E7E2D6"), (3, 1, "#2B2D33"), (17, 0, "#2E7DD1", "bus")])
