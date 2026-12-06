"""Bissau: the cathedral and Bissau Velho.

Drawn from general knowledge of published photos, shapes and colours
only: the Catholic Cathedral of Our Lady of Candlemas (1950), a white
church with a tall, plain square bell tower rising from its front,
slim vertical windows and a cross on top; around it the old Portuguese
quarter of Bissau Velho, two-storey arcaded houses with faded ochre,
pink and blue plaster and tiled roofs; mango trees, the wide estuary of
the Geba river behind. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "bissau",
    "national_of": "GW",
    "title": "Bissau Cathedral",
    "places": ["bissau-gw"],
    "lat": 11.8610, "lon": -15.5830, "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 4, 10),
}


def arcaded(kit, x, y, w, h, wall):
    """Two-storey colonial house with an arcade on the ground floor."""
    kit.box("house", (x, y, 0.06), (w, 6.0, h), wall, base=True)
    kit.box("arcade_shadow", (x, y - 2.95, 0.06), (w - 0.6, 0.1, 3.0), kit.M.dark, base=True)
    n = int(w // 2.4)
    for k in range(n + 1):
        kit.box("arcade_pier", (x - w / 2 + 0.3 + k * (w - 0.6) / n, y - 3.2, 0.06), (0.5, 0.5, 3.0), wall,
                base=True)
    kit.box("arcade_lintel", (x, y - 3.2, 3.06), (w, 0.6, 0.5), wall, base=True)
    for k in range(n):
        kit.box("window", (x - w / 2 + 0.3 + (k + 0.5) * (w - 0.6) / n, y - 3.05, 4.2), (0.9, 0.1, 1.6),
                kit.M.window_glow, base=True)
    kit.prism("house_roof", [(-w / 2 - 0.2, -3.2), (w / 2 + 0.2, -3.2), (w / 2 + 0.2, 3.2), (-w / 2 - 0.2, 3.2)],
              1.6, kit.M.terracotta, loc=(x, y, h + 0.06), top_scale=0.3)


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("bissau_white", "#EFECE4", 0.7)
    grey = kit.mat("bissau_trim", "#B9B6AE", 0.8)
    river = kit.mat("geba", "#7FA39A", 0.15)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("square", (0, -9.0, 0), (24.0, 14.0, 0.06), M.plaza, base=True)
    kit.box("estuary", (0, 22.0, 0), (52, 8.0, 0.07), river, base=True)

    fy, L, W, H = 0.0, 18.0, 11.0, 8.0
    kit.box("nave", (0, fy + L / 2, 0.06), (W, L, H), white, base=True)
    kit.gable("nave_roof", (0, fy + L / 2, 0.06 + H), L + 0.4, W + 0.6, 3.2, M.terracotta, rot=(0, 0, math.pi / 2))
    for k in range(5):
        y = fy + 3.5 + k * 3.0
        kit.box("slot_window", (W / 2 + 0.02, y, 1.5), (0.1, 0.8, 5.0), M.window_glow, base=True)
    kit.box("front", (0, fy - 0.3, 0.06), (W, 0.6, H + 1.6), white, base=True)
    for sx in (-1, 1):
        for k in range(3):
            kit.box("front_slot", (sx * (3.0 + k * 0.9), fy - 0.62, 2.0), (0.35, 0.06, 5.6), M.window_glow,
                    base=True)
    # the bell tower rises straight from the middle of the front
    tx, ty = 0.0, fy - 0.8
    kit.box("tower", (tx, ty, 0.06), (3.8, 3.2, 22.0), white, base=True)
    kit.box("tower_fin", (tx, ty - 1.65, 0.06), (0.4, 0.2, 22.0), grey, base=True)
    kit.opening("door", (tx, ty - 1.55, 0.06), 2.2, 4.2, 0.2, M.window_glow, pointed=False)
    for z in (17.0, 19.0):
        for sx in (-1, 1):
            kit.box("belfry_slot", (tx + sx * 0.9, ty - 1.62, z), (0.5, 0.1, 1.4), M.dark, base=True)
    kit.box("tower_cap", (tx, ty, 22.06), (4.2, 3.6, 0.4), grey, base=True)
    kit.box("cross_v", (tx, ty, 22.46), (0.2, 0.2, 2.6), grey, base=True)
    kit.box("cross_h", (tx, ty, 24.0), (1.4, 0.2, 0.2), grey, base=True)

    walls = [kit.mat(f"bv_{c}", c, 0.85) for c in ("#D9A868", "#D88E86", "#8FB2C9", "#E7D39A", "#B9C98F")]
    for (x, y, w, h) in ((-19.0, -9.0, 10.0, 6.5), (19.0, -9.0, 10.0, 7.0), (-19.0, 2.0, 10.0, 7.0),
                         (19.0, 2.0, 10.0, 6.5), (-17.0, 12.0, 12.0, 6.5), (17.0, 12.0, 12.0, 7.0)):
        arcaded(kit, x, y, w, h, rnd.choice(walls))
    for (x, y) in ((-10, -14), (10, -14), (-9, -4), (9, -4)):
        kit.tree(x, y, rnd.uniform(1.1, 1.3))
    kit.boat(-12.0, 22.0, 0.1, 7.0, "#3E78B8", cabin=False)
    kit.boat(10.0, 21.0, -0.2, 9.0, "#F2F0EA")
    wash(kit, (0, fy, 0.06), 22.0, 8.0, energy=0.22)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-4, -9), (4, -9)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#E8C547", "van"), (10, 0, "#2B2D33"), (21, 1, "#3E9E5B")])
