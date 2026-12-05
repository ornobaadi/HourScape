"""Archetype: mountain town (P1-07). Generic, imitates no real city.

Timber chalets with deep eaves on a green valley floor, a small white
chapel with a slim spire, a stream with a wooden bridge, pines and snow-
capped peaks behind. Used for places in mountain countries."""
import math

from cities._common import lamps

CITY = {
    "id": "arch_mountain_town",
    "title": "Mountain village",
    "places": [],
    "archetype": True,
    "match": {"countries": ["CH", "AT", "LI", "AD", "NP", "BT", "KG", "TJ", "LS", "BO"]},
    "lat": 46.5, "lon": 8.0, "tz_hours": 1, "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.5, 2, 17),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    timber = kit.mat("timber", "#8A5A36", 0.85)
    timber_dark = kit.mat("timber_dark", "#5E3B24", 0.9)
    render = kit.mat("chalet_base", "#EFE8DA", 0.8)
    rock = kit.mat("rock", "#8E8C88", 0.9)
    snow = kit.mat("snow", "#F7F8FA", 0.6)
    kit.diorama(52)

    # peaks across the back edge
    for x, h, w in [(-16, 26, 18), (2, 34, 22), (18, 24, 16)]:
        kit.prism("peak", [(-w / 2, -5), (w / 2, -5), (w / 2, 5), (-w / 2, 5)], h, rock, loc=(x, 20.5, 0),
                  top_scale=0.04)
        kit.prism("snowcap", [(-w * 0.2, -1.6), (w * 0.2, -1.6), (w * 0.2, 1.6), (-w * 0.2, 1.6)], h * 0.32, snow,
                  loc=(x, 20.5, h * 0.68), top_scale=0.1)

    # stream and bridge
    kit.water(-3, -2, 4.0, 52, z=0.07)
    kit.box("bridge", (-3, -12, 0.9), (6.5, 3.0, 0.4), timber, base=True)
    for sx in (-1, 1):
        kit.box("rail", (-3, -12 + sx * 1.4, 1.3), (6.5, 0.15, 0.8), timber_dark, base=True)
    kit.box("lane", (8, -12, 0), (24, 3.0, 0.06), M.plaza, base=True)
    kit.box("lane_w", (-16, -12, 0), (20, 3.0, 0.06), M.plaza, base=True)

    def chalet(x, y, w, d, h, rot=0.0):
        e = kit.empty("chalet", (x, y, 0), (0, 0, rot))
        kit.box("base", (0, 0, 0), (w, d, h * 0.4), render, e, base=True)
        kit.box("upper", (0, 0, h * 0.4), (w, d, h * 0.6), timber, e, base=True)
        kit.box("balcony", (0, -d / 2 - 0.5, h * 0.45), (w * 0.9, 1.0, 0.25), timber_dark, e, base=True)
        kit.box("balcony_rail", (0, -d / 2 - 0.95, h * 0.62), (w * 0.9, 0.12, 0.7), timber_dark, e, base=True)
        kit.gable("roof", (0, 0, h), d + 1.6, w + 1.6, w * 0.32, kit.M.roof, e, rot=(0, 0, math.pi / 2))
        for k in (-1, 1):
            kit.opening("win", (k * w * 0.22, -d / 2, h * 0.65), 1.0, 1.2, 0.2, kit.M.window_glow, e)
        return e

    for x, y, w, d, h in [(8, -4, 7, 6, 7), (16, 4, 6, 5.5, 6.5), (-12, -4, 7, 6, 7.5), (-18, 5, 6, 5, 6),
                          (6, 8, 6, 5, 6), (-10, 9, 6.5, 5, 6.5), (18, -6, 5.5, 5, 6)]:
        chalet(x, y, w, d, h)

    # chapel (hero)
    ch = kit.empty("Chapel", (0, 12.0, 0))
    white = kit.mat("chapel_white", "#F5F2EA", 0.7)
    kit.box("nave", (0, 0, 0), (6, 10, 7), white, ch, base=True)
    kit.gable("nave_roof", (0, 0, 7), 10.6, 6.6, 3.2, kit.M.roof, ch, rot=(0, 0, math.pi / 2))
    kit.box("tower", (0, -5.5, 0), (3.2, 3.2, 14), white, ch, base=True)
    face = kit.mat("chapel_clock", "#F7F1DF", 0.4, "#FFE2A6", 2.0, night=True)
    kit.cyl("clock", (0, -7.15, 11.5), 0.9, 0.15, face, 20, ch, (math.pi / 2, 0, 0))
    kit.prism("spire", [(-1.7, -7.2), (1.7, -7.2), (1.7, -3.8), (-1.7, -3.8)], 9, kit.M.roof, z=14, parent=ch,
              top_scale=0.04)
    kit.opening("door", (0, -7.15, 0), 1.4, 2.6, 0.3, kit.M.window_glow, ch)

    for _ in range(26):
        x, y = rnd.uniform(-25, 25), rnd.uniform(-24, 16)
        if abs(x + 3) < 4 or abs(y + 12) < 2.5:
            continue
        if any(abs(x - cx) < 5 and abs(y - cy) < 5 for cx, cy in [(8, -4), (16, 4), (-12, -4), (-18, 5), (6, 8),
                                                                    (-10, 9), (18, -6), (0, 10)]):
            continue
        kit.conifer(x, y, rnd.uniform(0.8, 1.3))
    lamps(kit, ((-10, -13.8), (4, -13.8), (14, -13.8)), height=3.5)
    kit.floodlight((6, -2, 0.8), (0, 8, 9), energy=8000, cone_deg=45)
