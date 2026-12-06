"""Belize: El Castillo at Xunantunich.

Drawn from general knowledge of published photos, shapes and colours
only: the great Maya pyramid of El Castillo (about 800 AD) above the
Mopan river near San Ignacio, a broad stepped platform of pale grey
limestone rising in terraces to a temple on top, with the remains of
a carved stucco frieze band near the summit; a long stair up the front;
grassy plazas with smaller mounds, the jungle-covered hills of the
Cayo district all round. The national scene, placed at Belize City.
1 unit = 1.5 m."""
import math

from cities._common import hill

CITY = {
    "id": "xunantunich",
    "national_of": "BZ",
    "title": "Xunantunich",
    "places": ["belize-city-bz"],
    "lat": 17.0889, "lon": -89.1417, "tz_hours": -6,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 4, 11),
}


def terrace(kit, x, y, z, w, d, h, mat):
    kit.prism("terrace", [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)], h, mat,
              loc=(x, y, z), top_scale=1.0 - 0.06 * 6 / max(w, d))


def build(kit):
    M, rnd = kit.M, kit.rnd
    lime = kit.mat("maya_lime", "#C9C3B4", 0.95)
    lime2 = kit.mat("maya_lime_dark", "#A8A193", 0.95)
    frieze = kit.mat("maya_frieze", "#D9CFBA", 0.9)
    lawn = kit.mat("maya_lawn", "#79A85A", 0.95)
    jungle = kit.mat("cayo_jungle", "#2F6B3B", 0.95)
    jungle2 = kit.mat("cayo_jungle_light", "#3E8044", 0.95)
    kit.diorama(52)
    kit.box("plaza", (0, -6.0, 0), (40.0, 26.0, 0.06), lawn, base=True)
    hill(kit, "cayo", -14.0, 24.0, 18.0, 4.0, 10.0, jungle, rough=0.2, top=0.3)
    hill(kit, "cayo", 14.0, 24.0, 18.0, 4.0, 13.0, jungle2, rough=0.2, top=0.3)

    # El Castillo: stacked terraces, a stair up the front, the temple on top
    cx, cy = 0.0, 6.0
    levels = ((30.0, 22.0, 3.0), (26.0, 19.0, 3.0), (22.0, 16.0, 3.0), (18.0, 13.0, 3.0), (13.0, 10.0, 3.5))
    z = 0.06
    for k, (w, d, h) in enumerate(levels):
        terrace(kit, cx, cy, z, w, d, h, lime if k % 2 == 0 else lime2)
        z += h
    # the summit temple with its frieze band
    kit.box("temple", (cx, cy, z), (10.0, 7.0, 4.0), lime, base=True)
    kit.box("frieze", (cx, cy - 3.55, z + 1.2), (9.0, 0.2, 1.8), frieze, base=True)
    for k in range(7):
        kit.box("frieze_mask", (cx - 3.6 + k * 1.2, cy - 3.7, z + 1.5), (0.7, 0.2, 1.1), lime2, base=True)
    kit.box("roof_comb", (cx, cy + 1.0, z + 4.0), (7.0, 2.0, 3.0), lime2, base=True)
    for k in range(3):
        kit.opening("temple_door", (cx - 2.8 + k * 2.8, cy - 3.45, z), 1.2, 1.4, 0.15, M.dark, pointed=False)
    # the great stair
    top = z
    steps = 14
    for k in range(steps):
        t = (k + 1) / steps
        kit.box("stair", (cx, cy - 11.0 + t * 7.5, 0.06), (6.0, 7.5 / steps + 0.05, top * t), lime, base=True)

    # smaller mounds round the plaza
    for (x, y, w, h) in ((-17.0, -6.0, 8.0, 3.5), (17.0, -6.0, 8.0, 4.0), (-17.0, 8.0, 6.0, 2.5),
                         (17.0, 8.0, 6.0, 3.0)):
        terrace(kit, x, y, 0.06, w, w, h * 0.5, lime2)
        terrace(kit, x, y, 0.06 + h * 0.5, w - 2.0, w - 2.0, h * 0.5, lime)
    kit.box("stela", (-4.0, -14.0, 0.06), (1.0, 0.5, 2.4), lime2, base=True)
    kit.box("stela", (4.0, -14.0, 0.06), (1.0, 0.5, 2.0), lime2, base=True)
    # jungle edges and the visitors' path
    for (x, y, s) in ((-23, -20, 1.4), (-23, -10, 1.6), (-24, 2, 1.5), (23, -19, 1.5), (24, -8, 1.4), (23, 4, 1.6),
                      (-21, 15, 1.4), (21, 15, 1.5), (-10, -21, 1.2), (10, -21, 1.3)):
        kit.tree(x, y, s)
    for (x, y) in ((-12, -18), (12, -18)):
        kit.palm(x, y, 1.0)
    kit.box("path", (0, -20.0, 0), (30.0, 2.0, 0.08), M.plaza, base=True)
    for ang in (-120, -60):
        a = math.radians(ang)
        kit.floodlight((cx + math.cos(a) * 22, cy + math.sin(a) * 22, 2.0), (cx, cy, 12.0), energy=4000,
                       cone_deg=45)
