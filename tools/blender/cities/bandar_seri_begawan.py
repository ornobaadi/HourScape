"""Bandar Seri Begawan: the Omar Ali Saifuddien Mosque.

Checked against Wikipedia (Omar Ali Saifuddien Mosque; 6 Dec 2026),
shapes and colours only: a white mosque under a great gold onion dome,
small gold-capped corner kiosks, arcades of round arches, and one tall
white minaret with a gold crown; it stands in an artificial lagoon with a
long stone replica of a royal barge moored beside it and a walkway out
across the water. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "bandar_seri_begawan",
    "national_of": "BN",
    "title": "Omar Ali Saifuddien Mosque",
    "places": ["bandar-seri-begawan-bn"],
    "lat": 4.8903, "lon": 114.9398, "tz_hours": 8,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (1.0, 3, 10),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("mosque_white", "#F5F3EE", 0.55)
    gold = kit.mat("mosque_gold", "#D9A93A", 0.3)
    lagoon = kit.mat("lagoon", "#5D9FB6", 0.12)
    barge_mat = kit.mat("barge_stone", "#E8E3D8", 0.6)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("lagoon", (0, 3.5, 0), (52, 30.0, 0.07), lagoon, base=True)
    kit.box("embankment", (0, -11.8, 0), (52, 1.4, 0.4), M.stone, base=True)

    # the mosque on its platform in the lagoon
    mx, my = 3.0, 6.0
    kit.box("platform", (mx, my, 0), (20.0, 18.0, 1.0), M.stone, base=True)
    kit.box("prayer_hall", (mx, my, 1.0), (14.0, 12.0, 7.0), white, base=True)
    kit.box("hall_cornice", (mx, my, 8.0), (14.6, 12.6, 0.5), white, base=True)
    for sx in (-1, 1):
        for sy in (-1, 1):   # corner kiosks with small gold domes
            cx, cy = mx + sx * 6.4, my + sy * 5.4
            kit.cyl("kiosk", (cx, cy, 8.5 + 1.0), 1.0, 2.0, white, 8)
            kit.onion("kiosk_dome", (cx, cy, 10.5), 1.0, 1.8, gold, 12)
    kit.cyl("drum", (mx, my, 8.5 + 1.2), 4.6, 2.4, white, 20)
    kit.onion("great_dome", (mx, my, 10.9), 5.0, 9.0, gold, 20)
    kit.cyl("dome_finial", (mx, my, 20.4), 0.12, 1.4, gold, 6)
    for k in range(5):   # the arcade along the front (-Y) side
        x = mx - 5.6 + k * 2.8
        kit.opening("arcade", (x, my - 5.95, 1.6), 1.8, 4.6, 0.3, M.window_glow, pointed=False)
    for k in range(4):   # and along the camera-side (+X) wall
        y = my - 4.2 + k * 2.8
        kit.opening("arcade", (mx + 6.95, y, 1.6), 1.8, 4.6, 0.3, M.window_glow, pointed=False,
                    rot=(0, 0, math.pi / 2))

    # the minaret, back left of the hall
    tx, ty = mx - 9.0, my + 7.0
    kit.box("minaret_base", (tx, ty, 1.0), (3.0, 3.0, 4.0), white, base=True)
    kit.cyl("minaret", (tx, ty, 5.0 + 11.0), 1.1, 22.0, white, 8)
    kit.cyl("minaret_balcony", (tx, ty, 25.0), 1.6, 0.5, white, 8)
    kit.cyl("minaret_top", (tx, ty, 25.25 + 1.5), 0.9, 3.0, white, 8)
    kit.onion("minaret_crown", (tx, ty, 28.25), 1.0, 2.2, gold, 12)

    # the walkway out from the shore and the stone barge in the lagoon
    kit.box("walkway", (mx, -6.5, 0), (3.0, 7.0, 0.7), M.stone, base=True)
    bx, by = -12.0, -3.5
    kit.prism("barge_hull", [(-9.0, 0.0), (-6.5, -1.8), (6.0, -1.8), (9.5, 0.0), (6.0, 1.8), (-6.5, 1.8)], 1.6,
              barge_mat, loc=(bx, by, 0.07))
    kit.box("barge_deck", (bx - 0.5, by, 1.67), (8.0, 2.6, 1.6), barge_mat, base=True)
    kit.prism("barge_roof", [(-4.4, -1.6), (4.4, -1.6), (4.4, 1.6), (-4.4, 1.6)], 1.2, gold,
              loc=(bx - 0.5, by, 3.27), top_scale=0.4)
    kit.beam("barge_prow", (bx + 9.3, by, 1.5), (bx + 10.6, by, 3.6), 0.4, gold)
    kit.beam("barge_stern", (bx - 8.8, by, 1.5), (bx - 10.0, by, 3.2), 0.4, gold)

    for x in (-22, -16, 9, 15, 21):
        kit.palm(x, -14.5, rnd.uniform(0.85, 1.0))
    wash(kit, (mx, my, 1.0), 19.0, 9.0, energy=0.45)
    lamps(kit, ((-12, -16.5), (12, -16.5), (-4, -13.0), (8, -13.0)))
    traffic(kit, [(-17, 0, "#F2F0EA"), (-3, 1, "#E8C547"), (10, 0, "#2B2D33"), (20, 1, "#C9C2B0", "van")])
