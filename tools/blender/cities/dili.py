"""Dili: Cristo Rei.

Drawn from general knowledge of published photos, shapes and colours
only: the 27 m copper statue of Christ (1996) standing on a globe atop
Cape Fatucama, arms held out and slightly down, facing the bay; a long
stair with the Stations of the Cross climbs the green headland; a
pale sand beach and the turquoise water of the Ombai Strait below.
Statue enlarged against the hill so it reads. 1 unit = 4 m."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "dili",
    "national_of": "TL",
    "title": "Cristo Rei of Dili",
    "places": ["dili-tl"],
    "lat": -8.5148, "lon": 125.6091, "tz_hours": 9,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.0, 4, 12),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    copper = kit.mat("cristo_copper", "#9E6B4A", 0.4)
    globe = kit.mat("cristo_globe", "#B98A5E", 0.45)
    hill = kit.mat("fatucama_green", "#5F8F4A", 0.95)
    cliff = kit.mat("fatucama_rock", "#9A8B72", 0.95)
    sea = kit.mat("ombai_sea", "#33A9B8", 0.12)
    sand = kit.mat("dili_sand", "#EADBB6", 0.95)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("sea", (-14.0, 4.0, 0), (24.0, 44.0, 0.07), sea, base=True)
    kit.box("beach", (-1.0, -6.0, 0), (6.0, 24.0, 0.1), sand, base=True)

    # the headland: a stack of tapering green tiers with rocky skirts
    hx, hy = 12.0, 8.0
    tiers = ((0.0, 4.0, 13.0, 15.0), (4.0, 4.0, 10.5, 12.5), (8.0, 3.5, 8.0, 10.0), (11.5, 3.0, 5.5, 7.0))
    for z, h, rx, ry in tiers:
        pts = [(rx * math.cos(a), ry * math.sin(a)) for a in [2 * math.pi * k / 12 for k in range(12)]]
        kit.prism("headland_rock", pts, h * 0.45, cliff, loc=(hx, hy, z), top_scale=0.96)
        kit.prism("headland", [(x * 0.96, y * 0.96) for x, y in pts], h * 0.55, hill, loc=(hx, hy, z + h * 0.45),
                  top_scale=0.86)
    top = 14.5
    kit.cyl("summit", (hx, hy, top + 0.3), 3.0, 0.6, kit.M.stone, 16)
    # the stair up the front of the headland, with small shrine posts
    for k in range(14):
        t = k / 13
        x = hx - 8.0 + t * 7.0
        y = hy - 12.5 + t * 9.0
        z = top * t
        kit.box("stair", (x, y, 0.0), (1.4, 1.4, z + 0.3), kit.M.stone, base=True)
        if k % 3 == 1:
            kit.box("station", (x + 1.2, y, z), (0.5, 0.5, 1.0), kit.mat("station_white", "#F2EEE6", 0.7), base=True)
    # the globe and the statue
    gz = top + 0.6
    kit.cyl("globe_plinth", (hx, hy, gz + 0.6), 1.4, 1.2, kit.M.stone, 16)
    kit.ico("globe", (hx, hy, gz + 3.9), 2.9, globe)
    sz = gz + 6.5
    e = kit.empty("cristo", (hx, hy, sz), rot=(0, 0, math.radians(-30)), scale=1.6)
    kit.lathe("robe", [(1.0, 0.0), (0.95, 2.0), (0.8, 5.0), (0.75, 7.2), (0.6, 8.2), (0, 8.4)], copper, 12, parent=e)
    kit.ico("head", (0, 0, 9.0), 0.6, copper, parent=e)
    for sx in (-1, 1):
        kit.beam("arm", (sx * 0.6, 0, 7.6), (sx * 3.8, -0.4, 6.2), 0.45, copper, parent=e)
        kit.ico("hand", (sx * 4.0, -0.45, 6.1), 0.3, copper, parent=e)

    # palms along the beach road, the town at the left edge
    for (x, y) in ((-1, -14), (-1, -8), (-2, -2)):
        kit.palm(x, y, rnd.uniform(0.95, 1.1))
    kit.set_walls(["#EFE6D2", "#E5D3B3", "#F2EEE4", "#CFE0D8"])
    for (x, y, w, d, h) in ((8.0, -13.0, 6, 5, 5.0), (16.0, -13.0, 6, 5, 6.0), (23.0, -10.0, 5, 6, 5.5)):
        kit.roofed(x, y, w, d, h, roof="hip", roof_h=1.2, roof_mat=M.terracotta)
    for (x, y, yaw) in ((-16, -10, 0.3), (-10, 6, -0.4), (-20, 14, 0.1)):
        kit.boat(x, y, yaw, 5.0, rnd.choice(["#F2F0EA", "#E8C547", "#3E78B8"]))
    lamps(kit, ((-6, -16.5), (6, -16.5), (1.5, -11)))
    for ang in (-140, -70):
        a = math.radians(ang)
        kit.floodlight((hx + math.cos(a) * 20, hy + math.sin(a) * 20, 6.0), (hx, hy, sz + 6.0), energy=5000,
                       cone_deg=30)
    traffic(kit, [(-16, 0, "#F2F0EA"), (-2, 1, "#2B2D33"), (10, 0, "#E8C547", "van")])
