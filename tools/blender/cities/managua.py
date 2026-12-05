"""Managua: the Old Cathedral of Santiago on the Plaza de la Revolucion.

Reference: Wikipedia (Old Cathedral of Managua; 6 Dec 2026, title
only) and general knowledge of published photos, shapes and colours
only: a neoclassical cathedral of pale ochre concrete, a pedimented
front with columns between two tall bell towers with domed tops and
clocks, a dome over the crossing; the wide paved plaza in front with
palms. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "managua",
    "national_of": "NI",
    "title": "Old Cathedral of Managua",
    "places": ["managua-ni"],
    "lat": 12.1563, "lon": -86.2700, "tz_hours": -6,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (1.0, 0, 12),
}


def build(kit):
    M = kit.M
    ochre = kit.mat("cathedral_ochre", "#DCC79C", 0.85)
    trim = kit.mat("cathedral_trim", "#EFE6D2", 0.8)
    dome_mat = kit.mat("cathedral_dome", "#9DA6A6", 0.6)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plaza", (0, -9.0, 0), (52, 16, 0.06), kit.mat("plaza_paving", "#CFC6B4", 0.9), base=True)

    cx, cy = 0.0, 7.0
    kit.box("steps", (cx, cy - 9.2, 0.06), (22, 2.4, 1.0), trim, base=True)
    kit.box("nave", (cx, cy + 3, 0.06), (16, 22, 13.0), ochre, base=True)
    kit.gable("nave_roof", (cx, cy + 3, 13.06), 16.4, 22.4, 3.0, dome_mat, rot=(0, 0, math.pi / 2))
    kit.box("front", (cx, cy - 7.4, 0.06), (14, 1.6, 15.0), ochre, base=True)
    for i in range(4):
        kit.cyl("front_column", (cx - 4.5 + i * 3.0, cy - 8.5, 1.06 + 4.5), 0.45, 9.0, trim, 12)
    kit.box("front_entab", (cx, cy - 8.1, 10.06), (11, 1.6, 1.2), trim, base=True)
    kit.prism("front_pediment", [(-7.0, 0), (7.0, 0), (0, 3.2)], 1.6, ochre, loc=(cx, cy - 6.6, 15.06),
              rot=(math.pi / 2, 0, 0))
    kit.opening("main_door", (cx, cy - 8.15, 1.06), 2.6, 5.6, 0.12, M.dark, pointed=False)
    kit.opening("front_window", (cx, cy - 8.17, 12.0), 1.6, 2.2, 0.1, M.window_glow, pointed=False)
    for sx in (-1, 1):
        tx = cx + sx * 9.4
        kit.box("tower", (tx, cy - 7.2, 0.06), (5.0, 5.0, 19.0), ochre, base=True)
        kit.box("tower_band", (tx, cy - 7.2, 14.5), (5.4, 5.4, 0.5), trim, base=True)
        kit.cyl("tower_clock", (tx, cy - 9.74, 12.0), 1.2, 0.12, trim, 20, rot=(math.pi / 2, 0, 0))
        kit.box("belfry", (tx, cy - 7.2, 19.06), (4.0, 4.0, 3.6), ochre, base=True)
        kit.opening("belfry_arch", (tx, cy - 9.18, 19.4), 1.6, 2.8, 0.12, M.dark, pointed=False)
        kit.cyl("belfry_drum", (tx, cy - 7.2, 22.66 + 0.6), 1.9, 1.2, trim, 16)
        kit.dome("tower_dome", (tx, cy - 7.2, 23.86), 1.9, dome_mat, h=2.4)
        kit.cyl("tower_cross", (tx, cy - 7.2, 26.26 + 0.7), 0.08, 1.4, M.iron, 6)
    kit.cyl("dome_drum", (cx, cy + 8, 13.06 + 1.8), 4.6, 3.6, ochre, 16)
    kit.dome("crossing_dome", (cx, cy + 8, 16.66), 4.8, dome_mat, h=4.8)
    kit.cyl("lantern", (cx, cy + 8, 21.46 + 0.7), 0.7, 1.4, trim, 8)
    wash(kit, (cx, cy - 3, 0), 26.0, 13.0, energy=1.0)
    for x, y in ((-20, -12), (-14, -6), (14, -6), (20, -12), (-21, 2), (21, 2)):
        kit.palm(x, y, 1.05)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-10, -4), (10, -4)))
    traffic(kit, [(-14, 0, "#E7E2D6"), (2, 1, "#2B2D33"), (16, 0, "#2E7DD1", "bus")])
