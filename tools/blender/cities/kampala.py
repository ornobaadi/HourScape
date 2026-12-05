"""Kampala: the Kasubi Tombs, burial place of the Kabakas of Buganda.

Checked against Wikipedia and UNESCO (Tombs of Buganda Kings at Kasubi;
5 Dec 2026), shapes and colours only: the main building, Muzibu Azaala
Mpanga, is round in plan under a huge domed thatch roof that comes down
almost to the ground, about 7.5 m high, carried on posts and rings of
palm fronds, a low arched thatched porch at the entrance; it stands on a
grassy hilltop compound, with the reed gatehouse (Bujjabukula) and
smaller thatched houses round the courtyard, a reed fence about it.
Enlarged for the tile. 1 unit = 0.6 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "kampala",
    "national_of": "UG",
    "title": "Kasubi Tombs",
    "places": ["kampala-ug"],
    "lat": 0.3292, "lon": 32.5536, "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 92,
    "target": (2.0, 0, 8),
}


def thatch(kit, name, x, y, r, h, mat):
    """A round thatched house: low wall, then a tall rounded thatch."""
    kit.lathe(name, [(r, 0.0), (r * 1.02, h * 0.25), (r * 0.92, h * 0.55), (r * 0.6, h * 0.82), (r * 0.2, h * 0.98),
                     (0.0, h)], mat, 20, loc=(x, y, 0.1))


def build(kit):
    M, rnd = kit.M, kit.rnd
    grass_thatch = kit.mat("kasubi_thatch", "#B89A5E", 0.95)
    dark_thatch = kit.mat("kasubi_thatch_dark", "#9C7F48", 0.95)
    reed = kit.mat("kasubi_reed", "#C9AE76", 0.9)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("compound", (0, 0, 0.05), (42, 30, 0.08), kit.mat("compound_earth", "#C9A97C", 0.95), base=True)
    kit.box("courtyard_lawn", (0, -3, 0.1), (20, 14, 0.06), M.grass, base=True)
    # Muzibu Azaala Mpanga
    thatch(kit, "muzibu_azaala_mpanga", 0.0, 5.0, 10.0, 14.0, grass_thatch)
    kit.prism("porch", [(-2.2, 0), (2.2, 0), (2.0, 2.6), (1.2, 3.8), (0, 4.2), (-1.2, 3.8), (-2.0, 2.6)], 4.0,
              dark_thatch, loc=(0.0, -4.0, 0.1), rot=(1.5708, 0, 0))
    kit.opening("doorway", (0.0, -8.05, 0.1), 2.2, 3.0, 0.2, M.window_glow, pointed=False)
    kit.cyl("roof_crown", (0.0, 5.0, 14.2), 0.8, 0.6, dark_thatch, 10)
    # the smaller houses of the compound and the gatehouse
    for x, y, r, h in [(-15, 3, 3.2, 5.5), (15, 3, 3.2, 5.5), (-14, -8, 2.6, 4.6), (14, -8, 2.6, 4.6),
                       (-18, 11, 2.4, 4.2), (18, 11, 2.4, 4.2)]:
        thatch(kit, "compound_house", x, y, r, h, dark_thatch)
    kit.box("gatehouse", (0, -13.0, 0), (5.0, 3.0, 2.6), reed, base=True)
    thatch(kit, "gatehouse_roof", 0.0, -13.0, 3.0, 5.2, dark_thatch)
    # the reed fence round the compound
    for x0, y0, x1, y1 in [(-21, -14, -3, -14), (3, -14, 21, -14), (-21, -14, -21, 15), (21, -14, 21, 15)]:
        kit.beam("reed_fence", (x0, y0, 1.0), (x1, y1, 1.0), 0.3, reed, d=2.0)
    wash(kit, (0, 5, 0), 22.0, 16.0, energy=0.35)
    for x, y in [(-23, -17), (-8, -17), (8, -17), (23, -17), (-11, 14), (11, 14), (6, 16)]:
        kit.tree(x, y, rnd.uniform(0.8, 1.05))
    lamps(kit, ((-6, -16.5), (6, -16.5), (-16, -16.5), (16, -16.5)))
    traffic(kit, [(-14, 0, "#F2F0EA", "van"), (2, 1, "#D23A2E"), (15, 0, "#2E5E9E", "taxi", {"roof": "#F2F0EA"})])
