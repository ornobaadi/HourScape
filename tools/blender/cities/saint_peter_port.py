"""St Peter Port: Castle Cornet and the harbour.

Drawn from general knowledge of published photos, shapes and colours
only: the granite castle on its tidal islet at the end of the harbour
breakwater, walls and bastions climbing in levels to the citadel with
its keep; the harbour full of yachts; and the town rising behind the
quay in grey granite and white-rendered Georgian houses with slate
roofs, the tower of the Town Church among them. 1 unit = 2 m."""
import math

CITY = {
    "id": "saint_peter_port",
    "national_of": "GG",
    "title": "Castle Cornet",
    "places": ["saint-peter-port-gg"],
    "lat": 49.4512, "lon": -2.5305, "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 1, 8),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    granite = kit.mat("guernsey_granite", "#8F8B84", 0.9)
    granite2 = kit.mat("guernsey_granite_light", "#A9A49A", 0.9)
    slate = kit.mat("guernsey_slate", "#56606A", 0.65)
    sea = kit.mat("channel_sea", "#3D7FA8", 0.12)
    kit.diorama(52)
    kit.box("harbour", (0, -14.0, 0), (52, 24.0, 0.07), sea, base=True)
    kit.box("quay", (0, -1.0, 0), (52, 2.0, 1.0), granite2, base=True)
    kit.box("quay_road", (0, 3.0, 0), (52, 6.0, 0.06), M.road, base=True)

    # the breakwater out to the castle islet, front right
    kit.box("breakwater", (6.0, -8.0, 0), (2.4, 12.0, 1.2), granite2, base=True)
    ix, iy = 10.0, -18.0
    kit.prism("islet", [(-9, -6), (8, -7), (10, 0), (6, 6), (-6, 5), (-10, -1)], 1.6, kit.mat("rocks", "#6F6A62", 0.95),
              loc=(ix, iy, 0), top_scale=0.92)
    levels = ((1.6, 3.5, [(-8, -5), (7, -6), (9, 0), (5, 5), (-5, 4), (-9, -1)], granite),
              (5.1, 3.0, [(-5, -3), (5, -4), (6, 0), (3, 3.5), (-4, 3), (-6, 0)], granite2),
              (8.1, 2.6, [(-3, -2), (3, -2.5), (3.5, 1.5), (-2.5, 2)], granite))
    for z, h, pts, m in levels:
        kit.prism("castle_wall", pts, h, m, loc=(ix, iy, z), top_scale=0.97)
        for (px, py) in pts[:3]:
            kit.box("bastion_parapet", (ix + px * 0.95, iy + py * 0.95, z + h), (1.2, 1.2, 0.6), m, base=True)
    kx, ky = ix + 0.5, iy - 0.3
    kit.box("keep", (kx, ky, 10.7), (3.4, 3.4, 3.4), granite2, base=True)
    for k in range(3):
        for sgn in (-1, 1):
            kit.box("crenel", (kx - 1.2 + k * 1.2, ky + sgn * 1.55, 14.1), (0.6, 0.3, 0.6), granite2, base=True)
    kit.box("flagpole", (kx, ky, 14.1), (0.12, 0.12, 3.0), M.pole, base=True)
    kit.box("flag", (kx + 0.7, ky, 16.3), (1.4, 0.05, 0.9), kit.mat("gg_flag", "#F2F0EA", 0.7), base=True)
    kit.box("flag_cross", (kx + 0.7, ky - 0.03, 16.3), (1.4, 0.05, 0.25), M.red, base=True)
    kit.opening("castle_gate", (ix - 2.0, iy - 5.35, 1.6), 1.6, 2.4, 0.2, M.dark, pointed=False)
    for (x, y, z) in ((ix - 4, iy - 5.32, 2.8), (ix + 2, iy - 5.65, 2.8), (ix, iy - 3.55, 6.2)):
        kit.box("castle_window", (x, y, z), (0.8, 0.1, 1.2), M.window_glow, base=True)

    # yachts in the harbour
    for (x, y, yaw) in ((-18, -8, 0.1), (-12, -12, -0.2), (-6, -7, 0.3), (-16, -18, 0.0), (-4, -16, -0.1),
                        (18, -6, 0.2)):
        kit.boat(x, y, yaw, 4.5, rnd.choice(["#F2F0EA", "#E8E4DA", "#2E5E9E"]))
        kit.box("mast", (x, y, 0.6), (0.08, 0.08, 6.0), M.pole, base=True)

    # the town rising behind the quay, the Town Church tower
    kit.set_walls(["#EDEAE3", "#D9D4CB", "#E9E1D2", "#CFC9BF", "#F2EEE6"])
    for row, (y, z, hr) in enumerate(((9.5, 0.0, (7.0, 9.0)), (16.0, 2.5, (7.0, 9.5)), (22.5, 5.0, (7.0, 10.0)))):
        if z > 0:
            kit.box("terrace", (0, y, 0), (52, 6.5, z), granite, base=True)
        x = -24.5
        while x < 24.0:
            w = rnd.uniform(4.5, 6.5)
            m = rnd.choice(M.buildings)
            h = rnd.uniform(*hr)
            kit.box("house", (x + w / 2, y, z), (w - 0.3, 5.0, h), m, base=True)
            kit.gable("house_roof", (x + w / 2, y, z + h), w - 0.1, 5.2, 1.8, slate)
            x += w
    kit.box("church_tower", (-10.0, 9.5, 0.0), (3.0, 3.0, 14.0), granite, base=True)
    kit.cyl("church_spire", (-10.0, 9.5, 14.0 + 3.0), 2.0, 6.0, slate, 4, r2=0.0, rot=(0, 0, math.pi / 4))
    for x in (-18.0, -6.0, 6.0, 18.0):
        kit.lamp(x, 0.4, 4.5)
    for ang in (-120, -60):
        a = math.radians(ang)
        kit.floodlight((ix + math.cos(a) * 16, iy + 2 + math.sin(a) * 16, 3.0), (ix, iy, 7.0), energy=4500,
                       cone_deg=45)
    traffic_y = 3.0
    for x, col in ((-14, "#F2F0EA"), (2, "#2E5E9E"), (16, "#C9302C")):
        kit.vehicle(x, traffic_y + (-1.2 if x < 0 else 1.2), 0 if x < 0 else math.pi, col)
