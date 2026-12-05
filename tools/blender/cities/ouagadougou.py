"""Ouagadougou: the Cathedral of the Immaculate Conception (1936).

Drawn from general knowledge of published photos, shapes and colours
only: a Romanesque cathedral built of red laterite brick, a gabled
front between two square towers with pyramid caps, round-arched
windows and a rose window, a long nave behind; a sandy square with
neem trees and moto-taxis in front. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "ouagadougou",
    "national_of": "BF",
    "title": "Cathedral of the Immaculate Conception",
    "places": ["ouagadougou-bf"],
    "lat": 12.3712, "lon": -1.5197, "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (1.0, 0, 11),
}


def build(kit):
    M = kit.M
    brick = kit.mat("laterite_brick", "#B5563A", 0.9)
    trim = kit.mat("cathedral_trim", "#E8DCC4", 0.8)
    roof = kit.mat("cathedral_roof", "#6F4A3A", 0.7)
    sand = kit.mat("laterite_ground", "#C98C5E", 0.95)
    kit.diorama(52)
    kit.box("laterite", (0, 0, 0.0), (52, 52, 0.04), sand, base=True)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("square", (0, -9, 0.04), (30, 13, 0.08), M.plaza, base=True)

    cx, cy = 0.0, 7.0
    # the nave and the front gable
    kit.box("nave", (cx, cy + 3, 0.04), (12, 24, 11.0), brick, base=True)
    kit.gable("nave_roof", (cx, cy + 3, 11.04), 12.6, 24.4, 4.5, roof, rot=(0, 0, math.pi / 2))
    kit.box("aisle", (cx, cy + 4, 0.04), (18, 20, 6.5), brick, base=True)
    kit.box("front", (cx, cy - 8.6, 0.04), (12, 1.6, 12.0), brick, base=True)
    kit.prism("front_gable", [(-6.0, 0), (6.0, 0), (0, 4.6)], 1.6, brick, loc=(cx, cy - 7.8, 12.04),
              rot=(math.pi / 2, 0, 0))
    kit.opening("main_door", (cx, cy - 9.35, 0.04), 3.0, 5.4, 0.12, M.dark, pointed=False)
    kit.opening("door_frame", (cx, cy - 9.37, 0.04), 4.0, 6.2, 0.06, trim, pointed=False)
    kit.cyl("rose_window", (cx, cy - 9.42, 9.0), 1.6, 0.12, M.window_glow, 20, rot=(math.pi / 2, 0, 0))
    kit.cyl("rose_frame", (cx, cy - 9.38, 9.0), 1.9, 0.08, trim, 20, rot=(math.pi / 2, 0, 0))
    for sx in (-1, 1):   # the two towers
        tx = cx + sx * 7.8
        kit.box("tower", (tx, cy - 7.8, 0.04), (4.4, 4.4, 18.0), brick, base=True)
        for z in (6.0, 12.5):
            kit.opening("tower_window", (tx, cy - 9.97, z), 1.2, 2.6, 0.12, M.window_glow, pointed=False)
        kit.box("tower_band", (tx, cy - 7.8, 15.0), (4.8, 4.8, 0.5), trim, base=True)
        kit.opening("belfry", (tx, cy - 9.97, 15.6), 1.6, 2.0, 0.12, M.dark, pointed=False)
        kit.cyl("tower_cap", (tx, cy - 7.8, 18.04 + 2.2), 3.4, 4.4, roof, 4, r2=0.0, rot=(0, 0, math.pi / 4))
        kit.cyl("tower_cross", (tx, cy - 7.8, 22.4 + 0.7), 0.1, 1.4, M.iron, 6)
    for k in range(4):
        kit.opening("aisle_window", (cx + 9.0 - 0.02, cy - 2 + k * 5, 2.0), 1.2, 3.0, 0.12, M.window_glow,
                    pointed=False, rot=(0, 0, math.pi / 2))
    wash(kit, (cx, cy - 4, 0), 22.0, 12.0, energy=1.0)
    for x, y in ((-20, -8), (-20, 4), (-19, 16), (20, -8), (20, 4), (19, 16)):
        kit.tree(x, y, 1.15)
    lamps(kit, ((-8, -16.5), (8, -16.5)))
    traffic(kit, [(-15, 0, "#2E5FA8"), (-4, 1, "#C23A2E"), (6, 0, "#2B2D33"), (17, 1, "#3E8A4E", "van")])
