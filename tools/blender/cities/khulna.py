"""Khulna division: the Sixty Dome Mosque (Shat Gombuj Masjid), Bagerhat,
15th century, UNESCO World Heritage.

Checked against a Wikipedia photo (4 Dec 2026): a long, low red-brick hall,
rows of small hemispherical domes, round corner towers with their own little
domes, a row of arched doorways on the front (east) with the centre one
larger, a slightly curved cornice. Published size ~49 x 33 m, walls ~7 m;
77 domes (7 rows x 11 bays), the central nave roofed with hut-shaped
(chauchala) vaults. Here scaled to 0.8 so the garden and pond fit.
1 unit = 1.2 m."""
import math

from cities._common import lamps, wash

CITY = {
    "id": "khulna",
    "title": "Sixty Dome Mosque",
    "places": ["khulna-bd", "bagerhat-bd"],
    "lat": 22.6745, "lon": 89.7418, "tz_hours": 6,
    "north_deg": 0.0,
    "ortho_scale": 84,
    "target": (2.5, 0, 9),
}

S = 0.8 / 1.2


def build(kit):
    M, rnd = kit.M, kit.rnd
    brick = kit.mat("bagerhat_brick", "#B4583A", 0.9)
    brick_dark = kit.mat("bagerhat_brick_dark", "#8E4129", 0.9)
    kit.diorama(52)
    kit.box("lawn_path", (0, -14, 0.0), (5.0, 16, 0.07), kit.mat("brick_path", "#B9785A", 0.9), base=True)
    for sx in (-1, 1):  # clipped hedges along the path
        for k in range(5):
            kit.box("hedge", (sx * 3.4, -20 + k * 3.2, 0.06), (1.2, 2.4, 1.0), M.leaves[0], base=True)
    kit.water(-17.0, 12.0, 15.0, 22.0, z=0.07)  # Ghora Dighi side
    kit.box("ghat", (-9.0, 12.0, 0), (1.6, 6.0, 0.4), brick, base=True)

    m = kit.empty("ShatGombuj", (0, 4.0, 0))
    W, D, H = 49 * S, 33 * S, 7 * S
    kit.box("hall", (0, 0, 0), (W, D, H), brick, m, base=True)
    kit.box("cornice", (0, 0, H), (W + 0.4, D + 0.4, 0.5), brick_dark, m, base=True)
    for k in range(11):  # front doorways (east face -> -Y here)
        x = -W / 2 + W * (k + 0.5) / 11
        big = k == 5
        kit.opening("door", (x, -D / 2 + 0.15, 0), 1.7 if big else 1.2, 3.4 if big else 2.6, 0.4, M.window_glow, m)
        kit.arch("door_frame", (x, -D / 2 - 0.05, (3.4 if big else 2.6) - 0.6), 1.7 if big else 1.2, 0.25, 0.3,
                 brick_dark, m, segs=8, pointed=True)
    for k in range(7):  # side doorways
        y = -D / 2 + D * (k + 0.5) / 7
        kit.opening("side_door", (W / 2 - 0.15, y, 0), 1.1, 2.4, 0.4, M.window_glow, m, rot=(0, 0, math.pi / 2))
    dome_r = 1.35
    for row in range(7):
        for col in range(11):
            x = -W / 2 + W * (col + 0.5) / 11
            y = -D / 2 + D * (row + 0.5) / 7
            if col == 5:  # central nave: hut-shaped chauchala vaults
                kit.prism("chauchala", [(-1.3, -1.6), (1.3, -1.6), (1.3, 1.6), (-1.3, 1.6)], 1.4, brick,
                          loc=(x, y, H + 0.5), parent=m, top_scale=0.35)
            else:
                kit.cyl("dome_base", (x, y, H + 0.65), dome_r * 0.95, 0.3, brick_dark, 12, m)
                kit.dome("dome", (x, y, H + 0.8), dome_r, brick, h=dome_r * 0.85, segs=14, parent=m)
    for sx in (-1, 1):  # round corner towers, slightly tapered, with domes
        for sy in (-1, 1):
            tx, ty = sx * W / 2, sy * D / 2
            kit.cyl("corner_tower", (tx, ty, (H + 1.6) / 2), 1.6, H + 1.6, brick, 16, m, r2=1.3)
            for z in (H * 0.35, H * 0.7):
                kit.cyl("tower_band", (tx, ty, z), 1.65, 0.2, brick_dark, 16, m)
            kit.dome("tower_dome", (tx, ty, H + 1.6), 1.3, brick_dark, h=1.2, segs=14, parent=m)

    for x, y in [(-22, -18), (22, -18), (21, -6), (-23, -4), (20, 18), (8, 21), (-4, 22), (22, 8)]:
        kit.palm(x, y, rnd.uniform(0.8, 1.0))
    for x, y in [(-12, -20), (12, -21), (16, -12), (-16, -12)]:
        kit.tree(x, y, rnd.uniform(0.9, 1.1))
    lamps(kit, ((-6, -20), (6, -20)), height=3.5)
    wash(kit, (0, 4, 0), 6, 18, energy=0.7)
