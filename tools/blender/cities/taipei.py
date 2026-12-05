"""Taipei: Taipei 101 (2004, 508 m).

From well-documented descriptions (the Wikipedia lead image is the logo,
4 Dec 2026): a stepped podium mall, a tapered base section, then eight
stacked modules of eight floors each that flare outward like bamboo
segments or pagoda tiers, green-blue glass with ribs, a smaller crown
section and a tall pinnacle. Not to scale vertically. Rights: modern
building, see PROVENANCE."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "taipei",
    "national_of": "TW",
    "title": "Taipei 101",
    "places": ["taipei-tw"],
    "lat": 25.0340, "lon": 121.5645, "tz_hours": 8,
    "north_deg": 0.0,
    "ortho_scale": 106,
    "target": (2.5, 0, 27),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    glass = kit.mat("t101_glass", "#6F9C98", 0.25)
    rib = kit.mat("t101_rib", "#D6DCDA", 0.4)
    glow = kit.mat("t101_glow", "#C8E8E0", 0.4, "#9FF0D0", 2.5, night=True)
    kit.set_walls(["#DCE3EA", "#E8E4DA", "#C9D3DE", "#F0ECE2"])
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plaza", (0, -4, 0), (40, 24, 0.06), M.plaza, base=True)
    t = kit.empty("Taipei101", (0, 4.0, 0))
    kit.box("podium", (0, 2.0, 0), (22, 14, 5.0), kit.mat("podium", "#BFC8C6", 0.5), t, base=True)
    kit.box("podium_glass", (0, 2.0, 1.0), (22.1, 14.1, 2.4), glass, t, base=True)
    # tapered base section
    kit.prism("base", [(-4.6, -4.6), (4.6, -4.6), (4.6, 4.6), (-4.6, 4.6)], 10.0, glass, loc=(0, 0, 5.0), parent=t,
              top_scale=0.8)
    z = 15.0
    for k in range(8):  # eight flaring modules
        kit.prism("module", [(-3.4, -3.4), (3.4, -3.4), (3.4, 3.4), (-3.4, 3.4)], 3.6, glass, loc=(0, 0, z), parent=t,
                  top_scale=1.35)
        kit.box("module_band", (0, 0, z + 3.5), (9.3, 9.3, 0.25), glow if k % 2 == 0 else rib, t, base=True)
        for sx in (-1, 1):  # vertical ribs at the corners
            for sy in (-1, 1):
                kit.beam("rib", (sx * 3.4, sy * 3.4, z), (sx * 4.6, sy * 4.6, z + 3.6), 0.25, rib, t)
        z += 3.75
    kit.prism("crown", [(-3.0, -3.0), (3.0, -3.0), (3.0, 3.0), (-3.0, 3.0)], 3.0, glass, loc=(0, 0, z), parent=t,
              top_scale=0.6)
    kit.box("crown_cap", (0, 0, z + 3.0), (3.0, 3.0, 1.4), rib, t, base=True)
    kit.cyl("pinnacle", (0, 0, z + 4.4 + 5.5), 0.5, 11.0, rib, 10, t, r2=0.1)
    for sx in (-1, 1):  # the coin-shaped ornaments on the base section
        kit.cyl("coin", (sx * 4.2, -4.4, 12.5), 1.0, 0.3, kit.mat("coin_gold", "#D7A93B", 0.35), 16, t,
                (math.pi / 2, 0, 0))
    kit.building_row(-25.5, -9, 21.0, 7.0, (8, 16))
    kit.building_row(10, 25.8, 21.0, 7.0, (8, 14))
    for x, y in [(-20, -15), (-14, -15), (14, -15), (20, -15), (-20, -4), (20, -4)]:
        kit.tree(x, y, 0.9)
    lamps(kit, ((-10, -16.5), (10, -16.5)), height=4.5)
    traffic(kit, [(-15, 0, "#F2C200", "taxi"), (6, 1, "#F2C200", "taxi"), (14, 0, "#2E62B5", "bus")])
