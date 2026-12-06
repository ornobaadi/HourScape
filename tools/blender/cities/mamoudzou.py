"""Mayotte: Mamoudzou and its lagoon.

Drawn from general knowledge of published photos, shapes and colours
only: the waterfront of Mamoudzou on Grande-Terre, the barge ferry
(amphidrome) setting out across the turquoise lagoon for Petite-Terre;
a white mosque with a slim minaret on the shore; great grey baobab
trees with their bare, root-like crowns and fat trunks; low houses in
pastel colours with tin roofs; the steep green peak of Mount Choungui
and the island's hills behind. 1 unit = 1.5 m."""
import math

from cities._common import hill, lamps, traffic

CITY = {
    "id": "mamoudzou",
    "national_of": "YT",
    "title": "Mamoudzou lagoon",
    "places": ["mamoudzou-yt"],
    "lat": -12.7806, "lon": 45.2279, "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 4, 9),
}


def baobab(kit, x, y, s=1.0):
    bark = kit.mat("baobab_bark", "#9A8C7E", 0.9)
    kit.lathe("baobab_trunk", [(1.4 * s, 0.0), (1.55 * s, 1.5 * s), (1.3 * s, 3.5 * s), (0.9 * s, 5.0 * s),
                               (0.6 * s, 5.6 * s)], bark, 12, loc=(x, y, 0.0))
    for k in range(6):
        a = 2 * math.pi * k / 6 + 0.3
        p0 = (x + 0.4 * s * math.cos(a), y + 0.4 * s * math.sin(a), 5.4 * s)
        p1 = (x + 2.6 * s * math.cos(a), y + 2.6 * s * math.sin(a), 7.2 * s)
        kit.beam("baobab_branch", p0, p1, 0.35 * s, bark)
        kit.ico("baobab_leaves", p1, 0.9 * s, kit.M.leaves[1], squash=0.7)


def build(kit):
    M, rnd = kit.M, kit.rnd
    lagoon = kit.mat("mayotte_lagoon", "#2FB2B8", 0.1)
    white = kit.mat("mosque_white", "#F0EDE6", 0.65)
    green = kit.mat("mosque_green", "#2E8B57", 0.6)
    kit.diorama(52)
    kit.box("lagoon", (0, -15.0, 0), (52, 22.0, 0.07), lagoon, base=True)
    kit.box("quay", (0, -3.0, 0), (52, 2.0, 0.6), M.stone, base=True)
    kit.box("shore_road", (0, 0.5, 0), (52, 5.0, 0.07), M.road, base=True)
    hill(kit, "choungui", -12.0, 22.0, 9.0, 5.0, 24.0, kit.mat("choungui", "#2F6E3D", 0.95), rough=0.12, top=0.05,
         power=1.1)
    hill(kit, "hills", 8.0, 23.0, 20.0, 4.5, 11.0, kit.mat("yt_hills", "#4A8648", 0.95), rough=0.15, top=0.3)

    # the barge ferry leaving the slipway
    e = kit.empty("barge", (-4.0, -14.0, 0.0), (0, 0, 0.15))
    hull = kit.mat("barge_hull", "#F2F0EA", 0.6)
    kit.box("barge_hull", (0, 0, 0.0), (16.0, 6.0, 1.4), hull, e, base=True)
    kit.box("barge_deck", (0, 0, 1.4), (15.4, 5.4, 0.1), M.road, e, base=True)
    kit.box("barge_bridge", (0, 2.8, 1.5), (4.0, 1.2, 4.0), hull, e, base=True)
    kit.box("barge_bridge_glass", (0, 2.18, 4.0), (3.6, 0.06, 1.0), M.window_glow, e, base=True)
    kit.box("barge_stripe", (0, -3.02, 0.6), (16.0, 0.06, 0.4), kit.mat("barge_blue", "#2E5E9E", 0.5), e,
            base=True)
    # cars on the barge deck
    for k, c in enumerate(("#F2F0EA", "#C9302C", "#3E78B8")):
        x = -4.0 - 5.0 + k * 5.0
        kit.vehicle(x, -15.0 + k * 0.75, 0.15, c, z=1.5)
    for (x, y, c) in ((-18.0, -10.0, "#E8C547"), (14.0, -18.0, "#F2F0EA"), (18.0, -9.0, "#3E78B8")):
        kit.boat(x, y, rnd.uniform(-0.4, 0.4), 4.5, c, cabin=False)

    # the mosque on the shore
    mx, my = 10.0, 8.0
    kit.box("mosque", (mx, my, 0.06), (10.0, 8.0, 5.5), white, base=True)
    kit.dome("mosque_dome", (mx, my, 5.56), 2.6, green, h=2.4, segs=20)
    for k in range(4):
        kit.opening("mosque_arch", (mx - 3.3 + k * 2.2, my - 3.95, 0.8), 1.2, 2.8, 0.15, M.window_glow,
                    pointed=False)
    kit.cyl("minaret", (mx + 6.2, my - 2.5, 6.06), 0.8, 12.0, white, 12)
    kit.cyl("minaret_balcony", (mx + 6.2, my - 2.5, 10.0), 1.2, 0.4, green, 12)
    kit.cyl("minaret_cone", (mx + 6.2, my - 2.5, 12.06 + 1.2), 0.95, 2.4, green, 12, r2=0.0)
    # pastel houses with tin roofs
    kit.set_walls(["#F2C9A0", "#A9D3CC", "#F1DFA0", "#E9B8B2", "#F4EFE6"])
    for (x, y) in ((-21.0, 6.0), (-14.5, 7.0), (-8.0, 6.0), (22.0, 6.0), (-18.0, 13.0), (20.0, 14.0), (0.0, 13.0)):
        kit.roofed(x, y, 5.5, 5.0, rnd.uniform(3.6, 5.0), roof="hip", roof_h=1.0, roof_mat=M.roof)
    for (x, y, s) in ((-2.0, 6.5, 1.0), (4.0, 16.0, 0.9), (-24.0, 15.0, 0.85)):
        baobab(kit, x, y, s)
    for (x, y) in ((-24, -1.5), (-12, -1.5), (16, -1.5), (24, -1.5)):
        kit.palm(x, y, rnd.uniform(0.95, 1.1))
    lamps(kit, ((-18, -2.6), (-6, -2.6), (6, -2.6), (18, -2.6)), height=4.5)
    for x, lane, col in ((-16, 0, "#F2F0EA"), (2, 1, "#2B2D33"), (14, 0, "#E8C547")):
        kit.vehicle(x, -0.6 if lane == 0 else 1.6, 0 if lane == 0 else math.pi, col)
