"""Lilongwe: the Kamuzu Mausoleum.

Drawn from general knowledge of published photos, shapes and colours
only: the memorial to Malawi's first president (2006) near Parliament,
a white marble domed pavilion: a ring of tall white columns carrying a
cornice and a ribbed dome, gold tops on the columns and the dome,
standing on a stepped round platform; four smaller pavilions and
lawns, fountains and paved paths around it; jacaranda and msuku
trees. 1 unit = 1 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "lilongwe",
    "national_of": "MW",
    "title": "Kamuzu Mausoleum",
    "places": ["lilongwe-mw"],
    "lat": -13.9626, "lon": 33.7741, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 90,
    "target": (0.0, 3, 8),
}


def pavilion(kit, x, y, z, r, h, cols, marble, gold, dome_h):
    for k in range(cols):
        a = 2 * math.pi * k / cols
        px, py = x + r * math.cos(a), y + r * math.sin(a)
        kit.cyl("column", (px, py, z + h / 2), r * 0.08, h, marble, 10)
        kit.cyl("column_cap", (px, py, z + h - 0.15), r * 0.12, 0.3, gold, 10)
    kit.cyl("cornice", (x, y, z + h + 0.35), r * 1.12, 0.7, marble, 28)
    kit.dome("dome", (x, y, z + h + 0.7), r * 1.0, marble, h=dome_h, segs=28)
    for k in range(12):   # ribs on the dome
        a = 2 * math.pi * k / 12
        pts = []
        for i in range(5):
            t = math.pi / 2 * i / 4
            pts.append((x + math.cos(a) * r * 1.01 * math.cos(t), y + math.sin(a) * r * 1.01 * math.cos(t),
                        z + h + 0.7 + dome_h * math.sin(t)))
        for p0, p1 in zip(pts, pts[1:]):
            kit.beam("dome_rib", p0, p1, r * 0.05, gold)
    kit.cyl("finial", (x, y, z + h + 0.7 + dome_h + 0.6), r * 0.08, 1.2, gold, 8)


def build(kit):
    M, rnd = kit.M, kit.rnd
    marble = kit.mat("kamuzu_marble", "#F2F0EA", 0.45)
    gold = kit.mat("kamuzu_gold", "#D2A53A", 0.35)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("lawn", (0, 0, 0), (44.0, 34.0, 0.05), kit.mat("lawn", "#6FAE5A", 0.95), base=True)
    for (x, y, w, d) in ((0, -10.0, 4.0, 16.0), (0, 3.0, 40.0, 3.0)):
        kit.box("paving", (x, y, 0.05), (w, d, 0.04), M.plaza, base=True)
    # the stepped round platform and the great pavilion
    z = 0.05
    for k, r in enumerate((9.0, 8.2, 7.4)):
        kit.cyl("platform_step", (0, 3.0, z + 0.3), r, 0.6, marble, 36)
        z += 0.6
    pavilion(kit, 0.0, 3.0, z, 5.6, 9.0, 12, marble, gold, 4.6)
    kit.cyl("tomb", (0, 3.0, z + 0.6), 1.6, 1.2, kit.mat("tomb_dark", "#3A3A3E", 0.4), 16)
    # four small pavilions
    for (x, y) in ((-15.0, -6.0), (15.0, -6.0), (-15.0, 12.0), (15.0, 12.0)):
        kit.cyl("small_platform", (x, y, 0.35), 3.2, 0.6, marble, 24)
        pavilion(kit, x, y, 0.65, 2.0, 4.0, 6, marble, gold, 1.8)
    # fountains on the approach
    for y in (-12.0, -7.0):
        kit.cyl("fountain_basin", (0, y, 0.3), 1.8, 0.5, marble, 20)
        kit.cyl("fountain_water", (0, y, 0.56), 1.6, 0.05, M.water, 20)
    # jacarandas and trees
    jac = kit.mat("jacaranda", "#8E6CC9", 0.85)
    for (x, y) in ((-21, -14), (21, -14), (-22, 4), (22, 4), (-20, 20), (20, 20)):
        kit.cyl("jac_trunk", (x, y, 1.4), 0.25, 2.8, M.trunk, 6)
        kit.ico("jac_crown", (x, y, 3.8), 2.4, jac, squash=0.6)
    for (x, y) in ((-8, 20), (8, 20), (-14, 22), (14, 22)):
        kit.tree(x, y, rnd.uniform(1.1, 1.3))
    wash(kit, (0, 3.0, 0.05), 17.0, 7.0, energy=0.22)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-4, -4), (4, -4)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#2B2D33"), (10, 0, "#3E78B8", "van"), (21, 1, "#E8C547")])
