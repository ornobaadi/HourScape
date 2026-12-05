"""Vientiane: Patuxai, the victory gate (1957-68).

Reference: Wikipedia (Patuxai; 6 Dec 2026) and general knowledge of
published photos, shapes and colours only: a square concrete gate of
pale sandstone colour, four massive piers carrying arches on all four
sides, a heavy attic storey with a terrace, and five Lao tiered towers
on top (one large in the middle, four at the corners) with gilded
finials; a fountain and lawns in the park in front on Lane Xang Avenue.
1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "vientiane",
    "national_of": "LA",
    "title": "Patuxai",
    "places": ["vientiane-la"],
    "lat": 17.967, "lon": 102.600, "tz_hours": 7,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (1.0, 0, 13),
}


def lao_tower(kit, x, y, z, s, stone, gold):
    """A square tiered tower: steps narrowing upward, then a gilded spike."""
    prof = [(3.2, 0), (3.2, 1.2), (2.6, 1.2), (2.6, 2.6), (2.0, 2.6), (2.0, 4.0), (1.4, 4.0),
            (1.4, 5.4), (0.9, 5.4), (0.55, 7.2)]
    kit.lathe("lao_tower", [(r * s, h * s) for r, h in prof], stone, 4, loc=(x, y, z), rot=(0, 0, math.pi / 4))
    kit.cyl("tower_finial", (x, y, z + 7.0 * s + 1.4 * s), 0.5 * s, 2.8 * s, gold, 8, r2=0.05)


def build(kit):
    M = kit.M
    stone = kit.mat("patuxai_stone", "#DCCDA8", 0.8)
    trim = kit.mat("patuxai_trim", "#C4AF86", 0.8)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("park", (0, -2, 0), (46, 30, 0.06), M.plaza, base=True)
    for sx in (-1, 1):
        kit.box("lawn", (sx * 14, -9, 0.06), (13, 12, 0.1), M.grass, base=True)
    kit.cyl("fountain_pool", (0, -12, 0.25), 4.5, 0.5, M.stone, 32)
    kit.cyl("fountain_water", (0, -12, 0.45), 4.0, 0.12, M.water, 32)
    kit.cyl("fountain_jet", (0, -12, 1.6), 0.35, 2.4, kit.mat("spray", "#E6F0F6", 0.2), 8, r2=0.1)

    cx, cy = 0.0, 7.0
    kit.box("gate_plinth", (cx, cy, 0.06), (19, 19, 1.0), trim, base=True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.box("gate_pier", (cx + sx * 5.5, cy + sy * 5.5, 1.0), (5.0, 5.0, 14.2), stone, base=True)
    kit.box("gate_attic", (cx, cy, 15.0), (16.4, 16.4, 5.2), stone, base=True)
    kit.box("attic_band", (cx, cy, 15.0), (16.8, 16.8, 0.8), trim, base=True)
    kit.box("attic_cornice", (cx, cy, 19.9), (17.6, 17.6, 0.7), trim, base=True)
    kit.box("terrace", (cx, cy, 20.5), (15.4, 15.4, 0.6), stone, base=True)
    for k in range(4):   # the pointed arch bands on the four faces
        a = k * math.pi / 2
        ox, oy = -math.sin(a) * 8.15, -math.cos(a) * 8.15
        kit.arch("gate_arch", (cx + ox, cy + oy, 9.6), 6.0, 0.7, 0.6, trim, rot=(0, 0, a), pointed=True)
        for d in (-1, 1):   # the panels either side, set into the piers
            px = cx + ox * 0.995 + math.cos(a) * d * 5.5
            py = cy + oy * 0.995 - math.sin(a) * d * 5.5
            kit.box("pier_panel", (px, py, 3.0), (2.6 if a % math.pi == 0 else 0.3, 0.3 if a % math.pi == 0 else 2.6, 9.0),
                    trim, base=True)
    lao_tower(kit, cx, cy, 21.1, 1.0, stone, M.gold)
    for sx in (-1, 1):
        for sy in (-1, 1):
            lao_tower(kit, cx + sx * 6.0, cy + sy * 6.0, 21.1, 0.5, stone, M.gold)
    wash(kit, (cx, cy, 0), 30.0, 10.0, energy=0.9)

    for x in (-20, -14, 14, 20):
        kit.palm(x, 4, 0.95)
        kit.palm(x, 14, 0.9)
    for x in (-21, -16, 16, 21):
        kit.tree(x, -6, 0.8)
    lamps(kit, ((-9, -16.5), (9, -16.5), (-9, -4), (9, -4)))
    traffic(kit, [(-15, 0, "#E7E2D6"), (-3, 1, "#C23A2E", "van"), (12, 0, "#2E3A55"), (19, 1, "#F2F0EA")])
