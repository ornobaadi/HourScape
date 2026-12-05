"""Tegucigalpa: the Cathedral of St Michael the Archangel (1782).

Reference: Wikipedia (Tegucigalpa Cathedral; 6 Dec 2026) and general
knowledge of published photos, shapes and colours only: a white
colonial baroque church, an ornate carved front between two squat bell
towers with small domes, a large tiled dome over the crossing; Plaza
Central in front with the equestrian statue of Francisco Morazan,
palms and benches. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "tegucigalpa",
    "national_of": "HN",
    "title": "Tegucigalpa Cathedral",
    "places": ["tegucigalpa-hn"],
    "lat": 14.1058, "lon": -87.2045, "tz_hours": -6,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (1.0, 0, 10),
}


def build(kit):
    M = kit.M
    white = kit.mat("cathedral_white", "#F3EFE4", 0.75)
    carve = kit.mat("cathedral_carving", "#E2D7BE", 0.8)
    dome_tile = kit.mat("dome_tile", "#B8613E", 0.6)
    bronze = kit.mat("morazan_bronze", "#4E4232", 0.4)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plaza_central", (0, -9.5, 0), (46, 15, 0.06), M.plaza, base=True)

    cx, cy = 0.0, 8.0
    kit.box("nave", (cx, cy + 2, 0.0), (12, 22, 10.0), white, base=True)
    kit.gable("nave_roof", (cx, cy + 2, 10.0), 12.4, 22.4, 2.4, dome_tile, rot=(0, 0, math.pi / 2))
    kit.box("front", (cx, cy - 8.4, 0.0), (13, 1.6, 13.0), white, base=True)
    kit.box("front_carving", (cx, cy - 9.25, 1.0), (6.5, 0.2, 11.0), carve, base=True)
    kit.opening("main_door", (cx, cy - 9.33, 0.0), 2.6, 4.8, 0.12, M.dark, pointed=False)
    kit.opening("choir_window", (cx, cy - 9.36, 7.5), 1.4, 2.4, 0.1, M.window_glow, pointed=False)
    kit.prism("front_crest", [(-4, 0), (4, 0), (2.5, 2.0), (0, 2.8), (-2.5, 2.0)], 1.6, white,
              loc=(cx, cy - 7.6, 13.0), rot=(math.pi / 2, 0, 0))
    for sx in (-1, 1):
        tx = cx + sx * 8.4
        kit.box("tower", (tx, cy - 7.8, 0.0), (4.2, 4.2, 13.5), white, base=True)
        kit.box("belfry", (tx, cy - 7.8, 13.5), (3.4, 3.4, 3.2), white, base=True)
        kit.opening("belfry_arch", (tx, cy - 9.47, 13.9), 1.4, 2.4, 0.12, M.dark, pointed=False)
        kit.box("belfry_cornice", (tx, cy - 7.8, 16.7), (3.8, 3.8, 0.4), carve, base=True)
        kit.dome("tower_dome", (tx, cy - 7.8, 17.1), 1.7, white, h=2.0)
        kit.cyl("tower_cross", (tx, cy - 7.8, 19.1 + 0.6), 0.08, 1.2, M.iron, 6)
    # the crossing dome
    kit.cyl("dome_drum", (cx, cy + 6, 10.0 + 1.6), 4.2, 3.2, white, 16)
    kit.dome("crossing_dome", (cx, cy + 6, 13.2), 4.4, dome_tile, h=4.6)
    kit.cyl("lantern", (cx, cy + 6, 17.8 + 0.8), 0.8, 1.6, white, 8)
    kit.dome("lantern_cap", (cx, cy + 6, 19.4), 0.9, dome_tile, h=0.9)
    wash(kit, (cx, cy - 2, 0), 20.0, 12.0, energy=1.0)
    # Morazan on horseback in the plaza
    kit.box("statue_plinth", (6, -10, 0.06), (2.6, 4.0, 3.2), kit.mat("plinth_grey", "#9A958B", 0.7), base=True)
    kit.cyl("horse_body", (6, -10, 4.7), 0.7, 3.0, bronze, 8, rot=(math.pi / 2, 0, 0))
    kit.beam("horse_neck", (6, -11.4, 5.0), (6, -12.1, 6.2), 0.55, bronze)
    for ly in (-11.0, -9.0):
        for lx in (-0.35, 0.35):
            kit.beam("horse_leg", (6 + lx, ly, 4.5), (6 + lx, ly, 3.26), 0.28, bronze)
    kit.cyl("rider", (6, -10.1, 6.0), 0.42, 1.7, bronze, 8, r2=0.3)
    kit.ico("rider_hat", (6, -10.1, 7.0), 0.4, bronze)
    for x, y in ((-18, -12), (-12, -6), (16, -5), (19, -13), (-20, 4), (20, 4)):
        kit.palm(x, y, 1.0)
    for sx in (-1, 1):
        kit.building(sx * 20.5, 14, 9, 10, 9.0, rooftop_tank=0.2, stair_room=0.0)
    lamps(kit, ((-6, -16.5), (12, -16.5), (-8, -4), (10, -4)))
    traffic(kit, [(-14, 0, "#E7E2D6"), (2, 1, "#E2B44C", "taxi"), (16, 0, "#2E3A55")])
