"""Archetype: Nordic town (P1-07). Generic, imitates no real city.

A row of steep-roofed wooden houses in red, ochre, white and blue along a
harbour quay, a white wooden church, birches, small boats. Used for
Nordic countries and cold-climate towns."""
import math

from cities._common import lamps

CITY = {
    "id": "arch_nordic_town",
    "title": "Harbour town",
    "places": [],
    "archetype": True,
    "match": {"anyOf": [{"countries": ["NO", "SE", "FI", "DK", "IS", "EE", "LV", "LT", "GL", "FO"]},
                        {"climate": ["cold"]}]},
    "lat": 62.0, "lon": 10.0, "tz_hours": 1, "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 15),
}

WOOD = ["#A8322D", "#D9A441", "#F3EFE6", "#3F6E8F", "#B5462F", "#E7D9B5", "#2F5D50"]


def build(kit):
    M, rnd = kit.M, kit.rnd
    trim = kit.mat("trim_white", "#F6F4EF", 0.7)
    kit.diorama(52)
    kit.water(0, -14.0, 52, 24, z=0.07)
    kit.box("quay", (0, -1.0, 0), (52, 2.0, 0.7), kit.mat("quay_stone", "#9A9C9E", 0.9), base=True)
    kit.box("ground", (0, 13.0, 0), (52, 26, 0.06), M.plaza, base=True)

    # harbour row (hero): tall narrow wooden houses, steep gables to the water
    x = -24.5
    i = 0
    while x < 22:
        w = rnd.uniform(4.2, 5.4)
        h = rnd.uniform(7, 10)
        col = kit.mat(f"wood_{WOOD[i % len(WOOD)]}", WOOD[i % len(WOOD)], 0.85)
        e = kit.empty("house", (x + w / 2, 5.0, 0))
        kit.box("body", (0, 0, 0), (w - 0.25, 8.0, h), col, e, base=True)
        kit.gable("roof", (0, 0, h), 8.6, w + 0.1, w * 0.75, M.roof if i % 3 else kit.M.dark, e,
                  rot=(0, 0, math.pi / 2))
        for z in (h * 0.3, h * 0.65):
            for k in (-1, 1):
                kit.opening("win", (k * w * 0.22, -4.0, z), 0.9, 1.3, 0.2, M.window_glow, e)
        kit.box("gable_trim", (0, -4.02, h), (w - 0.1, 0.1, 0.3), trim, e, base=True)
        x += w
        i += 1

    # white wooden church behind
    ch = kit.empty("Church", (8, 17.0, 0))
    kit.box("nave", (0, 0, 0), (7, 11, 7), trim, ch, base=True)
    kit.gable("nave_roof", (0, 0, 7), 7.6, 11.6, 4.0, M.dark, ch, rot=(0, 0, math.pi / 2))
    kit.box("tower", (0, -6.5, 0), (3.4, 3.4, 13), trim, ch, base=True)
    kit.prism("spire", [(-1.9, -8.4), (1.9, -8.4), (1.9, -4.6), (-1.9, -4.6)], 8, M.dark, z=13, parent=ch,
              top_scale=0.05)
    kit.opening("door", (0, -8.2, 0), 1.4, 2.6, 0.3, M.window_glow, ch)
    # houses on the slope behind, birches
    kit.roofed_row(-25.5, 0, 20.0, 6.0, (6, 8), "gable", roof_mat=M.roof)
    kit.roofed_row(16, 25.8, 20.0, 6.0, (6, 8), "gable", roof_mat=M.roof)
    birch = kit.mat("birch", "#E9E6DE", 0.8)
    for _ in range(9):
        bx, by = rnd.uniform(-24, 24), rnd.uniform(11, 14)
        kit.cyl("birch_trunk", (bx, by, 1.6), 0.18, 3.2, birch, 6)
        kit.ico("birch_leaves", (bx, by, 4.2), rnd.uniform(1.3, 1.8), rnd.choice(M.leaves), squash=1.3)

    for bx, by, yaw, c in [(-14, -7, 0.2, "#F4F1E6"), (-4, -9, -0.1, "#A8322D"), (10, -8, 0.3, "#3F6E8F"),
                           (18, -18, -0.4, "#F4F1E6")]:
        kit.boat(bx, by, yaw, 5.5, c, cabin=c == "#F4F1E6")
    for k in range(5):  # mooring posts
        kit.cyl("bollard", (-20 + k * 10, -1.8, 1.0), 0.3, 0.6, M.dark, 8)
    lamps(kit, ((-18, 0.6), (-4, 0.6), (10, 0.6), (22, 0.6)), height=4.0)
    kit.floodlight((8, 2, 1.0), (8, 12, 9), energy=8000, cone_deg=45)
