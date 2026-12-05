"""Mogadishu: the Mosque of Islamic Solidarity on the Indian Ocean.

Drawn from general knowledge of published photos, shapes and colours
only: a large white mosque with a broad central dome over the prayer
hall and two tall slender minarets, set among the white flat-roofed
houses of the seafront; the turquoise Indian Ocean and a sandy beach
behind. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "mogadishu",
    "national_of": "SO",
    "title": "Mosque of Islamic Solidarity",
    "places": ["mogadishu-so"],
    "lat": 2.0411, "lon": 45.3240, "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (1.0, 0, 11),
}


def build(kit):
    M = kit.M
    white = kit.mat("mosque_white", "#F4F2EC", 0.65)
    trim = kit.mat("mosque_trim", "#3F7F8C", 0.6)
    sand = kit.mat("beach_sand", "#E6D3A8", 0.95)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("beach", (0, 18.5, 0.0), (52, 5, 0.06), sand, base=True)
    kit.box("ocean", (0, 23.5, 0.0), (52, 5, 0.08), kit.mat("indian_ocean", "#2FA3B8", 0.12), base=True)
    kit.box("forecourt", (0, -9, 0.0), (28, 13, 0.06), M.plaza, base=True)

    cx, cy = 0.0, 6.0
    kit.box("prayer_hall", (cx, cy, 0.06), (22, 16, 8.0), white, base=True)
    kit.box("hall_band", (cx, cy, 6.8), (22.3, 16.3, 0.5), trim, base=True)
    for i in range(6):
        kit.opening("hall_arch", (cx - 8.75 + i * 3.5, cy - 7.95, 0.1), 2.0, 5.0, 0.12, M.window_glow, pointed=True)
    kit.cyl("dome_drum", (cx, cy, 8.0 + 1.3), 6.0, 2.6, white, 28)
    kit.cyl("drum_band", (cx, cy, 10.65), 6.2, 0.3, trim, 28)
    kit.dome("main_dome", (cx, cy, 10.7), 6.1, white, h=5.6, segs=28)
    kit.cyl("dome_finial", (cx, cy, 16.3 + 0.9), 0.12, 1.8, M.gold, 6)
    for sx in (-1, 1):
        mx, my = cx + sx * 13.0, cy - 6.0
        kit.box("minaret_base", (mx, my, 0.06), (3.0, 3.0, 8.0), white, base=True)
        kit.cyl("minaret_shaft", (mx, my, 8.0 + 8.0), 1.0, 16.0, white, 8)
        kit.cyl("minaret_balcony", (mx, my, 18.0), 1.6, 0.5, trim, 8)
        kit.cyl("minaret_top", (mx, my, 24.0 + 1.0), 0.8, 2.0, white, 8)
        kit.cyl("minaret_cone", (mx, my, 26.0 + 1.6), 0.95, 3.2, trim, 8, r2=0.0)
    wash(kit, (cx, cy, 0), 20.0, 12.0, energy=1.0)
    # white seafront houses
    rnd = kit.rnd
    for (x, y) in ((-21, -8), (-21, 0), (21, -8), (21, 0), (-16, 12), (16, 12)):
        h = rnd.uniform(4.5, 8.0)
        kit.box("house", (x, y, 0), (7, 6, h), kit.building_mat("white_house", "#EFEBE2"), base=True)
        kit.box("house_parapet", (x, y, h), (7.2, 6.2, 0.4), trim, base=True)
        kit.box("house_window", (x, y - 3.02, h * 0.45), (3.0, 0.12, 1.2), M.window_glow, base=True)
    for x in (-15, -8, 8, 15):
        kit.palm(x, 16.5, 1.0)
    lamps(kit, ((-6, -16.5), (6, -16.5)))
    traffic(kit, [(-14, 0, "#E7E2D6"), (2, 1, "#2B2D33"), (16, 0, "#3E8A4E", "van")])
