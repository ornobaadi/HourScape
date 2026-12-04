"""Archetype: warm coastal town (P1-07). Generic, imitates no real city.

A harbour with a striped lighthouse on the breakwater, fishing boats,
white and pastel houses stepping up behind a palm-lined promenade.
Used for smaller towns in tropical and subtropical climates."""
import math

from cities._common import lamps

CITY = {
    "id": "arch_coastal_town",
    "title": "Harbour",
    "places": [],
    "archetype": True,
    "match": {"climate": ["tropical", "subtropical"]},
    "lat": 15.0, "lon": -20.0, "tz_hours": -1, "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 15),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    kit.set_walls(["#F7F4EC", "#F3E2C7", "#CFE4E8", "#F6D6CF", "#E6EFD6", "#F9F1D8"])
    kit.diorama(52)
    kit.water(0, -13.0, 52, 26, z=0.07)
    kit.box("promenade", (0, 1.5, 0), (52, 3.0, 0.6), M.stone, base=True)
    kit.box("town", (0, 15.0, 0), (52, 24, 0.06), M.plaza, base=True)

    # breakwater and lighthouse (hero)
    kit.box("breakwater", (-10, -10.0, 0), (3.0, 22.0, 1.2), M.stone, base=True)
    for k in range(8):
        kit.ico("rock", (-11.8 + rnd.uniform(-0.3, 0.3), -20 + k * 2.6, 0.5), rnd.uniform(0.8, 1.2), M.stone,
                squash=0.6)
    lh = kit.empty("Lighthouse", (-10, -18.0, 1.2))
    white = kit.mat("lh_white", "#F6F3EC", 0.6)
    red = kit.mat("lh_red", "#C8343A", 0.6)
    h, r0, r1 = 18.0, 2.2, 1.4
    bands = 6
    for k in range(bands):
        z0 = h * k / bands
        rb = r0 + (r1 - r0) * k / bands
        rt = r0 + (r1 - r0) * (k + 1) / bands
        kit.cyl("lh_band", (0, 0, z0 + h / bands / 2), rb, h / bands, red if k % 2 else white, 20, lh, r2=rt)
    kit.cyl("gallery", (0, 0, h + 0.2), 2.0, 0.4, M.iron, 20, lh)
    lamp = kit.mat("lh_lamp", "#FFF4D6", 0.3, "#FFD58A", 10.0, night=True)
    kit.cyl("lantern", (0, 0, h + 1.5), 1.1, 2.2, lamp, 16, lh)
    kit.dome("lh_roof", (0, 0, h + 2.6), 1.3, red, h=1.2, segs=16, parent=lh)

    # jetty and boats
    kit.box("jetty", (8, -6.0, 0), (2.2, 12.0, 0.8), kit.mat("planks", "#9C7A55", 0.9), base=True)
    for x, y, yaw, c, cab in [(4.5, -9, 0.1, "#F4F1E6", True), (11.5, -5, -0.2, "#2E62B5", False),
                              (15, -15, 0.5, "#E7A321", False), (-2, -20, -0.3, "#F4F1E6", True)]:
        kit.boat(x, y, yaw, 6.0, c, cabin=cab)

    # houses stepping up the hill
    for row, (y, z) in enumerate([(9.0, 0), (15.0, 2.0), (21.0, 4.0)]):
        if z:
            kit.box("terrace", (0, y, 0), (52, 6.0, z), kit.mat("terrace", "#D8CBB3"), base=True)
        x = -25.5
        while x < 25:
            w = rnd.uniform(4.0, 5.5)
            hgt = rnd.uniform(4.5, 7.5)
            kit.box("house", (x + w / 2, y, z), (w - 0.4, 5.0, hgt), rnd.choice(M.buildings), base=True)
            if rnd.random() < 0.5:
                kit.prism("roof", [(-w / 2 + 0.1, -2.6), (w / 2 - 0.3, -2.6), (w / 2 - 0.3, 2.6), (-w / 2 + 0.1, 2.6)],
                          1.2, M.terracotta, loc=(x + w / 2, y, z + hgt), top_scale=0.3)
            x += w
    for x in range(-22, 23, 6):
        kit.palm(x, 1.5, rnd.uniform(0.75, 0.9), lean=0.1)
    lamps(kit, ((-18, 2.6), (-2, 2.6), (14, 2.6)), height=4.0)
    kit.floodlight((-4, -12, 1.4), (-10, -18, 10), energy=9000, cone_deg=40)
