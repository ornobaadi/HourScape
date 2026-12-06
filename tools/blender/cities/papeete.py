"""French Polynesia: overwater bungalows below a jagged peak.

Drawn from general knowledge of published photos, shapes and colours
only: the picture-postcard Polynesian lagoon: rows of thatched
overwater bungalows (fare) on stilts along curving wooden walkways,
over water shading from pale turquoise to deep blue; a white sand motu
with coconut palms; outrigger canoes (va'a); and behind, rising out of
the lagoon, a steep, jagged volcanic peak cloaked in green, like those
of Moorea and Bora Bora. Placed at Papeete. 1 unit = 2 m."""
import math

from cities._common import hill, lamps

CITY = {
    "id": "papeete",
    "national_of": "PF",
    "title": "Lagoon of Polynesia",
    "places": ["papeete-pf"],
    "lat": -17.5350, "lon": -149.5680, "tz_hours": -10,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 4, 11),
}


def fare(kit, x, y, yaw, thatch, wood):
    e = kit.empty("fare", (x, y, 0.0), (0, 0, yaw))
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.cyl("stilt", (sx * 1.6, sy * 1.6, 0.8), 0.1, 1.6, wood, 6, parent=e)
    kit.box("deck", (0, -0.4, 1.6), (4.0, 4.8, 0.2), wood, e, base=True)
    kit.box("cabin", (0, 0.4, 1.8), (3.2, 3.0, 2.0), kit.mat("fare_wall", "#D9C29A", 0.85), e, base=True)
    kit.box("cabin_glass", (0, -1.12, 2.0), (2.0, 0.06, 1.4), kit.M.window_glow, e, base=True)
    kit.prism("fare_roof", [(-2.2, -2.2), (2.2, -2.2), (2.2, 2.6), (-2.2, 2.6)], 2.6, thatch, parent=e,
              loc=(0, 0.2, 3.8), top_scale=0.2)


def build(kit):
    M, rnd = kit.M, kit.rnd
    shallow = kit.mat("pf_shallow", "#6FDCD3", 0.08)
    lagoon = kit.mat("pf_lagoon", "#2CB7C7", 0.1)
    deep = kit.mat("pf_deep", "#1C6EA8", 0.12)
    sand = kit.mat("motu_sand", "#F4EEDC", 0.95)
    thatch = kit.mat("pandanus", "#B89458", 0.95)
    wood = kit.mat("deck_wood", "#8A6A48", 0.8)
    kit.diorama(52)
    kit.box("deep", (0, 22.0, 0), (52, 8.0, 0.06), deep, base=True)
    kit.box("lagoon", (0, 2.0, 0), (52, 32.0, 0.07), lagoon, base=True)
    kit.box("shallows", (0, -13.0, 0), (52, 6.0, 0.08), shallow, base=True)
    kit.box("motu", (0, -19.5, 0), (52, 7.0, 0.14), sand, base=True)

    # the peak: jagged and green, a big shoulder beside it
    hill(kit, "otemanu", 4.0, 19.0, 10.0, 6.0, 38.0, kit.mat("peak_green", "#2F6E3D", 0.95), rough=0.18, top=0.12,
         power=0.9, cap=kit.mat("peak_rock", "#5E6158", 0.95), cap_from=0.75)
    hill(kit, "pahia", -10.0, 20.0, 10.0, 5.0, 24.0, kit.mat("peak_green2", "#3E8044", 0.95), rough=0.2, top=0.1,
         power=1.0)
    hill(kit, "shoulder", -2.0, 21.0, 26.0, 5.0, 10.0, kit.mat("peak_green3", "#4A8A4C", 0.95), rough=0.15,
         top=0.3)
    # the walkway and two arcs of bungalows
    kit.box("walkway", (0, -11.0, 1.4), (2.0, 8.0, 0.2), wood, base=True)
    for k in range(7):
        kit.cyl("walk_post", (0.9, -14.0 + k * 1.3, 0.7), 0.08, 1.4, wood, 6)
        kit.cyl("walk_post", (-0.9, -14.0 + k * 1.3, 0.7), 0.08, 1.4, wood, 6)
    for side in (-1, 1):
        pts = []
        for k in range(6):
            t = k / 5
            x = side * (2.0 + t * 18.0)
            y = -7.0 + 7.0 * math.sin(t * math.pi * 0.6)
            pts.append((x, y))
        for (x0, y0), (x1, y1) in zip([(0.0, -7.0)] + pts, pts):
            kit.beam("walkway", (x0, y0, 1.5), (x1, y1, 1.5), 1.4, wood, d=0.2)
        for k, (x, y) in enumerate(pts):
            if k == 0:
                continue
            fare(kit, x, y + 3.2, 0.0, thatch, wood)
    # palms on the motu, outriggers, a lamp at the jetty
    for k in range(10):
        kit.palm(-24 + k * 5.3 + rnd.uniform(-1, 1), -20.0 + rnd.uniform(-1.2, 1.2), rnd.uniform(1.0, 1.3),
                 lean=rnd.uniform(0.1, 0.25))
    hull = kit.mat("vaa_hull", "#C9302C", 0.7)
    for (x, y, yaw) in ((-8.0, -15.5, 0.2), (12.0, -16.0, -0.2)):
        e = kit.empty("vaa", (x, y, 0.1), (0, 0, yaw))
        kit.prism("vaa_hull", [(-3.0, -0.3), (3.0, -0.3), (3.5, 0), (3.0, 0.3), (-3.0, 0.3)], 0.5, hull, parent=e)
        kit.box("vaa_float", (0, 1.8, 0.0), (3.4, 0.25, 0.25), wood, e, base=True)
        for sx in (-1.0, 1.0):
            kit.beam("vaa_boom", (sx, 0, 0.45), (sx, 1.8, 0.25), 0.1, wood, parent=e)
    kit.boat(18.0, 12.0, 0.3, 6.0, "#F2F0EA")
    lamps(kit, ((-1.6, -15.0), (1.6, -15.0)), height=4.0)
