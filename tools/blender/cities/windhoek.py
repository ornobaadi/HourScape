"""Windhoek: the Christuskirche.

Drawn from general knowledge of published photos, shapes and colours
only: a small Lutheran church of 1910 in pale sandstone, mixing
Romanesque arches with Art Nouveau touches, under steep dark red tiled
roofs; a slender square tower at the front carries a clock and a tall
pointed spire; it stands on a grassy traffic island on a low rise,
with the Tintenpalast gardens and palms around. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "windhoek",
    "national_of": "NA",
    "title": "Christuskirche",
    "places": ["windhoek-na"],
    "lat": -22.5679, "lon": 17.0866, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 2, 11),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    sand = kit.mat("kirche_sand", "#E6D5B5", 0.85)
    trim = kit.mat("kirche_trim", "#CDB792", 0.85)
    tile = kit.mat("kirche_tile", "#8B3A2E", 0.75)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # the traffic island on its low rise, the ring road round it
    cx, cy = 0.0, 3.0
    kit.cyl("ring_road", (cx, cy, 0.03), 17.0, 0.06, M.road, 40)
    kit.cyl("island", (cx, cy, 0.0 + 0.6), 13.5, 1.2, M.grass, 40, r2=12.5)
    kit.box("spur", (cx, -16.0, 0), (6.0, 6.0, 0.06), M.road, base=True)
    z0 = 1.2

    # nave (along Y) with a transept, apse at the back
    kit.box("nave", (cx, cy + 2.0, z0), (7.0, 14.0, 7.0), sand, base=True)
    kit.gable("nave_roof", (cx, cy + 2.0, z0 + 7.0), 14.4, 7.6, 4.2, tile, rot=(0, 0, math.pi / 2))
    kit.box("transept", (cx, cy + 4.0, z0), (13.0, 5.0, 6.0), sand, base=True)
    kit.gable("transept_roof", (cx, cy + 4.0, z0 + 6.0), 13.4, 5.6, 3.4, tile)
    kit.cyl("apse", (cx, cy + 9.0, z0 + 3.0), 3.2, 6.0, sand, 12)
    kit.cyl("apse_roof", (cx, cy + 9.0, z0 + 6.0 + 1.2), 3.5, 2.4, tile, 12, r2=0.3)
    for k in range(2):   # round-headed windows down the camera-side wall, before the transept
        y = cy - 3.6 + k * 2.4
        kit.opening("nave_window", (cx + 3.45, y, z0 + 2.2), 1.1, 2.8, 0.2, M.window_glow, pointed=False,
                    rot=(0, 0, math.pi / 2))
    kit.opening("rose", (cx + 6.45, cy + 4.0, z0 + 3.0), 1.8, 1.8, 0.2, M.window_glow, pointed=False,
                rot=(0, 0, math.pi / 2))

    # the front tower with its clock and tall pointed spire
    ty = cy - 6.6
    kit.box("tower", (cx, ty, z0), (3.6, 3.6, 13.0), sand, base=True)
    kit.box("tower_band", (cx, ty, z0 + 13.0), (4.0, 4.0, 0.5), trim, base=True)
    for sx in (-1, 1):
        kit.gable("tower_gablet", (cx, ty + sx * 1.8, z0 + 13.5), 0.4, 3.6, 1.6, sand, rot=(0, 0, math.pi / 2))
        kit.gable("tower_gablet", (cx + sx * 1.8, ty, z0 + 13.5), 0.4, 3.6, 1.6, sand)
    kit.cyl("spire", (cx, ty, z0 + 13.5 + 5.5), 2.4, 11.0, tile, 8, r2=0.0, rot=(0, 0, math.pi / 8))
    kit.cyl("spire_cross", (cx, ty, z0 + 25.4), 0.08, 1.2, M.gold, 6)
    kit.cyl("clock", (cx, ty - 1.84, z0 + 10.8), 0.95, 0.12, kit.mat("clock_face", "#F4EFE2", 0.4), 20,
            rot=(math.pi / 2, 0, 0))
    kit.opening("tower_door", (cx, ty - 1.75, z0), 1.2, 2.4, 0.2, M.window_glow, pointed=False)
    kit.box("steps", (cx, ty - 2.6, 0.0), (5.0, 2.2, z0 + 0.1), trim, base=True)
    kit.box("steps", (cx, ty - 4.1, 0.0), (5.0, 1.0, z0 - 0.35), trim, base=True)

    for k in range(12):   # trees round the island rim, clear of the front steps
        a = 2 * math.pi * (k + 0.5) / 12
        x, y = cx + 11.0 * math.cos(a), cy + 11.0 * math.sin(a)
        if y < cy - 8.0 and abs(x - cx) < 5.0:
            continue
        kit.cyl("trunk", (x, y, z0 + 1.0), 0.2, 2.0, M.trunk, 6)
        kit.ico("leaves", (x, y, z0 + 3.1), rnd.uniform(1.4, 1.8), rnd.choice(M.leaves), squash=1.1)
    kit.set_walls(["#E9DFCF", "#D7CBB8", "#EFE6D6"])
    for (x, y, h) in ((-21.0, -12.0, 7.0), (21.0, -12.0, 8.0), (-21.0, 20.0, 9.0), (21.0, 20.0, 8.0)):
        kit.building(x, y, 7.0, 7.0, h, rooftop_tank=0.3, stair_room=0.3)
    wash(kit, (cx, cy, z0), 20.0, 8.0, energy=0.4)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-19, 3), (19, 3)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#2B2D33"), (11, 0, "#C9C2B0", "van"), (21, 1, "#E8C547")])
    kit.vehicle(cx + 15.2, cy - 2.0, math.pi / 2, "#2E5E9E")
