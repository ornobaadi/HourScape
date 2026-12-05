"""Nicosia: the Selimiye Mosque, once the cathedral of Saint Sophia.

Checked against Wikipedia (Selimiye Mosque, Nicosia; 6 Dec 2026), shapes
and colours only: a honey-coloured Gothic cathedral with a deep three-arched
west porch under a big traceried window, two squat unfinished towers on
the west front each carrying a slim white Ottoman minaret with a pointed
cap; a flat-roofed nave buttressed along its sides; the old town of
pale houses with red tile roofs around it. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "nicosia",
    "national_of": "CY",
    "title": "Selimiye Mosque",
    "places": ["nicosia-cy"],
    "lat": 35.1764, "lon": 33.3644, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 2, 11),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    honey = kit.mat("selimiye_stone", "#D9B984", 0.85)
    honey_dk = kit.mat("selimiye_stone_dk", "#C3A170", 0.9)
    minaret = kit.mat("minaret_white", "#F1EEE6", 0.6)
    cap = kit.mat("minaret_cap", "#8D9AA3", 0.5)
    tile = kit.mat("cyprus_tile", "#B9583A", 0.8)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("square", (0, -9.0, 0), (30.0, 18.0, 0.06), kit.mat("square_paving", "#D8CBB2", 0.9), base=True)

    # nave and aisles running back from the west front (front faces -Y)
    fy = -2.0           # line of the west front
    L, W = 22.0, 14.0
    kit.box("aisles", (0, fy + L / 2, 0.06), (W, L, 8.0), honey, base=True)
    kit.box("nave", (0, fy + L / 2 + 0.5, 0.06), (7.0, L - 1.0, 12.0), honey, base=True)
    kit.box("nave_roof", (0, fy + L / 2 + 0.5, 12.06), (7.4, L - 0.6, 0.4), honey_dk, base=True)
    kit.box("aisle_roof", (0, fy + L / 2, 8.06), (W + 0.4, L + 0.2, 0.3), honey_dk, base=True)
    for k in range(5):   # flying buttresses down the camera-side (+X) aisle
        y = fy + 3.0 + k * 4.2
        kit.box("buttress", (W / 2 + 0.5, y, 0.06), (1.0, 0.9, 7.0), honey_dk, base=True)
        kit.beam("flyer", (W / 2 + 0.5, y, 7.0), (3.6, y, 10.8), 0.6, honey_dk)
        kit.opening("aisle_window", (W / 2 - 0.05 + 0.1, y + 2.1, 2.2), 1.4, 4.2, 0.2, M.window_glow,
                    rot=(0, 0, math.pi / 2))
        kit.opening("clerestory", (3.55, y + 2.1, 8.8), 1.2, 2.6, 0.2, M.window_glow, rot=(0, 0, math.pi / 2))

    # the west front: two squat towers, the porch and the great window
    kit.box("west_front", (0, fy, 0.06), (W, 1.6, 12.5), honey, base=True)
    for sx in (-1, 1):
        tx = sx * 5.2
        kit.box("west_tower", (tx, fy - 0.2, 0.06), (4.2, 4.2, 14.5), honey, base=True)
        kit.box("tower_top", (tx, fy - 0.2, 14.56), (4.6, 4.6, 0.5), honey_dk, base=True)
        # the minaret on each tower: balconied white shaft, pointed grey cap
        kit.cyl("minaret_base", (tx, fy - 0.2, 15.06 + 0.8), 1.2, 1.6, minaret, 8)
        kit.cyl("minaret_shaft", (tx, fy - 0.2, 16.66 + 5.0), 0.75, 10.0, minaret, 12)
        kit.cyl("minaret_balcony", (tx, fy - 0.2, 23.0), 1.15, 0.45, minaret, 12)
        kit.cyl("minaret_upper", (tx, fy - 0.2, 23.2 + 1.6), 0.62, 3.2, minaret, 12)
        kit.cyl("minaret_cap", (tx, fy - 0.2, 26.4 + 1.9), 0.72, 3.8, cap, 12, r2=0.0)
        kit.cyl("minaret_finial", (tx, fy - 0.2, 30.4), 0.07, 0.8, M.gold, 6)
    # the deep porch of three pointed arches
    kit.box("porch", (0, fy - 2.6, 0.06), (8.0, 3.4, 6.6), honey, base=True)
    for k in (-1, 0, 1):
        kit.opening("porch_arch", (k * 2.6, fy - 4.25, 0.06), 2.0, 5.2, 0.4, M.dark)
    kit.opening("great_window", (0, fy - 0.75, 7.4), 4.2, 4.8, 0.2, M.window_glow)
    kit.gable("front_gable", (0, fy, 12.56), 1.6, 6.4, 2.0, honey, rot=(0, 0, math.pi / 2))

    # the old town: pale houses, red tile roofs
    kit.set_walls(["#EFE6D3", "#E6D7BC", "#F3EEE4", "#DCC9A8"])
    for (x, y, w, d, h) in ((-19.5, -11.0, 8, 6, 6.0), (-19.5, -3.0, 8, 6, 7.0), (-19.0, 6.0, 9, 7, 6.0),
                            (19.5, -11.0, 8, 6, 6.5), (19.5, -2.5, 8, 6, 5.5), (19.0, 8.0, 8, 7, 7.0),
                            (-17.0, 18.5, 10, 7, 6.5), (17.0, 20.0, 10, 6, 6.0)):
        kit.roofed(x, y, w, d, h, "hip", roof_h=1.8, roof_mat=tile)
    for (x, y) in ((-12, -13), (12, -13), (-12, -5), (12, 21)):
        kit.palm(x, y, rnd.uniform(0.85, 1.0))
    wash(kit, (0, fy, 0.06), 20.0, 10.0, energy=0.45)
    lamps(kit, ((-10, -16.5), (10, -16.5), (-14, -7.5), (14, -7.5)))
    traffic(kit, [(-16, 0, "#E7E2D6"), (-3, 1, "#2E5E9E"), (13, 0, "#C9302C", "bus")])
