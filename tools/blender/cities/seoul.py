"""Seoul: Namsan with N Seoul Tower on its summit, Sungnyemun (Namdaemun)
gate in the foreground, city blocks around the mountain.

Proportions (from memory of published figures, not verified this session): the tower is
236.7 m on a 243 m mountain; concrete shaft, a multi-level observation
drum, and a long antenna mast. Sungnyemun: two-storey wooden gate on a
stone base pierced by a round-headed tunnel, hipped roofs of dark tile.
Mountain and tower are stylised to fit the tile."""
import math

from cities._common import wash

CITY = {
    "id": "seoul",
    "national_of": "KR",
    "title": "N Seoul Tower",
    "places": ["seoul-kr"],
    "lat": 37.5512,
    "lon": 126.9882,
    "tz_hours": 9,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 22),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    forest = [kit.mat("namsan1", "#4D8A4A"), kit.mat("namsan2", "#3F7A42"), kit.mat("namsan3", "#5C9A55")]
    kit.set_walls(["#E3E1DB", "#C9CED6", "#D9D2C4", "#B8C3CE", "#EAE4D8"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)

    # Namsan: a forested mound in the back half
    mx, my = 6.0, 9.0
    kit.lathe("namsan", [(17, 0), (15, 3.5), (11, 8.5), (6.5, 12.5), (2.8, 14.5), (0, 15)], forest[1], 16, (mx, my, 0),
              sy=0.85)
    for _ in range(40):
        a = rnd.uniform(0, 2 * math.pi)
        d = rnd.uniform(3, 15)
        h = 15 * max(0.0, 1 - (d / 17) ** 1.6)
        kit.ico("namsan_tree", (mx + math.cos(a) * d, my + math.sin(a) * d * 0.85, h + 0.4), rnd.uniform(1.0, 1.6),
                rnd.choice(forest), squash=0.8)
    n_seoul_tower(kit, mx, my, 14.6)
    wash(kit, (mx, my, 14.6), 20.0, 3.0, energy=0.7)
    sungnyemun(kit, -9.0, -10.5)

    # city around the mountain
    y = -15.0
    while y < 6:
        d = min(rnd.uniform(5, 7), 7 - y)
        kit.building(-22.6, y + d / 2, 5.5, d - 0.5, rnd.uniform(8, 18), rooftop_tank=0, stair_room=0.4)
        kit.building(22.8, y + d / 2, 5.0, d - 0.5, rnd.uniform(6, 14), rooftop_tank=0, stair_room=0.4)
        y += d
    for x in (-18, -12, 2, 12, 17):
        kit.tree(x, -16.3, 0.8)
    for p in [(-15, -16.5), (8, -16.5), (17, -6), (-18, 8)]:
        kit.lamp(*p)
    kit.floodlight((-9 + 7, -17, 0.6), (-9, -10.5, 4), energy=8000, cone_deg=60)
    kit.floodlight((mx + 8, my - 10, 8), (mx, my, 34), energy=16000, cone_deg=25)
    for x, lane, col in [(-15, 0, "#E8E4DA"), (-2, 1, "#E0782F"), (10, 0, "#3B4A5E"), (19, 1, "#2F6FC8")]:
        kit.vehicle(x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, col,
                    "bus" if col == "#2F6FC8" else "taxi" if col == "#E0782F" else "car")


def n_seoul_tower(kit, x, y, z0):
    concrete = kit.mat("nseoul_concrete", "#E6E4DF", 0.75)
    glass = kit.M.window_glow
    kit.cyl("base_building", (x, y, z0 + 1.2), 3.2, 2.4, concrete, 16)
    kit.lathe("shaft", [(1.5, z0 + 2.4), (1.25, z0 + 14), (1.15, z0 + 18)], concrete, 12, (x, y, 0))
    # observation drum: stacked rings, widest in the middle
    z = z0 + 18
    prof = [(1.2, z), (2.5, z + 0.6), (3.0, z + 1.4), (3.0, z + 3.6), (2.7, z + 4.4), (2.2, z + 5.0), (1.0, z + 5.4)]
    kit.lathe("drum", prof, concrete, 20, (x, y, 0))
    kit.lathe("drum_glass", [(3.03, z + 1.7), (3.03, z + 3.3)], glass, 20, (x, y, 0), caps=False)
    kit.cyl("antenna_base", (x, y, z + 6.6), 0.7, 2.4, concrete, 10)
    for i in range(4):
        kit.cyl("antenna", (x, y, z + 9.0 + i * 2.6), 0.42 - i * 0.07, 2.6,
                kit.mat("ant_red", "#C8322A", 0.6) if i % 2 else concrete, 8)
    kit.ico("beacon", (x, y, z + 19.6), 0.2, kit.M.bulb)


def sungnyemun(kit, x, y):
    stone = kit.mat("granite", "#CFCAC0", 0.85)
    wood = kit.mat("dancheong_red", "#9E3B2E", 0.7)
    green = kit.mat("dancheong_green", "#3E8E7E", 0.6)
    tile = kit.mat("giwa", "#4B4F57", 0.7)
    e = kit.empty("Sungnyemun", (x, y, 0), (0, 0, math.radians(8)))
    kit.box("stone_base", (0, 0, 0), (13, 7, 4.2), stone, e, base=True, )
    kit.prism("base_taper", [(-6.5, -3.5), (6.5, -3.5), (6.5, 3.5), (-6.5, 3.5)], 0.6, stone, z=4.2, parent=e, top_scale=0.96)
    for fy in (-1, 1):
        f = kit.empty("face", (0, fy * 3.52, 0), (0, 0, 0 if fy < 0 else math.pi), e)
        kit.opening("tunnel", (0, 0.4, 0), 3.4, 4.0, 0.5, kit.M.dark, f, pointed=False)
    for px in (-4.5, -1.5, 1.5, 4.5):
        for py in (-2.0, 2.0):
            kit.cyl("pillar", (px, py, 4.8 + 1.3), 0.25, 2.6, wood, 8, e)
    kit.box("bracket", (0, 0, 7.4), (10.4, 4.8, 0.6), green, e, base=True)
    kit.prism("roof1", [(-7.0, -4.0), (7.0, -4.0), (7.0, 4.0), (-7.0, 4.0)], 1.2, tile, z=8.0, parent=e, top_scale=0.72)
    kit.box("upper", (0, 0, 9.2), (8.0, 3.6, 2.0), wood, e, base=True)
    kit.box("upper_bracket", (0, 0, 11.2), (8.6, 4.2, 0.5), green, e, base=True)
    kit.prism("roof2", [(-6.4, -3.6), (6.4, -3.6), (6.4, 3.6), (-6.4, 3.6)], 2.4, tile, z=11.7, parent=e, top_scale=0.32)
    kit.box("ridge", (0, 0, 14.0), (4.4, 0.4, 0.35), tile, e, base=True)
