"""N'Djamena: the Grand Mosque (King Faisal Mosque).

Drawn from general knowledge of published photos, shapes and colours
only: a large mosque of ochre-red brick with a pair of very tall slender white minarets
flanking the front, each with balconies and a pointed top, a central
dome over the prayer hall and an arcaded front; a paved forecourt on
sandy ground with palms and neem trees. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "ndjamena",
    "national_of": "TD",
    "title": "Grand Mosque",
    "places": ["n-djamena-td"],
    "lat": 12.1060, "lon": 15.0400, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (1.0, 0, 13),
}


def minaret(kit, x, y, white, trim, gold):
    kit.box("minaret_base", (x, y, 0.04), (3.2, 3.2, 6.0), white, base=True)
    kit.cyl("minaret_shaft", (x, y, 6.0 + 10.0), 1.15, 20.0, white, 8)
    for z in (13.0, 22.0):
        kit.cyl("minaret_balcony", (x, y, z), 1.8, 0.5, trim, 8)
        kit.cyl("minaret_rail", (x, y, z + 0.5), 1.75, 0.5, white, 8)
    kit.cyl("minaret_top", (x, y, 26.0 + 1.2), 0.9, 2.4, white, 8)
    kit.cyl("minaret_spike", (x, y, 28.4 + 1.8), 1.0, 3.6, trim, 8, r2=0.0)
    kit.cyl("minaret_finial", (x, y, 32.0 + 0.5), 0.08, 1.0, gold, 6)


def build(kit):
    M = kit.M
    white = kit.mat("mosque_white", "#F2F0EA", 0.7)
    brick = kit.mat("mosque_brick", "#C8875A", 0.85)
    trim = kit.mat("mosque_trim", "#8FA7A0", 0.6)
    sand = kit.mat("sahel_sand", "#D9BC8C", 0.95)
    kit.diorama(52)
    kit.box("sand", (0, 0, 0.0), (52, 52, 0.04), sand, base=True)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("forecourt", (0, -8.5, 0.04), (34, 13, 0.08), M.plaza, base=True)

    cx, cy = 0.0, 8.0
    kit.box("prayer_hall", (cx, cy, 0.04), (24, 18, 9.0), brick, base=True)
    kit.box("hall_parapet", (cx, cy, 9.04), (24.4, 18.4, 0.7), trim, base=True)
    kit.box("front_arcade", (cx, cy - 10.5, 0.04), (16, 3.2, 6.0), brick, base=True)
    for i in range(5):
        kit.opening("arcade_arch", (cx - 6 + i * 3, cy - 12.05, 0.12), 2.0, 4.4, 0.12, M.window_glow)
    kit.box("arcade_parapet", (cx, cy - 10.5, 6.04), (16.3, 3.5, 0.5), trim, base=True)
    kit.box("dome_base", (cx, cy, 9.7), (10, 10, 1.4), brick, base=True)
    kit.cyl("dome_drum", (cx, cy, 11.1 + 1.2), 4.4, 2.4, white, 24)
    kit.dome("main_dome", (cx, cy, 13.5), 4.6, white, h=5.2, segs=24)
    kit.cyl("dome_finial", (cx, cy, 18.7 + 0.9), 0.12, 1.8, M.gold, 6)
    for sx in (-1, 1):
        minaret(kit, cx + sx * 10.0, cy - 10.5, white, trim, M.gold)
    wash(kit, (cx, cy, 0), 24.0, 13.0, energy=1.0)
    for x in (-21, -16, 16, 21):
        kit.palm(x, -6, 1.0)
    for x, y in ((-21, 8), (-20, 18), (21, 8), (20, 18)):
        kit.tree(x, y, 1.1)
    lamps(kit, ((-6, -16.5), (6, -16.5)))
    traffic(kit, [(-14, 0, "#E7E2D6"), (2, 1, "#2B2D33"), (16, 0, "#C9C2B0", "van")])
