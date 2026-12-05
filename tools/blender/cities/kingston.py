"""Kingston: Devon House.

Checked against Wikipedia (Devon House; 6 Dec 2026) and its photo,
shapes and colours only: a cream and white two-storey Caribbean-Georgian
mansion with deep verandas on both floors behind slender white columns
and railings, a projecting central bay with a pedimented porch, a pale
hipped roof with a small balustraded lookout; lawns, flower borders,
royal palms and the Blue Mountains behind. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "kingston",
    "national_of": "JM",
    "title": "Devon House",
    "places": ["kingston-jm"],
    "lat": 18.0179, "lon": -76.7936, "tz_hours": -5,
    "north_deg": 0.0,
    "ortho_scale": 90,
    "target": (0.0, 3, 7),
}


def veranda(kit, cx, fy, w, z, h, white):
    """A columned veranda along the front: floor slab, columns, rail."""
    kit.box("veranda_floor", (cx, fy - 1.4, z), (w, 2.8, 0.35), white, base=True)
    n = int(w / 2.2)
    for k in range(n + 1):
        x = cx - w / 2 + 0.2 + k * (w - 0.4) / n
        kit.cyl("veranda_column", (x, fy - 2.6, z + 0.35 + h / 2), 0.16, h, white, 8)
    kit.box("veranda_rail", (cx, fy - 2.6, z + 1.2), (w, 0.12, 0.12), white, base=True)
    for k in range(int(w / 0.5)):
        kit.box("baluster", (cx - w / 2 + 0.25 + k * 0.5, fy - 2.6, z + 0.35), (0.06, 0.06, 0.85), white, base=True)


def build(kit):
    M, rnd = kit.M, kit.rnd
    cream = kit.mat("devon_cream", "#F1E6C9", 0.75)
    white = kit.mat("devon_white", "#F8F7F3", 0.6)
    roof = kit.mat("devon_roof", "#B8B5AE", 0.7)
    shutter = kit.mat("devon_shutter", "#5E7E62", 0.7)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("drive", (0, -12.0, 0), (3.0, 12.0, 0.06), M.plaza, base=True)
    kit.box("forecourt", (0, -5.0, 0), (16.0, 4.0, 0.06), M.plaza, base=True)

    # the house: front (-Y) at y = 0
    fy = 0.0
    W, D = 20.0, 12.0
    kit.box("house", (0, fy + D / 2, 0.3), (W, D, 9.0), cream, base=True)
    kit.box("plinth", (0, fy + D / 2 - 1.4, 0), (W + 0.6, D + 3.4, 0.35), white, base=True)
    veranda(kit, 0, fy, W, 0.0, 4.1, white)
    veranda(kit, 0, fy, W, 4.4, 3.6, white)
    kit.box("veranda_roof", (0, fy - 1.4, 8.0), (W + 0.4, 3.2, 0.3), white, base=True)
    kit.prism("roof", [(-W / 2 - 0.6, -D / 2 - 2.0), (W / 2 + 0.6, -D / 2 - 2.0), (W / 2 + 0.6, D / 2 + 0.6),
                       (-W / 2 - 0.6, D / 2 + 0.6)], 3.4, roof, loc=(0, fy + D / 2, 9.3), top_scale=0.4)
    kit.box("lookout", (0, fy + D / 2 - 0.6, 12.4), (3.0, 2.6, 0.8), white, base=True)
    # the central porch bay with its pediment
    kit.box("porch_bay", (0, fy - 1.6, 0.3), (5.0, 3.2, 8.0), cream, base=True)
    kit.gable("porch_pediment", (0, fy - 1.6, 8.3), 3.4, 5.6, 1.6, white, rot=(0, 0, math.pi / 2))
    kit.opening("door", (0, fy - 3.15, 0.35), 1.8, 3.2, 0.2, M.window_glow, pointed=False)
    kit.opening("porch_window", (0, fy - 3.15, 4.8), 1.6, 2.6, 0.2, M.window_glow, pointed=False)
    for sx in (-1, 1):   # tall shuttered windows behind the verandas
        for k in range(3):
            x = sx * (4.5 + k * 2.4)
            for z in (0.9, 5.2):
                kit.box("window", (x, fy - 0.03, z), (1.1, 0.12, 2.4), M.window_glow, base=True)
                for o in (-0.8, 0.8):
                    kit.box("shutter", (x + o, fy - 0.05, z), (0.45, 0.12, 2.4), shutter, base=True)

    # the garden: lawns, borders, royal palms, the mountains behind
    for sx in (-1, 1):
        kit.box("lawn_border", (sx * 9.0, -9.0, 0), (12.0, 1.0, 0.4), kit.mat("border", "#C8384A", 0.8), base=True)
        for k in range(3):
            kit.palm(sx * (13.0 + k * 4.0), -6.0 + k * 3.0, rnd.uniform(1.0, 1.15))
    for (x, y) in ((-21, 18), (21, 18), (-15, 16), (15, 16)):
        kit.tree(x, y, rnd.uniform(0.9, 1.05))
    hills = kit.mat("blue_mountains", "#5E7F8E", 0.95)
    for (x0, x1, h) in ((-26.0, -4.0, 12.0), (-12.0, 14.0, 16.0), (6.0, 26.0, 11.0)):
        kit.prism("mountain", [(x0, 19.5), (x1, 19.5), (x1, 25.8), (x0, 25.8)], h, hills, top_scale=0.25)
    wash(kit, (0, fy + 4.0, 0.3), 12.0, 11.0, energy=0.35)
    lamps(kit, ((-5, -16.5), (5, -16.5), (-4, -8.0), (4, -8.0)))
    traffic(kit, [(-16, 0, "#E8C547"), (-2, 1, "#2B2D33"), (12, 0, "#3E9E5B", "bus"), (21, 1, "#F2F0EA")])
