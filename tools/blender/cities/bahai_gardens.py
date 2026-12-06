"""Haifa, Israel: the Baha'i Gardens and the Shrine of the Bab.

Drawn from general knowledge of published photos, shapes and colours
only: the nineteen terraces of the Baha'i Gardens (completed 2001)
running straight up the slope of Mount Carmel, a central stair between
symmetrical lawns, flower borders, low walls and rows of slim dark
cypresses; halfway up, the Shrine of the Bab (1953): a square base of
pale stone with an arcade of tall slender columns, an octagonal drum
with tall windows and a gleaming golden dome; the German Colony avenue
at the foot, the town climbing the green ridge beside the gardens.
The national scene for Israel, placed at Haifa. 1 unit = 4 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "bahai_gardens",
    "national_of": "IL",
    "title": "Baha'i Gardens, Haifa",
    "places": ["haifa-il"],
    "lat": 32.8143, "lon": 34.9874, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 5, 11),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    lawn = kit.mat("bahai_lawn", "#7DBA5A", 0.9)
    lawn2 = kit.mat("bahai_lawn_dark", "#6AA64C", 0.9)
    stone = kit.mat("bahai_stone", "#E9E2D2", 0.75)
    gold = kit.mat("bahai_gold", "#D9AA3E", 0.25)
    flowers = kit.mat("bahai_flowers", "#D9534F", 0.8)
    cypress = kit.mat("cypress", "#2C5A36", 0.9)
    carmel = kit.mat("carmel_green", "#5E8A4E", 0.95)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("avenue_plaza", (0, -15.5, 0), (14.0, 4.6, 0.12), M.plaza, base=True)

    # the terraces climbing away from the camera
    n = 12
    step_h, step_d = 1.5, 3.2
    for k in range(n):
        y0 = -13.0 + k * step_d
        z = k * step_h
        w = 30.0 - k * 0.8
        # the hillside block under this terrace
        kit.box("terrace_fill", (0, y0 + step_d / 2, 0), (52, step_d, z + step_h), carmel, base=True)
        for sx in (-1, 1):
            kit.box("lawn", (sx * (w / 4 + 1.2), y0 + step_d / 2, z + step_h), (w / 2 - 2.4, step_d - 0.6, 0.12),
                    lawn if k % 2 else lawn2, base=True)
            kit.box("border", (sx * (w / 4 + 1.2), y0 + 0.35, z + step_h), (w / 2 - 2.4, 0.5, 0.25), flowers,
                    base=True)
            kit.box("terrace_wall", (sx * (w / 4 + 1.2), y0 + 0.05, z), (w / 2 - 2.4, 0.3, step_h + 0.35), stone,
                    base=True)
            for c in (0.2, 0.95):
                cx = sx * (w / 2 * c + 1.4)
                kit.cyl("cypress", (cx, y0 + step_d - 0.6, z + step_h + 1.6), 0.4, 3.2, cypress, 8, r2=0.08)
        kit.box("stair", (0, y0 + step_d / 2 - 0.12, z), (2.4, step_d + 0.02, step_h + 0.2), stone, base=True)
        kit.box("stair_rail", (-1.3, y0 + step_d / 2, z + step_h), (0.15, step_d, 0.5), stone, base=True)
        kit.box("stair_rail", (1.3, y0 + step_d / 2, z + step_h), (0.15, step_d, 0.5), stone, base=True)

    # the Shrine of the Bab on the middle terrace
    k0 = 6
    sz = k0 * step_h + step_h + 0.35
    sy = -13.0 + k0 * step_d + step_d / 2 + 1.0
    kit.box("shrine_terrace", (0, sy - 0.15, 0), (14.0, 9.0, sz), stone, base=True)
    kit.box("shrine_base", (0, sy, sz), (7.0, 7.0, 3.6), stone, base=True)
    for side in range(4):
        a = side * math.pi / 2
        for k in range(5):
            t = -2.8 + k * 1.4
            x = math.cos(a) * 3.9 - math.sin(a) * t
            y = sy + math.sin(a) * 3.9 + math.cos(a) * t
            kit.cyl("shrine_column", (x, y, sz + 1.8), 0.18, 3.6, stone, 8)
    kit.box("arcade_cap", (0, sy, sz + 3.6), (8.4, 8.4, 0.5), stone, base=True)
    for sx in (-1, 1):
        for syy in (-1, 1):
            kit.cyl("corner_finial", (sx * 4.0, sy + syy * 4.0, sz + 4.1 + 0.4), 0.25, 0.8, stone, 8, r2=0.05)
    kit.cyl("parapet_drum", (0, sy, sz + 4.1 + 1.0), 3.0, 2.0, stone, 8, rot=(0, 0, math.pi / 8))
    kit.cyl("drum", (0, sy, sz + 6.1 + 1.6), 2.4, 3.2, stone, 8, rot=(0, 0, math.pi / 8))
    for k in range(8):
        a = 2 * math.pi * k / 8
        kit.opening("drum_window", (2.25 * math.cos(a), sy + 2.25 * math.sin(a), sz + 6.5), 0.7, 2.2, 0.15,
                    M.window_glow, rot=(0, 0, a + math.pi / 2))
    kit.lathe("golden_dome", [(2.5, 0.0), (2.6, 0.8), (2.4, 1.9), (1.8, 3.0), (0.9, 3.8), (0.3, 4.2), (0.0, 4.3)],
              gold, 24, loc=(0, sy, sz + 9.3))
    kit.cyl("dome_lantern", (0, sy, sz + 13.6 + 0.5), 0.3, 1.0, gold, 8)

    # the town on the ridge beside the gardens
    plain = [kit.mat(f"haifa_wall_{c}", c, 0.85) for c in ("#EFE9DE", "#E5DCC8", "#F2EEE4", "#D9CDB6")]
    spots = [(-1, 1, 20.0), (-1, 3, 22.5), (-1, 5, 19.5), (-1, 7, 22.0), (-1, 9, 20.0), (-1, 11, 22.5),
             (1, 2, 21.0), (1, 4, 19.5), (1, 6, 22.5), (1, 8, 20.0), (1, 10, 22.0), (1, 11, 18.5)]
    for sx, kk, ax in spots:
        x = sx * ax
        y = -13.0 + kk * step_d + step_d / 2
        z = kk * step_h + step_h
        e = kit.empty("ridge_house", (x, y, z))
        hh = rnd.uniform(3.0, 5.0)
        kit.box("house", (0, 0, 0), (3.8, 2.6, hh), rnd.choice(plain), e, base=True)
        for wx in (-0.9, 0.9):
            kit.box("house_window", (wx, -1.33, hh * 0.45), (0.7, 0.08, 1.0), M.window_glow, e, base=True)
    wash(kit, (0, sy, sz), 14.0, 6.0, energy=0.22)
    lamps(kit, ((-6, -16.5), (6, -16.5)))
    for k in range(0, n, 2):
        y0 = -13.0 + k * step_d + step_d / 2
        kit.lamp(-1.6, y0, height=k * step_h + step_h + 2.4, energy=250.0)
        kit.lamp(1.6, y0, height=k * step_h + step_h + 2.4, energy=250.0)
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#2B2D33"), (10, 0, "#3E78B8"), (21, 1, "#E8C547", "van")])
