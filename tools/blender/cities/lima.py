"""Lima: the Cathedral of Lima on the Plaza Mayor.

Checked against a Wikipedia photo (4 Dec 2026): a pale yellow-cream
baroque facade between two tall square bell towers with stacked arched
belfry stages and dark blue-grey domed caps with lanterns, a richly carved
central portal, the Archbishop's Palace beside it with enclosed dark
wooden balconies, palms and the bronze fountain on the plaza.
Proportions estimated. 1 unit = 1.2 m."""
import math

from cities._common import lamps, wash

CITY = {
    "id": "lima",
    "national_of": "PE",
    "title": "Cathedral of Lima",
    "places": ["lima-pe"],
    "lat": -12.0464, "lon": -77.0300, "tz_hours": -5,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (2.5, 0, 17),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    cream = kit.mat("lima_cream", "#EBD9A6", 0.75)
    trim = kit.mat("lima_trim", "#F5EEDC", 0.7)
    cap = kit.mat("lima_cap", "#4E5C70", 0.5)
    balcony = kit.mat("lima_balcony", "#4A2E20", 0.7)
    kit.diorama(52)
    kit.box("plaza", (0, -6, 0), (52, 26, 0.07), M.plaza, base=True)
    c = kit.empty("Cathedral", (-3.0, 11.0, 0))
    kit.box("facade", (0, 0, 0), (16, 5, 16), cream, c, base=True)
    kit.box("nave", (0, 10, 0), (14, 16, 14), cream, c, base=True)
    kit.box("portal", (0, -2.7, 0), (6.4, 0.6, 13), trim, c, base=True)
    kit.opening("main_door", (0, -3.0, 0.3), 2.6, 5.4, 0.3, M.window_glow, c, pointed=False)
    for z in (6.8, 10.0):
        for sx in (-1, 0, 1):
            kit.cyl("portal_col", (sx * 2.6, -3.1, z), 0.25, 2.8, trim, 8, c)
    for sx in (-1, 1):
        kit.opening("side_door", (sx * 5.0, -2.55, 0.3), 1.8, 4.2, 0.3, M.window_glow, c, pointed=False)
    for sx in (-1, 1):  # bell towers
        tx = sx * 10.5
        kit.box("tower", (tx, 0, 0), (5.4, 5.4, 18), cream, c, base=True)
        for k, (z, w) in enumerate([(18, 5.0), (22.4, 4.3)]):
            kit.box("belfry", (tx, 0, z), (w, w, 4.0), cream, c, base=True)
            kit.box("belfry_cornice", (tx, 0, z + 4.0), (w + 0.5, w + 0.5, 0.4), trim, c, base=True)
            for r in range(4):
                e = kit.empty("belfry_face", (tx, 0, z), (0, 0, r * math.pi / 2), c)
                kit.opening("belfry_arch", (0, -w / 2 + 0.1, 0.6), 1.6, 3.0, 0.3, M.dark, e, pointed=False)
        kit.cyl("drum", (tx, 0, 27.4), 1.8, 1.2, trim, 16, c)
        kit.dome("cap", (tx, 0, 28.0), 2.0, cap, h=2.4, segs=16, parent=c)
        kit.cyl("lantern", (tx, 0, 31.0), 0.5, 1.2, trim, 10, c)
        kit.box("cross", (tx, 0, 31.6), (0.2, 0.2, 1.4), M.iron, c, base=True)
    # Archbishop's Palace with enclosed wooden balconies
    pal = kit.empty("Palace", (16.0, 11.0, 0))
    kit.box("palace", (0, 0, 0), (11, 6, 12), kit.mat("palace_cream", "#E8D4A0", 0.8), pal, base=True)
    for sx in (-1, 1):
        kit.box("balcony", (sx * 2.8, -3.6, 5.0), (4.0, 1.4, 4.0), balcony, pal, base=True)
        kit.box("balcony_glass", (sx * 2.8, -4.32, 6.0), (3.4, 0.05, 2.0), M.window_glow, pal, base=True)
    kit.building_row(-25.5, -16, 12.0, 7.0, (8, 10))
    # bronze fountain and palms
    kit.cyl("basin", (0, -8.0, 0.4), 3.4, 0.8, M.stone, 24)
    kit.cyl("basin_water", (0, -8.0, 0.84), 3.0, 0.1, M.water, 24)
    bronze = kit.mat("bronze", "#7A5A30", 0.4)
    kit.cyl("fountain_stem", (0, -8.0, 2.4), 0.4, 3.2, bronze, 10)
    kit.cyl("fountain_bowl", (0, -8.0, 3.9), 1.4, 0.4, bronze, 16, r2=0.5)
    kit.ico("fountain_top", (0, -8.0, 4.8), 0.5, bronze)
    for x, y in [(-14, -14), (14, -14), (-14, -2), (14, -2), (-20, -8), (20, -8)]:
        kit.palm(x, y, rnd.uniform(0.85, 1.0))
    lamps(kit, ((-8, -14), (8, -14), (-8, -2), (8, -2)), height=4.5)
    wash(kit, (-3, 11, 0), 28, 12, energy=1.0)
