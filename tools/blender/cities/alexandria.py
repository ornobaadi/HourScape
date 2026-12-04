"""Alexandria: the Citadel of Qaitbay (1477), on the site of the Pharos.

Checked against a Wikipedia aerial photo (4 Dec 2026): a sand-coloured
stone fortress on a rocky peninsula in the Eastern Harbour: an outer
curtain wall with round towers, an inner enclosure, and the square keep in
the middle with round corner towers, crenellations and a small minaret
(the keep held a mosque); the sea on three sides, fishing boats moored in
the harbour. Proportions estimated from the photo. 1 unit = 1.2 m."""
import math

from cities._common import lamps, wash

CITY = {
    "id": "alexandria",
    "title": "Citadel of Qaitbay",
    "places": ["alexandria-eg"],
    "lat": 31.2140, "lon": 29.8856, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (2.5, 0, 9),
}


def merlons(kit, cx, cy, z, w, d, mat, parent=None, step=1.4):
    for side in range(4):
        L = w if side % 2 == 0 else d
        n = max(2, int(L / step))
        for k in range(n):
            t = -L / 2 + (k + 0.5) * L / n
            if side == 0:
                p = (cx + t, cy - d / 2)
            elif side == 1:
                p = (cx + w / 2, cy + t)
            elif side == 2:
                p = (cx - t, cy + d / 2)
            else:
                p = (cx - w / 2, cy - t)
            kit.box("merlon", (p[0], p[1], z), (0.6, 0.6, 0.7), mat, parent, base=True)


def build(kit):
    M, rnd = kit.M, kit.rnd
    stone = kit.mat("qaitbay_stone", "#D9C49A", 0.85)
    shade = kit.mat("qaitbay_shade", "#BFA97E", 0.85)
    rock = kit.mat("harbour_rock", "#8E8A82", 0.9)
    kit.diorama(52)
    kit.water(0, 0, 52, 52, z=0.07)
    kit.box("peninsula", (0, 3, 0), (40, 34, 0.9), rock, base=True)
    kit.box("causeway", (-14, 21, 0), (10, 10, 0.9), rock, base=True)
    kit.box("ground", (0, 3, 0.9), (38, 32, 0.1), kit.mat("fort_yard", "#CDB98F", 0.9), base=True)
    f = kit.empty("Qaitbay", (0, 3.0, 1.0))
    W, D, h = 34.0, 28.0, 4.6
    for (cx, cy, w, d) in [(0, -D / 2, W, 1.4), (0, D / 2, W, 1.4), (-W / 2, 0, 1.4, D), (W / 2, 0, 1.4, D)]:
        kit.box("curtain", (cx, cy, 0), (w, d, h), stone, f, base=True)
    merlons(kit, 0, 0, h, W, D, stone, f, step=1.8)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.cyl("corner_tower", (sx * W / 2, sy * D / 2, (h + 1.4) / 2), 2.4, h + 1.4, stone, 16, f)
    for k in range(3):  # towers along the seaward wall
        kit.cyl("wall_tower", (-10 + k * 10, -D / 2, (h + 1) / 2), 1.8, h + 1, stone, 14, f)
    kit.box("gate", (-W / 2 + 6, D / 2, 0), (4.0, 2.4, h + 1.6), shade, f, base=True)
    # the keep
    kit.box("keep", (0, 1, 0), (13, 13, 11), stone, f, base=True)
    for z in (4.0, 7.5):
        kit.box("keep_band", (0, 1, z), (13.3, 13.3, 0.3), shade, f, base=True)
    for k in range(4):
        e = kit.empty("keep_face", (0, 1, 0), (0, 0, k * math.pi / 2), f)
        for j in (-1, 1):
            kit.opening("keep_win", (j * 3.0, -6.6, 5.2), 0.8, 1.8, 0.3, M.window_glow, e)
        kit.opening("keep_door", (0, -6.6, 0), 1.6, 3.0, 0.3, M.dark, e)
    merlons(kit, 0, 1, 11, 13, 13, stone, f, step=1.2)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.cyl("keep_tower", (sx * 6.5, 1 + sy * 6.5, 6.5), 1.9, 13.0, stone, 16, f)
            kit.cyl("keep_tower_cap", (sx * 6.5, 1 + sy * 6.5, 13.2), 2.1, 0.4, shade, 16, f)
    kit.cyl("minaret", (2.5, 3.5, 13.5), 0.8, 5.0, stone, 12, f)
    kit.cyl("minaret_balcony", (2.5, 3.5, 15.2), 1.1, 0.3, shade, 12, f)
    kit.dome("minaret_cap", (2.5, 3.5, 16.0), 0.8, stone, h=1.0, segs=12, parent=f)
    for bx, by, yaw, c in [(-18, -18, 0.3, "#2E62B5"), (-8, -20, -0.2, "#F4F1E6"), (14, -19, 0.6, "#C8343A"),
                           (22, -8, 1.2, "#F2C200"), (21, 14, 1.4, "#2E62B5")]:
        kit.boat(bx, by, yaw, 5.0, c, cabin=c == "#F4F1E6")
    lamps(kit, ((-12, 20), (-16, 20)), height=4.0)
    wash(kit, (0, 3, 1), 14, 12, energy=1.2)
