"""Andorra la Vella: Casa de la Vall under the Pyrenees.

Drawn from general knowledge of published photos, shapes and colours
only: the 16th-century fortified house that was Andorra's parliament, of
rough grey-brown rubble stone with a slate roof, a square tower with a
pyramid roof and a round turret on one corner, small windows; on the
square of the old town above the Gran Valira river, tall stone and
slate-roofed buildings around, and the steep wooded mountains of the
Pyrenees behind. 1 unit = 1.2 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "andorra_la_vella",
    "national_of": "AD",
    "title": "Casa de la Vall",
    "places": ["andorra-la-vella-ad"],
    "lat": 42.5068, "lon": 1.5218, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 4, 10),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    rubble = kit.mat("vall_rubble", "#8E8170", 0.95)
    quoin = kit.mat("vall_quoin", "#B3A792", 0.9)
    slate = kit.mat("pyrenees_slate", "#4D545C", 0.7)
    wood = kit.mat("vall_wood", "#5A3E2B", 0.8)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("square", (0, -8.0, 0), (30.0, 18.0, 0.06), kit.mat("old_square", "#B7AE9F", 0.9), base=True)
    kit.box("river", (0, 13.0, 0), (52, 4.0, 0.05), M.water, base=True)

    # the house: rubble walls, hipped slate roof, the tower and the round turret
    hx, hy = -2.0, 2.0
    W, D, H = 14.0, 9.0, 9.0
    kit.box("casa", (hx, hy + D / 2, 0.06), (W, D, H), rubble, base=True)
    for sx in (-1, 1):
        kit.box("quoin", (hx + sx * (W / 2 - 0.25), hy + 0.25, 0.06), (0.6, 0.6, H), quoin, base=True)
    kit.prism("casa_roof", [(-W / 2 - 0.5, -D / 2 - 0.5), (W / 2 + 0.5, -D / 2 - 0.5), (W / 2 + 0.5, D / 2 + 0.5),
                            (-W / 2 - 0.5, D / 2 + 0.5)], 3.0, slate, loc=(hx, hy + D / 2, 0.06 + H), top_scale=0.35)
    for row, z in enumerate((1.4, 5.4)):
        for k in range(4):
            x = hx - W / 2 + 2.0 + k * 3.3
            kit.box("window_frame", (x, hy - 0.06, z), (1.3, 0.12, 1.8), quoin, base=True)
            kit.box("window", (x, hy - 0.1, z + 0.2), (0.9, 0.1, 1.4), M.window_glow, base=True)
    kit.box("door", (hx - 0.5, hy - 0.08, 0.06), (1.8, 0.16, 3.0), wood, base=True)
    kit.box("balcony", (hx + 3.0, hy - 0.6, 5.0), (3.0, 1.2, 0.2), wood, base=True)
    # the square tower at the back left
    tx, ty = hx - W / 2 + 2.0, hy + D - 2.0
    kit.box("vall_tower", (tx, ty, 0.06), (4.0, 4.0, 13.5), rubble, base=True)
    kit.prism("tower_roof", [(-2.3, -2.3), (2.3, -2.3), (2.3, 2.3), (-2.3, 2.3)], 3.4, slate, loc=(tx, ty, 13.56),
              top_scale=0.05)
    kit.box("tower_window", (tx, ty - 2.06, 10.5), (0.8, 0.12, 1.2), M.window_glow, base=True)
    # the round corner turret at the front right
    rx, ry = hx + W / 2, hy
    kit.cyl("turret", (rx, ry, 4.0 + 3.0), 1.2, 6.0, rubble, 14)
    kit.cyl("turret_corbel", (rx, ry, 3.6 + 0.2), 0.8, 0.8, rubble, 14, r2=1.2)
    kit.cyl("turret_roof", (rx, ry, 10.0 + 1.5), 1.45, 3.0, slate, 14, r2=0.0)

    # old-town buildings around the square, the mountains behind
    kit.set_walls(["#A89C8A", "#BDB2A0", "#9E9280", "#D9D2C4", "#C4B8A3"])
    for (x, y, w, d, h) in ((-20.0, -11.0, 7, 6, 6.0), (20.0, -11.0, 7, 6, 6.0), (-19.0, -1.0, 8, 7, 11.0),
                            (19.0, 0.0, 8, 7, 12.0), (14.0, 8.0, 8, 5, 10.0)):
        kit.roofed(x, y, w, d, h, roof="gable", roof_h=2.2, roof_mat=slate)
    for (x, y) in ((-10, -13), (8, -13), (12, -8)):
        kit.tree(x, y, rnd.uniform(0.85, 1.0))
    forest = kit.mat("pyrenees_forest", "#3E6B45", 0.95)
    rock = kit.mat("pyrenees_rock", "#857C70", 0.95)
    for (x0, x1, h, m) in ((-26.0, -2.0, 22.0, forest), (-10.0, 14.0, 27.0, rock), (6.0, 26.0, 20.0, forest)):
        kit.prism("mountain", [(x0, 16.0), (x1, 16.0), (x1, 25.8), (x0, 25.8)], h, m, top_scale=0.2)
    for x in (-20.0, -12.0, 0.0, 12.0, 20.0):
        kit.conifer(x, 15.2, 0.9)
    wash(kit, (hx, hy + 3.0, 0.06), 12.0, 8.0, energy=0.25)
    lamps(kit, ((-8, -16.5), (6, -16.5), (-11, -4), (9, -4)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#2B2D33"), (10, 0, "#3E78B8"), (21, 1, "#E8C547", "bus")])
