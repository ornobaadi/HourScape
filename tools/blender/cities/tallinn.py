"""Tallinn: the Town Hall on Town Hall Square (1404).

Drawn from general knowledge of published photos, shapes and colours
only: a long Gothic hall of grey limestone with an arcade along the
ground floor, a crenellated parapet and a steep roof with dragon-head
spouts, and a slender octagonal tower topped by a tall Baroque spire
carrying the Old Thomas weathervane; the cobbled square ringed by
pastel merchant houses with steep gables. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "tallinn",
    "national_of": "EE",
    "title": "Tallinn Town Hall",
    "places": ["tallinn-ee"],
    "lat": 59.4373, "lon": 24.7453, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (1.0, 0, 13),
}


def build(kit):
    M = kit.M
    lime = kit.mat("limestone", "#B9B6AC", 0.9)
    roof = kit.mat("hall_roof", "#55585E", 0.6)
    spire = kit.mat("spire_green", "#3E5F55", 0.5)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("town_hall_square", (0, -4, 0), (52, 28, 0.06), kit.mat("cobbles", "#A59D90", 0.9), base=True)

    hx, hy = -1.0, 7.0
    W, D, H = 24.0, 9.0, 10.0
    kit.box("town_hall", (hx, hy, 0.06), (W, D, H), lime, base=True)
    for i in range(8):   # the ground-floor arcade
        kit.opening("arcade", (hx - 10.5 + i * 3.0, hy - D / 2 + 0.05, 0.06), 2.0, 3.4, 0.12, M.dark)
    for i in range(6):
        kit.opening("hall_window", (hx - 9 + i * 3.6, hy - D / 2 + 0.05, 5.4), 1.2, 3.0, 0.12, M.window_glow)
    for i in range(int(W / 1.4)):   # crenellated parapet
        kit.box("merlon", (hx - W / 2 + 0.7 + i * 1.4, hy - D / 2 + 0.4, H + 0.06), (0.8, 0.8, 1.0), lime, base=True)
    kit.gable("hall_roof", (hx, hy + 0.4, H + 0.06), W - 0.4, D - 1.0, 5.5, roof)
    for x in (-8, 0, 8):
        kit.beam("dragon_spout", (hx + x, hy - D / 2 + 0.3, H - 0.6), (hx + x, hy - D / 2 - 1.2, H - 0.3), 0.3,
                 kit.mat("spout_green", "#4C7A5E", 0.5))
    # the tower at the east end
    tx, ty = hx + W / 2 - 2.0, hy + 2.0
    kit.cyl("tower", (tx, ty, 0.06 + 11.0), 2.2, 22.0, lime, 8, rot=(0, 0, math.pi / 8))
    kit.cyl("tower_gallery", (tx, ty, 22.3), 2.7, 0.6, spire, 8, rot=(0, 0, math.pi / 8))
    kit.cyl("spire_bell", (tx, ty, 22.6 + 1.2), 2.0, 2.4, spire, 8, r2=1.0, rot=(0, 0, math.pi / 8))
    kit.cyl("spire_lantern", (tx, ty, 25.0 + 1.0), 1.0, 2.0, spire, 8, rot=(0, 0, math.pi / 8))
    kit.cyl("spire_needle", (tx, ty, 27.0 + 3.5), 0.9, 7.0, spire, 8, r2=0.05, rot=(0, 0, math.pi / 8))
    kit.cyl("old_thomas", (tx, ty, 34.6), 0.08, 1.2, M.iron, 6)
    kit.box("old_thomas_flag", (tx + 0.3, ty, 34.8), (0.6, 0.08, 0.4), M.dark)
    wash(kit, (hx, hy, 0), 22.0, 14.0, energy=1.0)
    # pastel gabled houses round the square
    cols = ["#E9C46A", "#D98C7A", "#A8C3B0", "#E6DCC6", "#B7C9DD", "#F1E3B6"]
    for sx in (-1, 1):
        for k in range(4):
            col = cols[(k + (sx > 0) * 2) % len(cols)]
            m = kit.building_mat(f"merchant_{col}", col)
            y = -14 + k * 6.2
            h = kit.rnd.uniform(8, 10.5)
            kit.box("merchant_house", (sx * 21.5, y, 0), (8, 5.8, h), m, base=True)
            kit.gable("merchant_roof", (sx * 21.5, y, h), 8.2, 5.9, 4.0, M.terracotta)
            for z in (3.2, 6.0):
                kit.box("merchant_window", (sx * 21.5 - sx * 4.02, y, z), (0.12, 3.0, 1.2), M.window_glow, base=True)
    lamps(kit, ((-10, -16.5), (10, -16.5), (-12, -6), (12, -6)), height=4.0)
    traffic(kit, [(-15, 0, "#E7E2D6"), (3, 1, "#2B2D33"), (17, 0, "#3E8A4E", "bus")])
