"""Muscat: the Sultan Qaboos Grand Mosque (2001).

Reference: Wikipedia (Sultan Qaboos Grand Mosque; 6 Dec 2026) and
general knowledge of published photos, shapes and colours only: a
square prayer hall of pale sandstone and white marble under a large
dome patterned in gold, a very tall main minaret and smaller minarets
at the corners, long arcades of pointed arches round a marble
courtyard, lawns and palms in the grounds. Scaled down for the tile.
1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash


CITY = {
    "id": "muscat",
    "national_of": "OM",
    "title": "Sultan Qaboos Grand Mosque",
    "places": ["muscat-om"],
    "lat": 23.5839, "lon": 58.3887, "tz_hours": 4,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (0.0, 0, 12),
}


def minaret(kit, x, y, h, w, stone, white, gold):
    kit.box("minaret_base", (x, y, 0.06), (w, w, h * 0.45), stone, base=True)
    kit.cyl("minaret_shaft", (x, y, h * 0.45 + h * 0.2), w * 0.42, h * 0.4, white, 8)
    for f in (0.45, 0.85):
        kit.cyl("minaret_balcony", (x, y, h * f), w * 0.62, 0.5, stone, 8)
    kit.cyl("minaret_top", (x, y, h * 0.85 + h * 0.07), w * 0.32, h * 0.14, white, 8)
    kit.dome("minaret_cap", (x, y, h * 0.99), w * 0.34, gold, h=w * 0.55, segs=10)
    kit.cyl("minaret_finial", (x, y, h * 0.99 + w * 0.55 + 0.6), 0.08, 1.2, gold, 6)


def build(kit):
    M = kit.M
    stone = kit.mat("qaboos_sandstone", "#DCC9A4", 0.85)
    white = kit.mat("qaboos_marble", "#F3EFE6", 0.55)
    gold = kit.mat("qaboos_gold", "#D2A64C", 0.3)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("grounds", (0, -1, 0), (52, 34, 0.06), M.plaza, base=True)
    for sx in (-1, 1):
        kit.box("lawn", (sx * 19.5, -10, 0.06), (11, 13, 0.1), M.grass, base=True)
    kit.box("courtyard", (0, -6.0, 0.06), (26, 14, 0.4), white, base=True)

    # the prayer hall and the dome
    cx, cy = 0.0, 8.0
    kit.box("prayer_hall", (cx, cy, 0.06), (22, 16, 10.0), stone, base=True)
    kit.box("hall_parapet", (cx, cy, 10.0), (22.4, 16.4, 0.8), white, base=True)
    for i in range(5):
        kit.opening("hall_arch", (cx - 8 + i * 4, cy - 7.95, 0.46), 2.4, 6.5, 0.14, M.window_glow)
    kit.box("dome_base", (cx, cy, 10.8), (12, 12, 2.4), white, base=True)
    kit.cyl("dome_drum", (cx, cy, 13.2 + 1.5), 5.4, 3.0, stone, 24)
    for i in range(12):
        a = 2 * math.pi * (i + 0.5) / 12
        kit.opening("drum_window", (cx + math.cos(a) * 5.3, cy + math.sin(a) * 5.3, 13.6), 0.9, 2.0, 0.2,
                    M.window_glow, rot=(0, 0, a + math.pi / 2))
    kit.cyl("drum_band", (cx, cy, 16.3), 5.7, 0.4, gold, 24)
    kit.dome("main_dome", (cx, cy, 16.45), 5.6, gold, h=6.4, segs=24)
    kit.cyl("dome_finial", (cx, cy, 22.85 + 1.0), 0.15, 2.0, gold, 6)
    kit.ico("finial_ball", (cx, cy, 23.6), 0.35, gold)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.dome("corner_dome", (cx + sx * 8.5, cy + sy * 5.5, 10.8), 1.6, white, h=1.8)
    wash(kit, (cx, cy, 0), 24.0, 12.0, energy=1.0)

    # the arcades either side of the courtyard
    for sx in (-1, 1):
        ax = sx * 12.0
        kit.box("riwaq", (ax, -6.0, 0.06), (3.6, 14, 5.0), stone, base=True)
        kit.box("riwaq_parapet", (ax, -6.0, 5.0), (3.9, 14.3, 0.5), white, base=True)
        for k in range(5):
            kit.opening("riwaq_arch", (ax - sx * 1.75, -11.6 + k * 2.8, 0.46), 1.6, 3.6, 0.12, M.dark,
                        rot=(0, 0, -sx * math.pi / 2))
    # the minarets
    minaret(kit, -14.5, 13.0, 34.0, 3.4, stone, white, gold)
    for sx in (-1, 1):
        minaret(kit, sx * 12.0, -14.4, 17.0, 2.6, stone, white, gold)
    for x in (-21, -17, 17, 21):
        kit.palm(x, -2, 1.0)
        kit.palm(x, -15, 0.9)
    lamps(kit, ((-6, -16.5), (6, -16.5)))
    traffic(kit, [(-12, 0, "#F2F0EA"), (4, 1, "#C9C2B0"), (17, 0, "#2E3A55")])
