"""Chisinau: the Triumphal Arch and the Nativity Cathedral.

Drawn from general knowledge of published photos, shapes and colours
only: the Holy Gates, a pale neoclassical triumphal arch of four
square piers with Corinthian columns and a large clock on the attic,
standing in front of the Cathedral of Christ's Nativity, a cream
neoclassical church with porticos and a green dome on a drum, and its
bell tower; the park and paths of Cathedral Square. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "chisinau",
    "national_of": "MD",
    "title": "Triumphal Arch",
    "places": ["chisinau-md"],
    "lat": 47.0245, "lon": 28.8320, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (1.0, 0, 11),
}


def build(kit):
    M = kit.M
    cream = kit.mat("chisinau_cream", "#EDE3CC", 0.75)
    trim = kit.mat("chisinau_trim", "#F6F2E8", 0.7)
    green = kit.mat("cathedral_green", "#5D9480", 0.45)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("cathedral_park", (0, -1, 0), (52, 34, 0.06), M.grass, base=True)
    kit.box("park_path", (0, -6, 0.06), (8, 24, 0.06), M.plaza, base=True)
    kit.box("park_cross_path", (0, -10, 0.06), (44, 5, 0.06), M.plaza, base=True)

    # the Triumphal Arch, front
    ax, ay = 0.0, -10.0
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.box("arch_pier", (ax + sx * 3.6, ay + sy * 2.2, 0.12), (2.4, 2.4, 9.0), cream, base=True)
            kit.cyl("arch_column", (ax + sx * 3.6, ay + sy * 3.55, 0.12 + 4.5), 0.42, 9.0, trim, 12)
    kit.box("arch_attic", (ax, ay, 9.12), (10.0, 7.2, 3.4), cream, base=True)
    kit.box("arch_cornice", (ax, ay, 9.12), (10.4, 7.6, 0.6), trim, base=True)
    kit.box("arch_top", (ax, ay, 12.52), (8.6, 5.8, 1.0), trim, base=True)
    kit.cyl("arch_clock", (ax, ay - 3.66, 11.0), 1.2, 0.12, kit.mat("clock_face", "#F7F3E8", 0.4), 20,
            rot=(math.pi / 2, 0, 0))
    kit.cyl("arch_clock_ring", (ax, ay - 3.6, 11.0), 1.35, 0.06, M.gold, 20, rot=(math.pi / 2, 0, 0))
    # the cathedral, behind
    cx, cy = 0.0, 9.0
    kit.box("cathedral_core", (cx, cy, 0.06), (14, 14, 10.0), cream, base=True)
    for k in range(4):
        a = k * math.pi / 2
        px, py = cx + math.sin(a) * 8.0, cy - math.cos(a) * 8.0
        rot = a
        kit.box("portico_floor", (px, py, 0.06), (8.0 if k % 2 == 0 else 2.6, 2.6 if k % 2 == 0 else 8.0, 0.8), trim,
                base=True)
        for i in range(4):
            off = -3.0 + i * 2.0
            cxx = px + (off if k % 2 == 0 else 0)
            cyy = py + (0 if k % 2 == 0 else off)
            kit.cyl("portico_column", (cxx, cyy, 0.86 + 4.0), 0.4, 8.0, trim, 12)
        kit.box("portico_entab", (px, py, 8.86), (8.4 if k % 2 == 0 else 3.0, 3.0 if k % 2 == 0 else 8.4, 1.2),
                trim, base=True)
    kit.cyl("cathedral_drum", (cx, cy, 10.06 + 2.2), 5.0, 4.4, cream, 24)
    for i in range(12):
        a = 2 * math.pi * (i + 0.5) / 12
        kit.opening("drum_window", (cx + math.cos(a) * 4.92, cy + math.sin(a) * 4.92, 11.0), 0.9, 2.4, 0.2,
                    M.window_glow, rot=(0, 0, a + math.pi / 2), pointed=False)
    kit.dome("cathedral_dome", (cx, cy, 14.46), 5.2, green, h=4.6, segs=24)
    kit.cyl("dome_lantern", (cx, cy, 19.06 + 0.8), 0.8, 1.6, cream, 10)
    kit.dome("lantern_cap", (cx, cy, 20.66), 0.9, green, h=1.0)
    kit.cyl("cathedral_cross", (cx, cy, 21.66 + 0.7), 0.08, 1.4, M.gold, 6)
    # the bell tower, right
    bx, by = 15.0, 6.0
    kit.box("bell_tower", (bx, by, 0.06), (4.6, 4.6, 12.0), cream, base=True)
    kit.box("belfry", (bx, by, 12.06), (3.8, 3.8, 4.0), cream, base=True)
    kit.opening("belfry_arch", (bx, by - 1.88, 12.6), 1.6, 3.0, 0.12, M.dark, pointed=False)
    kit.cyl("belfry_spire", (bx, by, 16.06 + 2.5), 2.0, 5.0, green, 8, r2=0.1)
    wash(kit, (cx, cy - 6, 0), 20.0, 14.0, energy=1.0)
    for x, y in ((-20, -2), (-14, 4), (-20, 12), (-14, 19), (21, -2), (21, 16), (8, 20), (-6, 21)):
        kit.tree(x, y, 1.0)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-6, -2), (6, -2)))
    traffic(kit, [(-15, 0, "#E7E2D6"), (3, 1, "#2B2D33"), (17, 0, "#2E7DD1", "tram")])
