"""Port of Spain: the Red House.

Checked against Wikipedia (Red House (Trinidad and Tobago); 6 Dec 2026)
and its photo, shapes and colours only: the Beaux-Arts parliament
building painted a deep red with white trim, two long two-storey wings
of arched windows behind arcades meeting at a central rotunda under a
pale ribbed dome with a lantern, corner pavilions with small domed
turrets; palms and a railed lawn in front, Woodford Square across the
street. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "port_of_spain",
    "national_of": "TT",
    "title": "The Red House",
    "places": ["port-of-spain-tt"],
    "lat": 10.6531, "lon": -61.5108, "tz_hours": -4,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 3, 8),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    red = kit.mat("red_house", "#A8312F", 0.75)
    white = kit.mat("red_house_trim", "#F2EEE6", 0.6)
    roof = kit.mat("red_house_roof", "#6B7378", 0.6)
    dome = kit.mat("red_house_dome", "#E4E2DA", 0.5)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)

    fy = 2.0
    W, D = 38.0, 10.0
    kit.box("red_house", (0, fy + D / 2, 0.06), (W, D, 9.0), red, base=True)
    kit.box("cornice", (0, fy + D / 2, 9.06), (W + 0.4, D + 0.4, 0.5), white, base=True)
    kit.box("plinth", (0, fy + D / 2, 0.06), (W + 0.3, D + 0.3, 0.9), white, base=True)
    kit.prism("wing_roof", [(-W / 2, -D / 2), (W / 2, -D / 2), (W / 2, D / 2), (-W / 2, D / 2)], 2.2, roof,
              loc=(0, fy + D / 2, 9.56), top_scale=0.6)
    for k in range(12):   # two storeys of arched windows with white surrounds
        x = -17.0 + k * (34.0 / 11)
        if abs(x) < 4.0:
            continue
        for z in (1.4, 5.4):
            kit.opening("window_trim", (x, fy + 0.04, z - 0.2), 1.6, 3.2, 0.12, white, pointed=False)
            kit.opening("window", (x, fy - 0.02, z), 1.1, 2.6, 0.12, M.window_glow, pointed=False)
    # the central rotunda and its ribbed dome
    kit.cyl("rotunda", (0, fy + 2.0, 0.06 + 6.0), 5.0, 12.0, red, 20)
    kit.cyl("rotunda_cornice", (0, fy + 2.0, 12.3), 5.4, 0.5, white, 20)
    for k in range(6):   # tall arched windows round the drum front
        a = math.radians(-150 + k * 24)
        kit.box("rotunda_window", (5.0 * math.cos(a), fy + 2.0 + 5.0 * math.sin(a), 6.0), (0.9, 0.3, 4.0),
                M.window_glow, base=True, rot=(0, 0, a + math.pi / 2))
    kit.dome("rotunda_dome", (0, fy + 2.0, 12.55), 5.2, dome, h=5.6, segs=16)
    for k in range(8):
        a = 2 * math.pi * k / 8
        pts = [(r, 12.55 + 5.6 * math.sqrt(max(0.0, 1 - (r / 5.2) ** 2)) + 0.08) for r in (5.15, 4.6, 3.6, 2.2, 1.0)]
        for (r0, z0), (r1, z1) in zip(pts, pts[1:]):   # ribs follow the curve of the dome
            kit.beam("dome_rib", (r0 * math.cos(a), fy + 2.0 + r0 * math.sin(a), z0),
                     (r1 * math.cos(a), fy + 2.0 + r1 * math.sin(a), z1), 0.3, white)
    kit.cyl("lantern", (0, fy + 2.0, 18.15 + 1.0), 1.1, 2.0, white, 10)
    kit.dome("lantern_cap", (0, fy + 2.0, 20.15), 1.2, dome, h=1.2, segs=10)
    # the corner pavilions with small domed turrets
    for sx in (-1, 1):
        px = sx * (W / 2 - 2.0)
        kit.box("pavilion", (px, fy + 1.5, 0.06), (5.0, 5.0, 11.0), red, base=True)
        kit.box("pavilion_cornice", (px, fy + 1.5, 11.06), (5.4, 5.4, 0.5), white, base=True)
        kit.cyl("turret", (px, fy + 1.5, 11.56 + 1.2), 1.6, 2.4, white, 12)
        kit.dome("turret_dome", (px, fy + 1.5, 13.96), 1.7, dome, h=2.0, segs=12)
        kit.opening("pavilion_window", (px, fy - 0.95, 3.0), 1.6, 5.0, 0.2, M.window_glow, pointed=False)

    # the railed lawn with palms and a fountain
    kit.box("lawn_rail", (0, -6.0, 0.86), (36.0, 0.08, 0.08), white, base=True)
    for k in range(19):   # a light railing: posts and a white top rail
        kit.box("rail_post", (-18.0 + k * 2.0, -6.0, 0.06), (0.1, 0.1, 0.84), M.iron, base=True)
    kit.cyl("fountain", (0, -2.5, 0.4), 2.2, 0.7, white, 20)
    kit.cyl("fountain_water", (0, -2.5, 0.76), 1.9, 0.04, M.water, 20)
    for x in (-16, -10, 10, 16):
        kit.palm(x, -2.0, rnd.uniform(1.0, 1.1))
    for (x, y) in ((-20, -12), (-14, -13), (14, -13), (20, -12)):
        kit.tree(x, y, rnd.uniform(0.9, 1.0))
    kit.set_walls(["#E7DDC8", "#D3CBBE", "#E9D8B6"])
    for (x, h) in ((-17.0, 10.0), (-4.0, 13.0), (8.0, 9.0), (19.0, 12.0)):
        kit.building(x, 21.0, 10.0, 7.0, h, rooftop_tank=0.4, stair_room=0.3)
    wash(kit, (0, fy, 0.06), 18.0, 16.0, energy=0.35)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-6, -8), (6, -8)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#C9302C"), (10, 0, "#2B2D33"), (21, 1, "#E8C547", "bus")])
