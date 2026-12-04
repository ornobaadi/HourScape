"""Lahore: the Badshahi Mosque, red sandstone with white marble domes and
inlay, its octagonal minarets, the great courtyard.

Proportions from memory of published figures, not verified this session:
prayer hall facade with a tall central iwan flanked by five arched bays
on each side, three bulbous white marble domes, four octagonal corner
minarets ~54 m with white marble chhatris, four smaller minarets at the
hall corners. Courtyard compressed. Scale: 1 unit = 2.4 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "lahore",
    "title": "Badshahi Mosque",
    "places": ["lahore-pk"],
    "lat": 31.5881,
    "lon": 74.3107,
    "tz_hours": 5,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}

S = 1 / 2.4


def build(kit):
    M, rnd = kit.M, kit.rnd
    red = kit.mat("lahore_red_sandstone", "#A9473A", 0.85)
    red_dark = kit.mat("lahore_red_dark", "#8E3A2F", 0.85)
    marble = kit.mat("lahore_marble", "#F3F0E8", 0.6)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("courtyard", (0, -3.0, 0), (44, 26, 0.5), kit.mat("courtyard_red", "#B5604A"), base=True)
    kit.box("pool", (0, -8.0, 0.5), (4.0, 3.0, 0.12), M.water, base=True)
    # courtyard cloister walls with small arches
    for sx in (-1, 1):
        kit.box("cloister", (sx * 21.0, -3.0, 0.5), (2.4, 26, 3.2), red, base=True)
        for k in range(10):
            kit.opening("cloister_arch", (sx * 19.85, -14.5 + k * 2.6, 0.5), 1.2, 2.2, 0.3, kit.M.dark, None,
                        rot=(0, 0, sx * math.pi / 2))
    prayer_hall(kit, 0.0, 9.5, red, red_dark, marble)
    wash(kit, (0.0, 9.5, 0.5), 18.0, 17.0)
    for sx in (-1, 1):  # the four great corner minarets of the courtyard
        for sy, yy in ((-1, -15.5), (1, 9.5)):
            minaret(kit, sx * 21.0, yy if sy > 0 else -15.5, red, marble, 54 * S)
    lamps(kit, ((-12, -16.5), (12, -16.5), (-10, 2), (10, 2)))
    for sx in (-1, 1):
        kit.floodlight((sx * 9, -12, 0.6), (0, 9.5, 12), energy=15000, cone_deg=50)
    traffic(kit, [(-14, 0, "#2E8B45", "taxi", {"roof": "#F2C230"}), (-1, 1, "#E8E4DA"), (12, 0, "#C8322A", "bus")])


def prayer_hall(kit, x, y, red, dark, marble):
    e = kit.empty("PrayerHall", (x, y, 0.5))
    W, D, H = 34.0, 9.0, 8.0
    kit.box("hall", (0, 0, 0), (W, D, H), red, e, base=True)
    kit.box("parapet", (0, 0, H), (W + 0.3, D + 0.3, 0.6), red, e, base=True)
    for k in range(int(W / 0.8)):
        kit.box("merlon", (-W / 2 + 0.4 + k * 0.8, -D / 2 - 0.05, H + 0.6), (0.3, 0.3, 0.35), marble, e, base=True)
    # central pishtaq with the tall iwan, marble frame
    kit.box("pishtaq", (0, -D / 2 - 0.3, 0), (8.0, 0.8, H + 3.6), red, e, base=True)
    kit.box("pishtaq_frame", (0, -D / 2 - 0.72, 0.4), (7.0, 0.08, H + 2.6), marble, e, base=True)
    kit.opening("iwan", (0, -D / 2 - 0.3, 0), 4.6, H + 1.6, 0.6, kit.M.dark, e)
    for sx in (-1, 1):
        kit.cyl("pishtaq_turret", (sx * 4.0, -D / 2 - 0.4, (H + 3.6) / 2 + 1.0), 0.4, H + 5.6, red, 8, e)
        kit.onion("pishtaq_cap", (sx * 4.0, -D / 2 - 0.4, H + 6.8), 0.45, 0.9, marble, 10, e)
        for k in range(5):  # five arched bays each side, marble-framed
            bx = sx * (5.6 + k * 2.4)
            kit.opening("bay", (bx, -D / 2 + 0.3, 0), 1.6, 5.4, 0.4, kit.M.dark, e)
            kit.box("bay_frame", (bx, -D / 2 - 0.06, 0.3), (2.1, 0.08, 6.0), marble, e, base=True)
    # three bulbous marble domes on drums
    for dx, r in ((0, 4.0), (-10.5, 3.0), (10.5, 3.0)):
        kit.cyl("drum", (dx, 0.5, H + 0.6 + 0.9), r * 0.82, 1.8, marble, 24, e)
        kit.onion("dome", (dx, 0.5, H + 2.4), r, r * 1.8, marble, 24, e)
        kit.cyl("finial", (dx, 0.5, H + 2.4 + r * 1.8 + 0.6), 0.08, 1.2, kit.M.gold, 6, e)
    # four smaller minarets at the hall's corners
    for sx in (-1, 1):
        for sy in (-1, 1):
            minaret(kit, sx * (W / 2 - 0.4), sy * (D / 2 - 0.4), red, marble, 14.0, parent=e, r=0.6)


def minaret(kit, x, y, red, marble, h, parent=None, r=1.15):
    """Octagonal red sandstone shaft banded in marble, balconies, chhatri."""
    kit.cyl("minaret", (x, y, 0.5 + h / 2), r, h, red, 8, parent, r2=r * 0.85)
    for t in (0.33, 0.62, 0.9):
        kit.cyl("balcony", (x, y, 0.5 + h * t), r * 1.45, 0.35, marble, 8, parent)
        kit.cyl("band", (x, y, 0.5 + h * t - 1.0), r * 0.95, 0.25, marble, 8, parent)
    for k in range(8):
        a = 2 * math.pi * k / 8
        kit.cyl("chhatri_col", (x + math.cos(a) * r * 0.8, y + math.sin(a) * r * 0.8, 0.5 + h + 0.7), 0.07, 1.4, marble, 6,
                parent)
    kit.cyl("chhatri_slab", (x, y, 0.5 + h + 1.5), r * 1.15, 0.25, marble, 8, parent)
    kit.onion("chhatri_dome", (x, y, 0.5 + h + 1.6), r * 0.95, r * 1.8, marble, 12, parent)
