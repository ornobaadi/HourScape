"""Archetype: desert city (P1-07). Generic, imitates no real city.

Flat-roofed sandstone houses with parapets, wind towers, a domed market
hall with a shaded arcade, date palms, a water tower and pale sand
underfoot. Used for places in arid countries without a landmark."""
import math

from cities._common import lamps, traffic, wash

ARID = ["AE", "BH", "DZ", "DJ", "EG", "EH", "IQ", "IR", "JO", "KW", "LY", "MR", "ML", "NE", "OM", "QA", "SA", "SD",
        "TD", "TN", "YE", "AF", "TM"]

CITY = {
    "id": "arch_desert_town",
    "title": "Market quarter",
    "places": [],
    "archetype": True,
    "match": {"countries": ARID},
    "lat": 24.0, "lon": 45.0, "tz_hours": 3, "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 15),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    sand = kit.mat("sand", "#E3CB9A", 0.95)
    walls = ["#E8D2A8", "#DDBE8C", "#EBDDBF", "#D6B080", "#F0E3C8"]
    kit.set_walls(walls)
    stone = kit.mat("souq_stone", "#E2C79A", 0.85)
    shade = kit.mat("souq_shade", "#C9A673", 0.85)
    kit.diorama(52)
    kit.box("sand", (0, 0, 0), (52, 52, 0.05), sand, base=True)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plaza", (0, -5, 0.05), (34, 22, 0.06), kit.mat("plaza_warm", "#D8C3A0"), base=True)

    # domed market hall (hero)
    hall = kit.empty("MarketHall", (0, 5.0, 0))
    kit.box("hall", (0, 0, 0), (20, 12, 8), stone, hall, base=True)
    kit.box("parapet", (0, 0, 8), (20.3, 12.3, 0.6), shade, hall, base=True)
    kit.cyl("drum", (0, 0, 9.4), 4.6, 2.2, stone, 24, hall)
    kit.dome("dome", (0, 0, 10.5), 4.8, kit.mat("dome_tile", "#3E8C9E", 0.5), h=5.0, segs=24, parent=hall)
    kit.ico("finial", (0, 0, 16.0), 0.45, M.gold, hall)
    for sx in (-1, 1):
        kit.cyl("small_drum", (sx * 6.5, 0, 8.9), 2.0, 1.2, stone, 16, hall)
        kit.dome("small_dome", (sx * 6.5, 0, 9.5), 2.1, stone, h=2.0, segs=16, parent=hall)
    for k in range(6):  # pointed arcade on the front
        kit.arch("arcade", (-7.5 + k * 3, -6.05, 0.4), 2.4, 0.35, 0.4, shade, hall, segs=8, pointed=True)
        kit.opening("door", (-7.5 + k * 3, -6.05, 0.4), 1.8, 3.6, 0.3, M.window_glow, hall)
    # wind towers
    for x, y, h in [(-16, 12, 12), (15, 14, 11), (-8, 18, 13)]:
        kit.box("windtower", (x, y, 0), (2.2, 2.2, h), stone, base=True)
        for side in range(4):
            a = side * math.pi / 2
            kit.box("vent", (x + math.cos(a) * 1.11, y + math.sin(a) * 1.11, h - 2.2), (0.3, 0.3, 1.6), M.dark,
                    base=True)
    # houses
    kit.building_row(-25.5, 25.8, 21.5, 7.0, (5, 9), rooftop_tank=0.3, stair_room=0.6)
    for sx in (-1, 1):
        y = -16.0
        while y < 15:
            d = rnd.uniform(5, 7)
            kit.building(sx * 22.8, y + d / 2, 5.4, d - 0.5, rnd.uniform(4.5, 8), rooftop_tank=0.3, stair_room=0.6)
            y += d
    # water tower
    kit.cyl("wt_leg", (18, 2, 5), 0.5, 10, stone, 8)
    kit.lathe("wt_bowl", [(0.5, 0), (3.0, 1.5), (3.2, 3.0), (0, 3.4)], kit.mat("wt_paint", "#F1EEE6", 0.6), 20,
              (18, 2, 10))
    # date palms and shade sails
    for x, y in [(-13, -10), (-13, -3), (13, -10), (13, -3), (-5, -14), (5, -14), (-19, 4)]:
        kit.palm(x, y, rnd.uniform(0.85, 1.05), lean=0.06)
    for x in (-8, 8):
        kit.box("sail", (x, -1, 3.2), (5, 3, 0.08), kit.mat("sail", "#F2EADB", 0.8), rot=(0.12, 0, 0))
        for px, py in ((x - 2.4, -2.4), (x + 2.4, -2.4), (x - 2.4, 0.4), (x + 2.4, 0.4)):
            kit.cyl("sail_pole", (px, py, 1.6), 0.08, 3.2, M.pole, 6)
    lamps(kit, ((-16, -16.5), (0, -16.5), (16, -16.5)), height=4.5)
    wash(kit, (0, 5, 0), 16, 10, energy=0.9)
    traffic(kit, [(-14, 0, "#F4F1E6", "car"), (10, 1, "#C9A673", "van"), (-2, 1, "#2E62B5", "car")])
