"""Mymensingh: Shashi Lodge, the zamindar palace (1905-11).

Checked against a Wikipedia photo (4 Dec 2026): a two-storey building with
deep red walls, ochre-yellow Corinthian columns and pilasters, white
mouldings, a central portico with paired columns under a decorated
pediment, a flat roof with balustrade; lawns and old trees in front, and
the famous white statue in a round fountain pool. Proportions estimated.
1 unit = 1.2 m."""
import math

from cities._common import lamps, wash

CITY = {
    "id": "mymensingh",
    "title": "Shashi Lodge",
    "places": ["mymensingh-bd"],
    "lat": 24.7539, "lon": 90.4073, "tz_hours": 6,
    "north_deg": 0.0,
    "ortho_scale": 88,
    "target": (2.5, 0, 11),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    red = kit.mat("shashi_red", "#B33A2C", 0.85)
    ochre = kit.mat("shashi_ochre", "#E5B94A", 0.7)
    white = kit.mat("shashi_white", "#F4EFE2", 0.7)
    kit.diorama(52)
    kit.box("drive", (0, -8, 0), (8, 22, 0.07), M.plaza, base=True)
    p = kit.empty("ShashiLodge", (0, 8.0, 0))
    W, D, H = 34, 10, 10
    kit.box("body", (0, 0, 0), (W, D, H), red, p, base=True)
    kit.box("plinth", (0, 0, 0), (W + 0.4, D + 0.4, 1.0), white, p, base=True)
    kit.box("floor_band", (0, 0, H * 0.5), (W + 0.3, D + 0.3, 0.45), white, p, base=True)
    kit.box("cornice", (0, 0, H), (W + 0.6, D + 0.6, 0.6), white, p, base=True)
    for k in range(18):
        kit.box("baluster", (-W / 2 + 1 + k * (W - 2) / 17, -D / 2, H + 0.6), (0.3, 0.3, 0.8), white, p, base=True)
    kit.box("rail", (0, -D / 2, H + 1.4), (W, 0.4, 0.25), white, p, base=True)
    for k in range(9):  # yellow pilasters between windows
        x = -W / 2 + 1 + k * (W - 2) / 8
        kit.box("pilaster", (x, -D / 2 - 0.1, 1.0), (0.7, 0.3, H - 1.0), ochre, p, base=True)
        if k < 8:
            xm = x + (W - 2) / 16
            if abs(xm) > 4:
                for z in (1.8, H * 0.58):
                    kit.opening("win", (xm, -D / 2 + 0.1, z), 1.4, 2.8, 0.3, M.window_glow, p, pointed=False)
                    kit.arch("win_hood", (xm, -D / 2 - 0.05, z + 2.1), 1.4, 0.2, 0.25, white, p, segs=8)
    # central portico: paired Corinthian columns, pediment
    po = kit.empty("portico", (0, -D / 2 - 3.0, 0), parent=p)
    kit.box("porch_floor", (0, 0, 0), (9, 6, 1.0), white, po, base=True)
    for sx in (-1, 1):
        for dx in (0.0, 0.9):
            cx = sx * (3.6 - dx)
            kit.cyl("column", (cx, -2.6, 1.0 + (H - 1.4) / 2), 0.38, H - 1.4, ochre, 12, po)
            kit.box("capital", (cx, -2.6, H - 0.5), (0.9, 0.9, 0.5), white, po, base=True)
    kit.box("entablature", (0, 0, H - 0.1), (9.2, 6.2, 0.8), white, po, base=True)
    kit.mesh("pediment_tri", [(-4.8, -3.15, H + 0.7), (4.8, -3.15, H + 0.7), (0, -3.15, H + 3.0),
                              (-4.8, -2.4, H + 0.7), (4.8, -2.4, H + 0.7), (0, -2.4, H + 3.0)],
             [[0, 1, 2], [5, 4, 3], [0, 3, 4, 1], [1, 4, 5, 2], [2, 5, 3, 0]], white, po)
    kit.mesh("pediment_red", [(-3.6, -3.2, H + 1.0), (3.6, -3.2, H + 1.0), (0, -3.2, H + 2.5)], [[0, 1, 2]], red, po)
    kit.opening("door", (0, -D / 2 + 0.1, 1.0), 2.2, 3.8, 0.3, M.window_glow, p, pointed=False)
    # fountain with the white statue
    kit.cyl("pool", (0, -14.0, 0.35), 4.0, 0.7, white, 32)
    kit.cyl("pool_water", (0, -14.0, 0.74), 3.6, 0.1, M.water, 32)
    kit.cyl("statue_plinth", (0, -14.0, 1.4), 0.6, 1.4, white, 12)
    kit.cyl("statue_body", (0, -14.0, 2.9), 0.32, 1.7, white, 10, r2=0.22)
    kit.ico("statue_head", (0, -14.0, 3.95), 0.25, white)
    for x, y in [(-20, -14), (20, -14), (-15, -20), (15, -20), (-21, 0), (21, 1), (-16, 20), (16, 20)]:
        kit.tree(x, y, rnd.uniform(1.1, 1.4))
    for x in (-8, 8):
        kit.palm(x, -19, 0.85)
    lamps(kit, ((-5, -18), (5, -18)), height=4.0)
    wash(kit, (0, 8, 0), 13, 17, energy=1.1)
