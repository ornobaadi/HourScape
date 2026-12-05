"""Lome: the Independence Monument.

Checked against Wikipedia (Independence Monument (Togo); 6 Dec 2026)
and its photo, shapes and colours only: a tall pale concrete monument in
two upright halves that together outline a figure raising its arms to
break its chains, the figure cut as a relief in the gap between them; a
white statue of a woman holding up a cooking pot stands in front at its
foot; it closes a long, wide paved esplanade lined with lamps.
1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "lome",
    "national_of": "TG",
    "title": "Independence Monument",
    "places": ["lome-tg"],
    "lat": 6.1319, "lon": 1.2228, "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 3, 10),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    concrete = kit.mat("monument_concrete", "#D8D4CB", 0.8)
    relief = kit.mat("monument_relief", "#B9B3A7", 0.85)
    white = kit.mat("monument_white", "#F4F2ED", 0.6)
    paving = kit.mat("esplanade", "#D4CBBB", 0.9)
    paving_dk = kit.mat("esplanade_band", "#B8AC98", 0.9)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("esplanade", (0, 2.0, 0), (34.0, 40.0, 0.06), paving, base=True)
    for x in (-9.0, -3.0, 3.0, 9.0):
        kit.box("esplanade_band", (x, -2.0, 0.06), (0.8, 30.0, 0.02), paving_dk, base=True)

    my = 10.0
    kit.box("monument_base", (0, my, 0.06), (16.0, 7.0, 1.2), concrete, base=True)
    for sx in (-1, 1):
        # each half: a tall slab whose inner edge steps out to the raised arm
        pts = [(sx * 1.6, -1.5), (sx * 6.5, -1.5), (sx * 6.5, 1.5), (sx * 1.6, 1.5)]
        if sx < 0:
            pts = list(reversed(pts))
        kit.prism("monument_half", pts, 19.0, concrete, loc=(0, my, 1.26), top_scale=0.9)
        kit.box("monument_shoulder", (sx * 2.2, my, 15.0), (1.4, 3.0, 4.0), concrete, base=True)
        kit.beam("monument_arm", (sx * 2.0, my, 17.0), (sx * 1.0, my, 21.5), 1.1, concrete, d=3.0)
    # the figure in the gap: body, raised arms, broken chain links
    kit.box("relief_body", (0, my + 0.6, 1.26), (2.6, 1.6, 13.5), relief, base=True)
    kit.ico("relief_head", (0, my + 0.6, 15.8), 1.1, relief)
    for sx in (-1, 1):
        kit.beam("relief_arm", (sx * 0.8, my + 0.6, 13.6), (sx * 1.2, my + 0.6, 19.0), 0.6, relief)
        kit.ico("chain_link", (sx * 1.3, my - 0.2, 19.6), 0.45, M.iron, squash=0.5)

    # the woman with the pot on her pedestal in front
    wy = my - 6.0
    kit.box("statue_pedestal", (0, wy, 0.06), (2.6, 2.6, 2.6), concrete, base=True)
    kit.cyl("woman_robe", (0, wy, 2.66 + 1.6), 0.8, 3.2, white, 10, r2=0.5)
    kit.ico("woman_head", (0, wy, 6.25), 0.48, white)
    kit.beam("woman_arm", (0.4, wy, 5.4), (0.3, wy - 0.2, 7.0), 0.26, white)
    kit.cyl("woman_pot", (0.2, wy - 0.15, 7.4), 0.6, 0.8, white, 10, r2=0.45)

    for k in range(6):   # the lamps lining the esplanade
        y = -12.0 + k * 5.0
        for sx in (-1, 1):
            kit.cyl("esplanade_pole", (sx * 13.0, y, 2.5), 0.1, 5.0, M.pole, 8)
            kit.ico("esplanade_globe", (sx * 13.0, y, 5.2), 0.4, M.bulb)
    for (x, y) in ((-21, -12), (21, -12), (-21, 4), (21, 4), (-21, 18), (21, 18)):
        kit.palm(x, y, rnd.uniform(0.9, 1.05))
    wash(kit, (0, my, 1.26), 20.0, 7.0, energy=0.4)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-13, 23), (13, 23)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#E8C547"), (11, 0, "#2B2D33"), (20, 1, "#C9C2B0", "van")])
