"""Manama: the Bahrain World Trade Center.

Checked against Wikipedia (Bahrain World Trade Center; 6 Dec 2026),
shapes and colours only: twin sail-shaped towers of blue glass facing
each other across a gap, each tapering to a sharp tip, joined by three
sky bridges that each carry a large white wind turbine; a long low
podium at their feet by the King Faisal Highway, palms, and the sea
behind. Heights cut to about a third for the tile. 1 unit = 1.5 m."""
import math

from cities._common import lamps, loft, traffic, wash

CITY = {
    "id": "manama",
    "national_of": "BH",
    "title": "Bahrain World Trade Center",
    "places": ["manama-bh"],
    "lat": 26.2153, "lon": 50.5850, "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 104,
    "target": (0.0, 4, 18),
}

H = 40.0


def sail(sx):
    """One tower: inner face flat on x = sx*2.6, the outer side bellied, tapering to a tip."""
    levels = []
    for i in range(9):
        t = i / 8
        z = 4.0 + H * t
        reach = 7.5 * (1 - t ** 1.5) + 0.3
        half = 5.5 * (1 - t ** 1.2) + 0.25
        pts = [(2.6, -half), (2.6 + reach * 0.75, -half * 0.55), (2.6 + reach, 0.0),
               (2.6 + reach * 0.75, half * 0.55), (2.6, half)]
        pts = [(sx * x, y) for x, y in pts]
        if sx < 0:
            pts = list(reversed(pts))
        levels.append((z, pts))
    return levels


def turbine(kit, z, white):
    kit.box("sky_bridge", (0, 4.0, z - 0.5), (5.6, 1.6, 0.8), white, base=True)
    kit.cyl("turbine_hub", (0, 3.0, z + 0.3), 0.45, 1.2, white, 10, rot=(math.pi / 2, 0, 0))
    for k in range(3):
        a = math.pi / 2 + k * 2 * math.pi / 3
        kit.beam("turbine_blade", (0, 2.5, z + 0.3), (2.4 * math.cos(a), 2.5, z + 0.3 + 2.4 * math.sin(a)), 0.32,
                 white, d=0.08)


def build(kit):
    M, rnd = kit.M, kit.rnd
    glass = kit.mat("wtc_glass", "#5E8DB8", 0.15)
    white = kit.mat("wtc_white", "#EEF0F0", 0.4)
    podium = kit.mat("wtc_podium", "#E4DED2", 0.75)
    kit.diorama(52)
    kit.water(0, 23.0, 52, 6.0)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("forecourt", (0, -9.0, 0), (52, 18.0, 0.06), kit.mat("forecourt", "#DCD3C2", 0.9), base=True)

    kit.box("podium", (0, 4.0, 0.06), (34.0, 16.0, 4.0), podium, base=True)
    kit.box("podium_glass", (0, -4.05, 0.6), (30.0, 0.2, 2.6), M.window_glow, base=True)
    for sx in (-1, 1):
        loft(kit, "wtc_tower", sail(sx), glass, loc=(0, 4.0, 0))
        for r in range(1, 12):   # white floor bands: thin rings just proud of the glass
            band = []
            for z, pts in ((4.0 + H * r / 12, None), (4.0 + H * r / 12 + 0.2, None)):
                t = r / 12
                reach = 7.5 * (1 - t ** 1.5) + 0.3 + 0.15
                half = 5.5 * (1 - t ** 1.2) + 0.25 + 0.15
                ring = [(2.55, -half), (2.6 + reach * 0.75, -half * 0.55), (2.6 + reach, 0.0),
                        (2.6 + reach * 0.75, half * 0.55), (2.55, half)]
                ring = [(sx * x, y) for x, y in ring]
                band.append((z, ring if sx > 0 else list(reversed(ring))))
            loft(kit, "floor_band", band, white, loc=(0, 4.0, 0))
    for z in (14.0, 22.0, 30.0):
        turbine(kit, z, white)

    for x in (-22, -18, 18, 22):
        kit.palm(x, -6.0, rnd.uniform(0.85, 1.0))
    for x in (-14, -7, 7, 14):
        kit.palm(x, -14.0, rnd.uniform(0.8, 0.95))
    wash(kit, (0, 4.0, 4.0), 30.0, 10.0, energy=0.35)
    lamps(kit, ((-10, -16.5), (10, -16.5), (-20, -12), (20, -12)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-4, 1, "#2B2D33"), (8, 0, "#C9C2B0", "van"), (19, 1, "#E7E2D6")])
