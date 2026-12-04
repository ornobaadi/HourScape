"""Barishal: the launch terminal on the Kirtankhola river.

Checked against a Wikipedia aerial photo of the Barishal launch terminal
(4 Dec 2026): several big white multi-deck passenger launches moored side by
side at pontoons along the river, the town packed behind. Launch hulls are
long and narrow with three or four stacked decks, rows of windows, coloured
stripes and a small wheelhouse on top. Not to scale: the river is
compressed so three launches fit. 1 unit = 1.2 m."""
import math

from cities._common import lamps, three_wheeler

CITY = {
    "id": "barishal",
    "title": "Barishal Launch Terminal",
    "places": ["barishal-bd"],
    "lat": 22.7010, "lon": 90.3707, "tz_hours": 6,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (2.5, 0, 12),
}

STRIPES = ["#C8343A", "#2E62B5", "#1F8A5A"]


def launch(kit, x, y, stripe, length=26.0, decks=4):
    M = kit.M
    e = kit.empty("launch", (x, y, 0.1))
    white = kit.mat("launch_white", "#F4F3EE", 0.5)
    col = kit.mat(f"launch_{stripe}", stripe, 0.5)
    hull = kit.mat("launch_hull", "#2B2E3A", 0.6)
    w = 5.2
    kit.prism("hull", [(-length / 2, -w / 2), (length * 0.34, -w / 2), (length / 2, 0), (length * 0.34, w / 2),
                       (-length / 2, w / 2)], 1.6, hull, parent=e)
    kit.prism("hull_band", [(-length / 2, -w / 2 - 0.02), (length * 0.34, -w / 2 - 0.02), (length / 2 + 0.02, 0),
                            (length * 0.34, w / 2 + 0.02), (-length / 2, w / 2 + 0.02)], 0.5, col, z=1.6, parent=e)
    z = 2.1
    for d in range(decks):
        l = length * (0.86 - d * 0.1)
        x0 = -length / 2 + 0.4 + d * 0.8
        kit.box("deck", (x0 + l / 2 - 0.4, 0, z), (l - 0.8, w - 0.3 - d * 0.3, 2.0), white, e, base=True)
        kit.box("windows", (x0 + l / 2 - 0.4, 0, z + 0.8), (l - 1.4, w - 0.25 - d * 0.3, 0.55), M.window_glow, e,
                base=True)
        kit.box("deck_stripe", (x0 + l / 2 - 0.4, 0, z + 1.75), (l - 0.7, w - 0.2 - d * 0.3, 0.25), col, e, base=True)
        z += 2.0
    kit.box("wheelhouse", (length * 0.18, 0, z), (3.0, 2.6, 1.6), white, e, base=True)
    kit.box("wheel_glass", (length * 0.18 + 1.52, 0, z + 0.6), (0.06, 2.2, 0.6), M.window_glow, e, base=True)
    kit.cyl("mast", (length * 0.18 - 0.6, 0, z + 2.6), 0.08, 2.6, M.pole, 6, e)
    return e


def build(kit):
    M, rnd = kit.M, kit.rnd
    kit.set_walls(["#F2E7CF", "#E8C9A8", "#CFE3DA", "#F1D9D0", "#E9E2B4", "#D8DDE8"])
    kit.diorama(52)
    kit.water(0, -9.0, 52, 34, z=0.07)  # the Kirtankhola
    kit.box("bank", (0, 17.0, 0), (52, 18, 0.5), M.plaza, base=True)
    kit.box("quay", (0, 8.6, 0), (52, 1.6, 0.9), M.stone, base=True)
    for k in range(3):  # pontoons
        kit.box("pontoon", (-14 + k * 14, 5.6, 0.07), (10, 3.0, 0.9), kit.mat("pontoon", "#5C6270", 0.7), base=True)
        kit.box("gangway", (-14 + k * 14, 7.6, 0.9), (2.0, 2.6, 0.2), M.iron, base=True)
    for (yy, stripe, L, dk) in [(1.4, STRIPES[0], 28, 4), (-5.6, STRIPES[1], 26, 4), (-12.6, STRIPES[2], 24, 3)]:
        launch(kit, -2.0 + (yy * 0.2), yy, stripe, L, dk)
    for bx, by, yaw, c in [(16, -19, 0.6, "#8A5A3C"), (-18, -18, -0.4, "#2E62B5"), (20, -6, 0.2, "#B5462F")]:
        kit.boat(bx, by, yaw, 5.0, c, cabin=False)
    # terminal building and the town
    kit.box("terminal", (0, 13.0, 0.5), (16, 5, 5), kit.mat("terminal", "#EEE7D7", 0.8), base=True)
    kit.box("terminal_sign", (0, 10.4, 4.0), (8, 0.2, 1.0), kit.mat("sign_green", "#1F7A55", 0.5), base=True)
    kit.building_row(-25.5, -9, 15.0, 7.0, (7, 12))
    kit.building_row(9, 25.8, 15.0, 7.0, (7, 13))
    kit.building_row(-25.5, 25.8, 22.0, 6.0, (9, 15))
    for x in (-24, -14, 14, 24):
        kit.tree(x, 10.5, 0.8)
    three_wheeler(kit, -18, 11.4, 0, "#2F9A62")
    three_wheeler(kit, 12, 11.4, math.pi, "#2F9A62")
    lamps(kit, ((-20, 9.4), (-6, 9.4), (8, 9.4), (22, 9.4)), height=4.5)
