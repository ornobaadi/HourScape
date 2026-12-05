"""Thimphu: Tashichho Dzong.

Checked against Wikipedia (Tashichho Dzong; 6 Dec 2026), shapes and
colours only: a long fortress-monastery of whitewashed walls that lean
in slightly, a broad red-ochre band (kemar) under the eaves, rows of
small dark windows, shallow two-tier roofs with deep eaves and gilded
pinnacles; a tall central tower (utse) rising out of the inner courtyard;
corner towers; the green valley and wooded hills of the Wang Chu around it.
Shortened to fit the tile. 1 unit = 1.5 m."""
import math

from cities._common import eave_roof, lamps, traffic, wash

CITY = {
    "id": "thimphu",
    "national_of": "BT",
    "title": "Tashichho Dzong",
    "places": ["thimphu-bt"],
    "lat": 27.4897, "lon": 89.6346, "tz_hours": 6,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 3, 8),
}


def wing(kit, center, w, d, h, white, kemar, roof, rot=0.0):
    """A whitewashed range with the red kemar band and a deep-eaved roof."""
    x, y = center
    kit.prism("dzong_wall", [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)], h, white,
              loc=(x, y, 0), rot=(0, 0, rot), top_scale=0.97)
    kit.box("kemar", (x, y, h - 1.4), (w * 0.97 + 0.1, d * 0.97 + 0.1, 1.4), kemar, base=True, rot=(0, 0, rot))
    eave_roof(kit, (x, y, h), w + 1.6, d + 1.6, 1.4, roof, flare=1.0, top_scale=0.7)


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("dzong_white", "#F2EFE6", 0.85)
    kemar = kit.mat("dzong_kemar", "#8E3B2C", 0.85)
    roof = kit.mat("dzong_roof", "#5C6B4E", 0.7)
    gold = kit.mat("dzong_gold", "#D6A63C", 0.3)
    wood = kit.mat("dzong_wood", "#6E3A26", 0.8)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("dzong_lawn_path", (0, -14.0, 0), (6.0, 8.0, 0.06), M.plaza, base=True)

    cx, cy = 0.0, 3.0
    W, D = 30.0, 18.0
    kit.box("courtyard", (cx, cy, 0), (W, D, 0.08), kit.mat("courtyard_flags", "#CFC6B5", 0.9), base=True)
    # the four ranges round the courtyard
    wing(kit, (cx, cy - D / 2 + 2.5), W, 5.0, 8.0, white, kemar, roof)
    wing(kit, (cx, cy + D / 2 - 2.5), W, 5.0, 8.0, white, kemar, roof)
    for sx in (-1, 1):
        wing(kit, (cx + sx * (W / 2 - 2.5), cy), 5.0, D - 10.0, 8.0, white, kemar, roof)
    # corner towers, a storey taller
    for sx in (-1, 1):
        for sy in (-1, 1):
            tx, ty = cx + sx * (W / 2 - 2.0), cy + sy * (D / 2 - 2.0)
            wing(kit, (tx, ty), 6.0, 6.0, 10.5, white, kemar, roof)
            kit.cyl("pinnacle", (tx, ty, 10.5 + 1.4 + 0.8), 0.35, 1.6, gold, 8, r2=0.05)
    # windows: rows of small dark frames on the front and camera-side faces
    for r in range(2):
        z = 2.2 + r * 2.4
        for k in range(9):
            x = cx - 11.0 + k * 2.75
            kit.box("dzong_window", (x, cy - D / 2 - 0.02, z), (1.0, 0.2, 1.1), wood if r == 0 else M.window_glow, base=True)
        for k in range(3):
            y = cy - 2.6 + k * 2.6
            kit.box("dzong_window", (cx + W / 2 + 0.02, y, z), (0.2, 1.0, 1.1), wood if r == 0 else M.window_glow, base=True)
    kit.opening("dzong_gate", (cx, cy - D / 2 + 0.05, 0.08), 2.4, 3.4, 0.3, M.dark, pointed=False)

    # the utse: the central tower, two tiers of roof and a gilded crown
    kit.box("utse", (cx, cy, 0.08), (7.0, 6.0, 13.0), white, base=True)
    kit.box("utse_kemar", (cx, cy, 11.4), (7.1, 6.1, 1.6), kemar, base=True)
    eave_roof(kit, (cx, cy, 13.08), 9.0, 8.0, 1.6, roof, flare=1.0, top_scale=0.6)
    kit.box("utse_upper", (cx, cy, 14.6), (4.0, 3.6, 2.2), kemar, base=True)
    eave_roof(kit, (cx, cy, 16.8), 5.6, 5.2, 1.4, gold, flare=1.0, top_scale=0.3)
    kit.cyl("utse_finial", (cx, cy, 18.2 + 1.0), 0.45, 2.0, gold, 8, r2=0.1)
    for r in range(3):
        kit.box("utse_window", (cx, cy - 3.02, 3.0 + r * 2.8), (3.0, 0.2, 1.2), wood, base=True)

    # the valley: wooded hills behind, terraced fields in front
    hill = kit.mat("valley_forest", "#3E6B43", 0.95)
    for (x0, x1, h) in ((-26.0, -6.0, 10.0), (-10.0, 12.0, 13.0), (8.0, 26.0, 9.0)):
        kit.prism("hill", [(x0, 14.5), (x1, 14.5), (x1, 25.8), (x0, 25.8)], h, hill, top_scale=0.3)
    for k, x in enumerate((-18.0, -9.0, 9.0, 18.0)):
        kit.box("terrace", (x, -14.5, 0), (7.5, 6.0, 0.35 + (k % 2) * 0.2), kit.mat("terrace", "#9BB65E", 0.9),
                base=True)
    for (x, y) in ((-22, -6), (22, -6), (-22, 9), (22, 10)):
        kit.conifer(x, y, rnd.uniform(0.9, 1.1))
    wash(kit, (0.0, 3.0, 0.0), 14.0, 15.0, energy=0.3)
    lamps(kit, ((-5, -16.5), (5, -16.5), (-14, -10), (14, -10)))
    traffic(kit, [(-15, 0, "#E7E2D6"), (2, 1, "#C9302C"), (16, 0, "#2E5E9E")])
