"""Niamey: the Grand Mosque of Niamey (1970s).

Reference: Wikipedia (Grand Mosque of Niamey; 6 Dec 2026) and general
knowledge of published photos, shapes and colours only: a broad prayer
hall with pale walls and arched openings under a large green dome, a
tall square minaret with balconies and a green top, a walled forecourt
on sandy ground with neem trees. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "niamey",
    "national_of": "NE",
    "title": "Grand Mosque",
    "places": ["niamey-ne"],
    "lat": 13.5262, "lon": 2.1233, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (1.0, 0, 11),
}


def build(kit):
    M = kit.M
    wall = kit.mat("mosque_wall", "#EDE4D0", 0.85)
    trim = kit.mat("mosque_trim", "#2E8A5C", 0.6)
    green = kit.mat("mosque_green", "#3C9A68", 0.45)
    sand = kit.mat("sahel_sand", "#D8B98A", 0.95)
    kit.diorama(52)
    kit.box("sand", (0, 0, 0.0), (52, 52, 0.04), sand, base=True)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("forecourt", (0, -8, 0.04), (30, 12, 0.08), M.plaza, base=True)
    for sx in (-1, 1):   # the low forecourt wall
        kit.box("court_wall", (sx * 15.2, -8, 0.04), (0.6, 12, 2.0), wall, base=True)
    kit.box("court_wall_front", (-9.0, -14.0, 0.04), (12, 0.6, 2.0), wall, base=True)
    kit.box("court_wall_front", (9.0, -14.0, 0.04), (12, 0.6, 2.0), wall, base=True)

    cx, cy = 0.0, 7.0
    kit.box("prayer_hall", (cx, cy, 0.04), (26, 16, 8.0), wall, base=True)
    kit.box("hall_band", (cx, cy, 7.0), (26.3, 16.3, 0.6), trim, base=True)
    kit.box("hall_parapet", (cx, cy, 8.04), (26.4, 16.4, 0.6), wall, base=True)
    for i in range(7):
        kit.opening("hall_arch", (cx - 9 + i * 3, cy - 7.95, 0.12), 1.8, 4.8, 0.14, M.window_glow, pointed=True)
    kit.box("dome_base", (cx, cy + 1, 8.6), (11, 11, 1.6), wall, base=True)
    kit.cyl("dome_drum", (cx, cy + 1, 10.2 + 1.2), 4.8, 2.4, wall, 24)
    kit.cyl("drum_band", (cx, cy + 1, 12.5), 5.0, 0.3, trim, 24)
    kit.dome("main_dome", (cx, cy + 1, 12.6), 4.9, green, h=5.4, segs=24)
    kit.cyl("dome_finial", (cx, cy + 1, 18.0 + 0.9), 0.12, 1.8, M.gold, 6)
    kit.ico("finial_crescent", (cx, cy + 1, 19.9), 0.3, M.gold)
    # the minaret, front right
    mx, my = 11.0, -1.5
    kit.box("minaret", (mx, my, 0.04), (3.6, 3.6, 24.0), wall, base=True)
    for z in (9.0, 16.0, 23.0):
        kit.box("minaret_balcony", (mx, my, z), (4.6, 4.6, 0.5), trim, base=True)
        kit.box("minaret_parapet", (mx, my, z + 0.5), (4.6, 4.6, 0.6), wall, base=True)
    for z in (4.0, 12.0, 19.0):
        kit.opening("minaret_window", (mx, my - 1.78, z), 0.8, 1.8, 0.12, M.window_glow)
    kit.box("minaret_lantern", (mx, my, 24.04), (2.4, 2.4, 2.6), wall, base=True)
    kit.dome("minaret_cap", (mx, my, 26.64), 1.4, green, h=2.0)
    kit.cyl("minaret_finial", (mx, my, 28.64 + 0.6), 0.1, 1.2, M.gold, 6)
    wash(kit, (cx, cy, 0), 22.0, 14.0, energy=1.0)
    for x, y in ((-20, -6), (-21, 4), (-20, 14), (20, 4), (21, 14), (19, -8)):
        kit.tree(x, y, 1.1)
    lamps(kit, ((-4, -16.5), (4, -16.5)))
    traffic(kit, [(-14, 0, "#E7E2D6"), (-2, 1, "#2B2D33"), (15, 0, "#E2B44C", "taxi")])
