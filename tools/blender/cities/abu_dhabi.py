"""Abu Dhabi: Sheikh Zayed Grand Mosque (2007).

Checked against a Wikipedia photo (5 Dec 2026), shapes and colours only:
all white marble; a large central bulbous dome on a drum with smaller
domes beside it and rows of small domes over the arcades; arcades of
pointed arches on slender columns with gilded capitals; reflecting pools
in front of the arcades; four tall minarets (published ~107 m) at the
corners, square below, then octagonal and round, each tier with a
balcony, topped by a small gilded dome and crescent. Plan compressed: the
real courtyard is far larger. 1 unit = 3.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "abu_dhabi",
    "national_of": "AE",
    "title": "Sheikh Zayed Grand Mosque",
    "places": ["abu-dhabi-ae"],
    "lat": 24.4128, "lon": 54.4750, "tz_hours": 4,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (2.5, 0, 12),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    marble = kit.mat("zayed_marble", "#F5F3EE", 0.5)
    shade = kit.mat("zayed_shade", "#7F8794", 0.6)
    gold = M.gold
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("podium", (0, 0, 0), (44, 34, 0.8), kit.mat("zayed_podium", "#E6E1D6"), base=True)
    pool = kit.mat("zayed_pool", "#3E7FA8", 0.1)
    for sx in (-1, 1):
        kit.box("pool", (sx * 11.5, -11.5, 0.8), (15, 4.5, 0.08), pool, base=True)

    hall(kit, 0.0, 6.0, 0.8, marble, shade, gold)
    wash(kit, (0.0, 6.0, 0.8), 14.0, 14.0, energy=0.35)
    # front arcades either side of the entrance, small domes along them
    for sx in (-1, 1):
        arcade(kit, sx * 11.5, -7.0, 0.8, 15.0, marble, shade, gold)
    for sx in (-1, 1):
        for y in (-7.0, 15.0):
            minaret(kit, sx * 20.0, y, 0.8, marble, gold)

    for x in range(-22, 23, 4):
        kit.palm(x, -17.0, 0.75)
    lamps(kit, ((-10, -16.5), (10, -16.5)))
    traffic(kit, [(-12, 0, "#F4F1E6"), (4, 1, "#C9A227", "taxi"), (15, 0, "#2A2D33")])


def hall(kit, x, y, z, marble, shade, gold):
    e = kit.empty("PrayerHall", (x, y, z))
    W, D, H = 30.0, 13.0, 5.5
    kit.box("hall", (0, 0, 0), (W, D, H), marble, e, base=True)
    for k in range(11):  # tall pointed bays along the front
        bx = -W / 2 + 1.6 + k * (W - 3.2) / 10
        kit.opening("bay", (bx, -D / 2 + 0.3, 0.3), 1.6, 4.3, 0.38, shade, e)
    # the great entrance: a tall frame with a pointed arch
    kit.box("portal", (0, -D / 2 - 0.4, 0), (7.0, 1.0, H + 2.4), marble, e, base=True)
    kit.opening("portal_arch", (0, -D / 2 - 0.9 + 0.3, 0.3), 4.2, H + 1.0, 0.38, shade, e)
    # domes: the great one in the middle, two medium, a row of small ones
    for dx, r, drum in [(0, 5.0, 2.2), (-9.0, 3.0, 1.4), (9.0, 3.0, 1.4)]:
        kit.cyl("drum", (dx, 1.0, H + drum / 2), r * 0.86, drum, marble, 28, e)
        kit.onion("dome", (dx, 1.0, H + drum), r, r * 1.7, marble, 28, e)
        kit.cyl("finial", (dx, 1.0, H + drum + r * 1.7 + 0.5), 0.1, 1.0, gold, 6, e)
        kit.ico("crescent", (dx, 1.0, H + drum + r * 1.7 + 1.1), 0.25, gold, e)
    for dx in (-13.0, -5.2, 5.2, 13.0):
        for dy in (-4.0, 4.0):
            kit.onion("small_dome", (dx, dy, H), 1.2, 2.0, marble, 14, e)
            kit.cyl("small_finial", (dx, dy, H + 2.3), 0.05, 0.6, gold, 6, e)


def arcade(kit, x, y, z, length, marble, shade, gold):
    """Colonnade of pointed arches with gilded capitals, small domes above."""
    e = kit.empty("Arcade", (x, y, z))
    D, H = 3.0, 4.2
    kit.box("arcade_roof", (0, 0, H - 0.8), (length, D, 0.8), marble, e, base=True)
    kit.box("arcade_back", (0, D / 2 - 0.3, 0), (length, 0.6, H - 0.8), shade, e, base=True)
    n = int(length / 2.5)
    for k in range(n + 1):
        cx = -length / 2 + k * length / n
        kit.cyl("column", (cx, -D / 2 + 0.3, (H - 0.8) / 2), 0.22, H - 0.8, marble, 10, e)
        kit.box("capital", (cx, -D / 2 + 0.3, H - 1.15), (0.6, 0.6, 0.35), gold, e, base=True)
    for k in range(n):
        cx = -length / 2 + (k + 0.5) * length / n
        kit.arch("arch", (cx, -D / 2 + 0.3, H - 2.6), length / n - 0.5, 0.25, 0.5, marble, e, pointed=True)
        kit.onion("arcade_dome", (cx, 0, H), 0.9, 1.5, marble, 12, e)


def minaret(kit, x, y, z, marble, gold):
    """Square, then octagonal, then round, a balcony on each tier."""
    kit.box("minaret_sq", (x, y, z), (2.4, 2.4, 9.0), marble, base=True)
    kit.box("balcony", (x, y, z + 9.0), (3.0, 3.0, 0.4), marble, base=True)
    kit.cyl("minaret_oct", (x, y, z + 9.4 + 4.5), 1.05, 9.0, marble, 8)
    kit.cyl("balcony", (x, y, z + 18.6), 1.5, 0.4, marble, 8)
    kit.cyl("minaret_round", (x, y, z + 18.8 + 3.5), 0.8, 7.0, marble, 16)
    kit.cyl("balcony", (x, y, z + 26.0), 1.2, 0.4, marble, 16)
    kit.cyl("lantern", (x, y, z + 26.2 + 1.2), 0.6, 2.4, marble, 12)
    kit.onion("cap", (x, y, z + 28.6), 0.75, 1.6, gold, 12)
    kit.cyl("finial", (x, y, z + 30.5), 0.05, 0.8, gold, 6)
