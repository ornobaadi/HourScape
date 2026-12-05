"""Dhaka — Central Shaheed Minar, dense pastel blocks, rickshaws.

Simplified from memory: compare against reference photos and tune the
frame() numbers (column heights, bend angle, bar counts)."""
import math

CITY = {
    "id": "dhaka",
    "national_of": "BD",
    "title": "Central Shaheed Minar",
    "places": ["dhaka-bd"],
    "lat": 23.7271,
    "lon": 90.3966,
    "tz_hours": 6,
    "north_deg": 0.0,     # scene +Y = north (monument faces south)
    "ortho_scale": 96,
    "target": (2.5, 0, 17),
}

RICKSHAW_COLOURS = ["#D8343A", "#2E6FD0", "#E7A321", "#2F9A62"]


def build(kit):
    M, rnd = kit.M, kit.rnd
    kit.diorama(52)
    kit.box("plaza", (0, -4.0, 0), (44, 24, 0.08), M.plaza, base=True)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)

    # ---- Shaheed Minar (hero, scaled 1.4x)
    minar = kit.empty("ShaheedMinar", scale=1.4)
    for i, (w, d) in enumerate([(25, 10), (23, 8.8), (21, 7.6)]):
        kit.box(f"step{i}", (0, 0.5, i * 0.5), (w, d, 0.5), M.stone, minar, base=True)
    top = 1.5

    def frame(name, width, height, bars, parent, loc, rot=(0, 0, 0), beam=True, p=0.6):
        e = kit.empty(name, loc, rot, parent)
        for sx in (-1, 1):
            kit.box(f"{name}_pillar", (sx * width / 2, 0, 0), (p, p, height), M.marble, e, base=True)
        if beam:
            kit.box(f"{name}_beam", (0, 0, height - p), (width + p, p, p), M.marble, e, base=True)
        inner = width - p
        for i in range(bars):
            x = -inner / 2 + inner * (i + 1) / (bars + 1)
            kit.box(f"{name}_bar", (x, 0, 0), (0.09, 0.09, height - (p if beam else 0)), M.iron, e, base=True)
        return e

    kit.cyl("red_sun", (0, 3.4, top + 8.6), 4.6, 0.3, M.red, segs=40, parent=minar, rot=(math.pi / 2, 0, 0))
    mother = frame("mother", 4.4, 9.6, 7, minar, (0, 1.6, top), beam=False)
    bow = kit.empty("mother_bow", (0, 0, 9.6), (math.radians(34), 0, 0), mother)
    frame("mother_top", 4.4, 4.6, 7, bow, (0, 0, 0))
    for sx in (-1, 1):
        kit.box("knee", (sx * 2.2, 0, 9.3), (0.62, 0.62, 0.62), M.marble, mother, base=True)
        frame("inner", 2.8, 8.0, 4, minar, (sx * 5.7, 0.7, top), (0, 0, sx * -math.radians(12)))
        frame("outer", 2.8, 6.6, 4, minar, (sx * 8.9, -0.7, top), (0, 0, sx * -math.radians(24)))

    # ---- city blocks
    kit.building_row(-25.5, 25.8, 12.0, 6.0, (6, 11))
    kit.building_row(-25.5, 25.8, 20.5, 9.0, (10, 17))
    y = -15.0
    while y < 7.5:
        d = min(rnd.uniform(5, 7), 8.5 - y)
        kit.building(-22.8, y + d / 2, 5.5, d - 0.6, rnd.uniform(5, 9))
        y += d

    # ---- greenery, lamps, floodlights
    for _ in range(8):
        kit.tree(rnd.uniform(21, 24.5), rnd.uniform(-16, 8), rnd.uniform(0.9, 1.25))
    for x in range(-18, 19, 6):
        if abs(x) > 4:
            kit.tree(x, -16.5, 0.85)
    for _ in range(2):
        kit.tree(rnd.uniform(-19, -18), rnd.uniform(-12, 4), 0.9)
    for p in [(-17, -14), (17, -14), (-17, 6), (17, 6)]:
        kit.lamp(*p)
    for sx in (-1, 1):
        kit.floodlight((sx * 6.0, -9.0, 1.2), (0, 1.5, 8.5))

    # ---- rickshaws
    for (x, y, yaw), col in zip([(-12, -21.2, -90), (-3, -21.4, -90), (8, -23.8, 90), (18, -23.6, 90)],
                                RICKSHAW_COLOURS):
        rickshaw(kit, x, y, math.radians(yaw), col)


def rickshaw(kit, x, y, yaw, col):
    M = kit.M
    e = kit.empty("rickshaw", (x, y, 0.06), (0, 0, yaw))
    body = kit.mat(f"rick_{col}", col, 0.5)
    for sx in (-0.6, 0.6):
        kit.cyl("wheel", (sx, 0.5, 0.55), 0.55, 0.07, M.tire, 14, e, (0, math.pi / 2, 0))
    kit.cyl("fwheel", (0, -1.4, 0.45), 0.45, 0.07, M.tire, 14, e, (0, math.pi / 2, 0))
    kit.box("frame", (0, -0.45, 0.55), (0.12, 2.0, 0.12), M.iron, e)
    kit.box("seat", (0, 0.45, 0.9), (1.2, 0.75, 0.35), body, e, base=True)
    kit.box("back", (0, 0.82, 1.25), (1.2, 0.12, 0.8), body, e, base=True)
    kit.box("hood", (0, 0.55, 2.05), (1.25, 1.0, 0.1), M.dark, e, (math.radians(-14), 0, 0))
    kit.box("saddle", (0, -1.0, 1.15), (0.35, 0.35, 0.1), M.iron, e)
    kit.box("handle", (0, -1.4, 1.2), (0.7, 0.08, 0.08), M.iron, e)
