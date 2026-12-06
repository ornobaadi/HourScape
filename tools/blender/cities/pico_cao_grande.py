"""Sao Tome and Principe: Pico Cao Grande.

Drawn from general knowledge of published photos, shapes and colours
only: the "Great Dog Peak", a needle of bare grey volcanic rock (a
phonolite plug) shooting about 300 m straight up out of the rainforest
in the south of Sao Tome, its sides streaked darker, a little green on
the ledges; the dense, misty jungle and lesser peaks around it; in the
foreground a roca (cocoa plantation house) with a red roof and a long
veranda, banana and cocoa trees, a red dirt road. 1 unit = 8 m for the
peak, the foreground enlarged."""
import math

from cities._common import hill, loft

CITY = {
    "id": "pico_cao_grande",
    "national_of": "ST",
    "title": "Pico Cao Grande",
    "places": ["sao-tome-st"],
    "lat": 0.1170, "lon": 6.5650, "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (0.0, 5, 15),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    rock = kit.mat("phonolite", "#7E7F7B", 0.9)
    rock_dark = kit.mat("phonolite_streak", "#5D5F5C", 0.9)
    jungle = kit.mat("st_jungle", "#2C6436", 0.95)
    jungle2 = kit.mat("st_jungle_light", "#3D7E43", 0.95)
    road = kit.mat("red_dirt", "#A65B3A", 0.95)
    kit.diorama(52)
    kit.box("jungle_floor", (0, 0, 0), (52, 52, 0.04), kit.mat("jungle_floor", "#3F7A3E", 0.95), base=True)
    kit.box("dirt_road", (0, -21.0, 0), (52, 4.0, 0.07), road, base=True)

    # the needle: a tall loft of jagged rings, slightly leaning, wider at the foot
    px, py = 2.0, 10.0
    n = 12
    jit = [1.0 + rnd.uniform(-0.18, 0.18) for _ in range(n)]
    levels = []
    for i, (z, r) in enumerate(((0.0, 7.5), (6.0, 6.2), (12.0, 5.0), (20.0, 4.6), (28.0, 4.3), (36.0, 3.9),
                                 (42.0, 3.2), (46.0, 2.0), (48.0, 0.8))):
        lean = z * 0.06
        ring = [(px + lean + math.cos(2 * math.pi * k / n) * r * jit[k],
                 py + math.sin(2 * math.pi * k / n) * r * 0.85 * jit[k]) for k in range(n)]
        levels.append((z, ring))
    loft(kit, "cao_grande", levels, rock)
    for k in range(7):   # darker streaks running down the face
        x = px - 3.0 + k * 1.0 + rnd.uniform(-0.3, 0.3)
        z0 = rnd.uniform(8, 18)
        kit.beam("streak", (x + z0 * 0.06 * 0.5, py - 3.6, z0), (x + (z0 + 18) * 0.06, py - 3.1, z0 + 18), 0.5,
                 rock_dark, d=0.3)
    for (z, s) in ((14.0, 1.0), (24.0, 0.8), (33.0, 0.7)):   # green tufts on ledges
        kit.ico("ledge_green", (px - 2.0 + z * 0.06, py - 3.6, z), 1.2 * s, jungle2, squash=0.5)
    # the jungle around its foot and the lesser peaks
    hill(kit, "foothill", px, py + 1.0, 15.0, 10.0, 9.0, jungle, rough=0.2, top=0.4)
    hill(kit, "peak_left", -16.0, 18.0, 10.0, 7.0, 16.0, jungle2, rough=0.2, top=0.15)
    hill(kit, "peak_right", 19.0, 19.0, 9.0, 6.0, 13.0, jungle, rough=0.2, top=0.2)
    for k in range(30):   # rainforest canopy blobs
        x, y = rnd.uniform(-25, 25), rnd.uniform(-8, 6)
        if abs(x - 10) < 6 and y < -2:
            continue
        kit.ico("canopy", (x, y, 1.6), rnd.uniform(1.8, 2.8), rnd.choice([jungle, jungle2, M.leaves[2]]), squash=0.7)
    # the roca in the foreground clearing
    rx, ry = 10.0, -11.0
    kit.box("clearing", (rx, ry, 0.04), (16.0, 10.0, 0.04), kit.mat("clearing", "#8FAE5C", 0.95), base=True)
    kit.box("roca", (rx, ry + 1.0, 1.2), (12.0, 5.0, 4.0), kit.mat("roca_wall", "#E9D9B5", 0.85), base=True)
    kit.box("roca_plinth", (rx, ry + 0.5, 0.04), (13.0, 7.0, 1.2), kit.mat("roca_stone", "#8C8378", 0.9), base=True)
    kit.prism("roca_roof", [(-6.6, -3.9), (6.6, -3.9), (6.6, 3.1), (-6.6, 3.1)], 2.2, M.red, loc=(rx, ry + 0.9, 5.2),
              top_scale=0.3)
    for k in range(7):
        kit.cyl("veranda_post", (rx - 5.4 + k * 1.8, ry - 2.9, 1.24 + 1.6), 0.1, 3.2, M.marble, 6)
        kit.box("roca_window", (rx - 5.4 + k * 1.8 + 0.9, ry - 1.53, 2.0), (0.8, 0.1, 1.6), M.window_glow, base=True)
    for (x, y) in ((-6, -14), (-12, -16), (-18, -13), (22, -15), (0, -15)):
        kit.palm(x, y, rnd.uniform(1.0, 1.2))
    banana = kit.mat("banana_leaf", "#5DAA4A", 0.8)
    for (x, y) in ((-22, -16), (-3, -12), (21, -9), (4, -16)):
        kit.cyl("banana_stem", (x, y, 1.2), 0.18, 2.4, M.trunk, 6)
        for k in range(5):
            a = k * 2 * math.pi / 5
            kit.beam("banana_leaf", (x, y, 2.4), (x + 1.6 * math.cos(a), y + 1.6 * math.sin(a), 2.0), 0.55, banana,
                     d=0.06)
    kit.lamp(rx - 6.0, ry - 4.0, height=4.0)
    kit.lamp(rx + 6.0, ry - 4.0, height=4.0)
    kit.vehicle(-8.0, -21.0, 0, "#F2F0EA", "van")
    kit.floodlight((px - 14, py - 24, 2.0), (px + 1, py, 30.0), energy=5000, cone_deg=25)
