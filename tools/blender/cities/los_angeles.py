"""Los Angeles: Griffith Observatory on the slope of Mount Hollywood, palms
and the city grid below.

Proportions (from memory of published figures, not verified this session): 1935 Art Deco building in
white concrete; a large central copper-clad planetarium dome (~23 m
across) with two smaller telescope domes on the wings joined by
colonnaded arcades; the Astronomers Monument on the front lawn.
Scale: 1 unit = 2.6 m."""
import math

CITY = {
    "id": "los_angeles",
    "title": "Griffith Observatory",
    "places": ["los-angeles-us"],
    "lat": 34.1184,
    "lon": -118.3004,
    "tz_hours": -8,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("griffith_white", "#F0EDE6", 0.75)
    copper = kit.mat("griffith_copper", "#6E8C82", 0.5)
    hill = kit.mat("chaparral", "#A89A6A", 0.95)
    hill2 = kit.mat("chaparral2", "#8E8A5A", 0.95)
    kit.set_walls(["#E9DFCF", "#D9C9AE", "#F1E7D2", "#C9D3DD"])

    kit.diorama(52)
    # Mount Hollywood slope behind; the observatory terrace cut into it
    kit.lathe("mount", [(24, 0), (19, 5), (12, 10), (6, 13), (0, 14)], hill, 16, (-2, 20.5, 0), sx=1.0, sy=0.23)
    kit.lathe("ridge", [(8, 0), (5.5, 4), (2.5, 7), (0, 8)], hill2, 12, (17.5, 17.0, 0), sx=1.0, sy=0.9)
    kit.box("terrace", (0, 1.0, 0), (40, 24, 1.6), M.plaza, base=True)
    kit.box("lawn", (0, -6.0, 1.6), (14, 7, 0.1), M.grass, base=True)
    observatory(kit, 0, 4.0, white, copper)
    # Astronomers Monument
    kit.box("monument_base", (0, -6.0, 1.7), (2.4, 2.4, 1.2), white, base=True)
    kit.prism("monument", [(-0.7, -0.7), (0.7, -0.7), (0.7, 0.7), (-0.7, 0.7)], 5.0, white, z=2.9,
              loc=(0, -6.0, 0), top_scale=0.5)
    # the road up and the city grid below in front
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    for x in range(-24, 25, 4):
        kit.palm(x + rnd.uniform(-0.4, 0.4), -17.5, rnd.uniform(1.0, 1.25))
    for p in [(-14, -10), (14, -10), (-10, 10), (10, 10)]:
        kit.lamp(*p)
    for sx in (-1, 1):
        kit.floodlight((sx * 9, -10, 1.6), (0, 4, 10), energy=13000, cone_deg=60)
    for x, lane, col in [(-15, 0, "#E8E4DA"), (-4, 1, "#C9473A"), (9, 0, "#3B4A5E"), (19, 1, "#F2C230")]:
        kit.vehicle(x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, col,
                    "taxi" if col == "#F2C230" else "car")


def observatory(kit, x, y, white, copper):
    e = kit.empty("Griffith", (x, y, 1.6))
    # central rotunda block with the planetarium dome
    kit.box("centre", (0, 2.0, 0), (12, 10, 6.0), white, e, base=True)
    kit.box("entrance", (0, -3.4, 0), (5.0, 1.2, 5.0), white, e, base=True)
    kit.opening("door", (0, -3.7, 0), 1.8, 3.2, 0.3, kit.M.window_glow, e, pointed=False)
    kit.cyl("drum", (0, 2.0, 7.0), 4.6, 2.0, white, 24, e)
    kit.dome("planetarium", (0, 2.0, 8.0), 4.6, copper, h=4.0, segs=24, parent=e)
    kit.cyl("dome_lantern", (0, 2.0, 12.2), 0.4, 0.6, white, 8, e)
    # colonnaded arcades to the two telescope towers
    for sx in (-1, 1):
        ax = sx * 9.0
        kit.box("arcade_roof", (ax, -0.5, 3.6), (6.0, 2.4, 0.5), white, e, base=True)
        kit.box("arcade_back", (ax, 0.4, 0), (6.0, 0.6, 3.6), white, e, base=True)
        for k in range(5):
            kit.box("arcade_col", (ax - 2.4 + k * 1.2, -1.3, 0), (0.35, 0.35, 3.6), white, e, base=True)
        tx = sx * 13.5
        kit.box("tower", (tx, -0.5, 0), (4.8, 4.8, 6.5), white, e, base=True)
        kit.box("tower_step", (tx, -0.5, 6.5), (4.0, 4.0, 1.0), white, e, base=True)
        kit.cyl("tower_drum", (tx, -0.5, 8.0), 1.8, 1.0, white, 16, e)
        kit.dome("telescope_dome", (tx, -0.5, 8.5), 1.9, copper, h=1.9, segs=16, parent=e)
        kit.box("slit", (tx + 0.4, -0.5 - 1.2, 9.0), (0.4, 0.6, 1.4), kit.M.dark, e, base=True,
                rot=(0, math.radians(-30), 0))
