"""Sofia: St Alexander Nevsky Cathedral (1882-1912).

Reference: Wikipedia (Saint Alexander Nevsky Cathedral, Sofia; 6 Dec
2026) and general knowledge of published photos, shapes and colours
only: a neo-Byzantine cross-domed church of pale stone, a gilded main
dome on a tall drum over a cluster of green copper half-domes and
smaller domes, a broad arcaded porch on the west front and a tall bell
tower with its own gilded dome; a wide square of paving and lawns
around it. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "sofia",
    "national_of": "BG",
    "title": "Alexander Nevsky Cathedral",
    "places": ["sofia-bg"],
    "lat": 42.6958, "lon": 23.3328, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (1.0, 0, 13),
}


def drum_dome(kit, x, y, z, r, h_drum, wall, dome_mat, gold, cross=True, windows=8):
    kit.cyl("drum", (x, y, z + h_drum / 2), r, h_drum, wall, 16)
    kit.cyl("drum_cornice", (x, y, z + h_drum + 0.15), r + 0.3, 0.3, wall, 16)
    for i in range(windows):
        a = 2 * math.pi * (i + 0.5) / windows
        kit.box("drum_window", (x + math.cos(a) * (r - 0.05), y + math.sin(a) * (r - 0.05), z + h_drum * 0.3),
                (0.5, 0.5, h_drum * 0.45), kit.M.window_glow, rot=(0, 0, a), base=True)
    kit.dome("dome", (x, y, z + h_drum + 0.25), r + 0.15, dome_mat, h=(r + 0.15) * 1.05)
    if cross:
        top = z + h_drum + 0.25 + (r + 0.15) * 1.05
        kit.cyl("cross_post", (x, y, top + 1.0), 0.12, 2.2, gold, 6)
        kit.box("cross_bar", (x, y, top + 1.4), (1.0, 0.15, 0.15), gold)


def build(kit):
    M = kit.M
    wall = kit.mat("nevsky_stone", "#E8E0CE", 0.8)
    band = kit.mat("nevsky_band", "#C9B79A", 0.8)
    green = kit.mat("nevsky_copper", "#5F9A86", 0.45)
    gold = kit.mat("nevsky_gold", "#D9AE45", 0.3)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("square", (0, -1, 0), (48, 34, 0.06), kit.mat("square_paving", "#C9C2B4", 0.9), base=True)
    for sx in (-1, 1):
        kit.box("lawn", (sx * 17, -9, 0.06), (12, 12, 0.1), M.grass, base=True)

    cx, cy = 1.0, 6.0
    kit.box("base_course", (cx, cy, 0.06), (24, 26, 0.8), band, base=True)
    kit.box("nave", (cx, cy, 0.8), (14, 24, 9.0), wall, base=True)
    kit.box("transept", (cx, cy + 2, 0.8), (22, 12, 8.6), wall, base=True)
    # the porch on the west front: arcade and low green roof
    kit.box("porch", (cx, cy - 13.4, 0.8), (18, 4.0, 5.2), wall, base=True)
    for i in range(5):
        kit.opening("porch_arch", (cx - 6.4 + i * 3.2, cy - 15.35, 0.8), 2.0, 3.8, 0.12, M.window_glow, pointed=False)
    kit.prism("porch_roof", [(-9.3, -2.2), (9.3, -2.2), (9.3, 2.2), (-9.3, 2.2)], 1.4, green,
              loc=(cx, cy - 13.4, 6.0), top_scale=0.5)
    # half domes stepping up to the centre
    for (dx, dy, r, z) in ((0, -10.0, 4.4, 9.8), (0, 13.0, 4.4, 9.4), (-9.6, 2.0, 3.6, 9.4), (11.6, 2.0, 3.6, 9.4)):
        kit.dome("half_dome", (cx + dx, cy + dy, z), r, green, h=r * 0.8)
    for sx in (-1, 1):
        for sy in (-1, 1):
            drum_dome(kit, cx + sx * 5.4, cy + 2 + sy * 6.0, 9.6, 1.6, 2.4, wall, green, gold)
    kit.box("crossing", (cx, cy + 2, 9.6), (10, 10, 4.0), wall, base=True)
    drum_dome(kit, cx, cy + 2, 13.6, 4.4, 5.6, wall, gold, gold, windows=12)
    # the bell tower on the west front, left
    bx, by = cx - 10.5, cy - 13.0
    kit.box("belfry", (bx, by, 0.06), (5.0, 5.0, 19.0), wall, base=True)
    kit.opening("belfry_arch", (bx, by - 2.48, 12.5), 2.4, 4.2, 0.12, M.dark, pointed=False)
    kit.opening("belfry_arch_side", (bx + 2.48, by, 12.5), 2.4, 4.2, 0.12, M.dark, pointed=False,
                rot=(0, 0, math.pi / 2))
    kit.box("belfry_band", (bx, by, 18.6), (5.6, 5.6, 0.6), band, base=True)
    drum_dome(kit, bx, by, 19.2, 1.9, 2.6, wall, gold, gold)
    wash(kit, (cx, cy, 0), 28.0, 14.0, energy=1.0)

    for x, y in ((-21, -2), (-21, 8), (22, -2), (22, 8), (-20, 18), (21, 18)):
        kit.tree(x, y, 1.0)
    lamps(kit, ((-12, -16.5), (12, -16.5), (-15, 0), (17, 0)))
    traffic(kit, [(-14, 0, "#F2C31B", "taxi"), (4, 1, "#2B2D33"), (16, 0, "#E7E2D6", "bus")])
