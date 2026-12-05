"""Asuncion: the National Pantheon of the Heroes (1863-1936).

Reference: Wikipedia (National Pantheon of the Heroes; 6 Dec 2026) and
general knowledge of published photos, shapes and colours only: a small
neoclassical domed building of cream stone, a columned portico with a
pediment facing the plaza, a tall drum and dome with a lantern on top;
the Plaza de los Heroes in front with lapacho and palm trees and the
honour guard's sentry posts. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "asuncion",
    "national_of": "PY",
    "title": "National Pantheon of the Heroes",
    "places": ["asuncion-py"],
    "lat": -25.2822, "lon": -57.6351, "tz_hours": -3,
    "north_deg": 0.0,
    "ortho_scale": 90,
    "target": (1.0, 0, 10),
}


def build(kit):
    M = kit.M
    cream = kit.mat("pantheon_cream", "#EFE6D0", 0.75)
    trim = kit.mat("pantheon_trim", "#D9CBA8", 0.8)
    dome_mat = kit.mat("pantheon_dome", "#8FA39A", 0.5)
    lapacho = kit.mat("lapacho_pink", "#D9709E", 0.8)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plaza", (0, -9.0, 0), (52, 16, 0.06), M.plaza, base=True)

    cx, cy = 0.0, 7.0
    kit.box("pantheon_base", (cx, cy, 0.06), (16, 16, 1.4), trim, base=True)
    for i in range(4):
        kit.box("front_steps", (cx, cy - 8.4 - i * 0.6, 0.06), (10, 0.62, 1.4 - i * 0.35), trim, base=True)
    kit.box("pantheon_body", (cx, cy, 1.46), (13, 13, 9.0), cream, base=True)
    kit.box("body_cornice", (cx, cy, 10.46), (13.6, 13.6, 0.7), trim, base=True)
    # the portico
    for i in range(6):
        x = cx - 4.5 + i * 1.8
        kit.cyl("portico_column", (x, cy - 7.6, 1.46 + 3.9), 0.42, 7.8, cream, 14)
    kit.box("portico_entab", (cx, cy - 7.0, 9.26), (10.4, 2.6, 1.2), trim, base=True)
    kit.prism("portico_pediment", [(-5.2, 0), (5.2, 0), (0, 2.2)], 2.6, cream, loc=(cx, cy - 5.7, 10.46),
              rot=(math.pi / 2, 0, 0))
    kit.opening("pantheon_door", (cx, cy - 6.45, 1.46), 2.0, 4.6, 0.12, M.window_glow, pointed=False)
    # drum, dome and lantern
    kit.cyl("dome_drum", (cx, cy + 1, 11.16 + 2.4), 4.6, 4.8, cream, 24)
    for i in range(8):
        a = 2 * math.pi * (i + 0.5) / 8
        kit.opening("drum_window", (cx + math.cos(a) * 4.5, cy + 1 + math.sin(a) * 4.5, 12.4), 0.9, 2.2, 0.2,
                    M.window_glow, rot=(0, 0, a + math.pi / 2), pointed=False)
    kit.cyl("drum_cornice", (cx, cy + 1, 16.1), 4.9, 0.4, trim, 24)
    kit.dome("pantheon_dome", (cx, cy + 1, 16.3), 4.7, dome_mat, h=5.0, segs=24)
    kit.cyl("lantern", (cx, cy + 1, 21.3 + 0.9), 0.9, 1.8, cream, 10)
    kit.dome("lantern_cap", (cx, cy + 1, 23.1), 1.0, dome_mat, h=1.0)
    kit.cyl("lantern_cross", (cx, cy + 1, 24.1 + 0.6), 0.07, 1.2, M.iron, 6)
    wash(kit, (cx, cy, 0), 24.0, 9.0, energy=0.9)
    # sentry posts
    for sx in (-1, 1):
        kit.box("sentry_box", (cx + sx * 6.2, cy - 10.6, 0.06), (1.2, 1.2, 2.6), trim, base=True)
    # neighbouring blocks and the plaza's trees
    for sx in (-1, 1):
        kit.building(sx * 18.5, 8, 12, 14, 11.0, rooftop_tank=0.3, stair_room=0.2)
    for x, y in ((-20, -12), (-12, -6), (12, -6), (20, -12)):
        kit.cyl("lapacho_trunk", (x, y, 1.3), 0.25, 2.6, M.trunk, 6)
        kit.ico("lapacho_crown", (x, y, 3.6), 2.0, lapacho, squash=0.9)
    for x in (-16, -6, 6, 16):
        kit.palm(x, -14.5, 0.9)
    lamps(kit, ((-8, -16.5), (8, -16.5)))
    traffic(kit, [(-14, 0, "#E7E2D6"), (2, 1, "#2B2D33"), (16, 0, "#C23A2E", "bus")])
