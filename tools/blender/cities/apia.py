"""Apia: the Cathedral of the Immaculate Conception.

Drawn from general knowledge of published photos, shapes and colours
only: Apia's Catholic cathedral on the waterfront (rebuilt 2014 after
the 1880s church), a brilliant white church facing the harbour, its
front framed by two tall square towers with open belfries and small
pointed tops, a big arched window and a statue niche between them; a
long nave behind with arched windows; Beach Road and the seawall in
front, palms, and the green slopes of Mount Vaea behind. 1 unit = 1.5 m."""
import math

from cities._common import hill, lamps, wash

CITY = {
    "id": "apia",
    "national_of": "WS",
    "title": "Immaculate Conception Cathedral",
    "places": ["apia-ws"],
    "lat": -13.8320, "lon": -171.7640, "tz_hours": 13,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 4, 11),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("apia_white", "#F3F1EC", 0.65)
    shade = kit.mat("apia_shade", "#DAD6CD", 0.75)
    sea = kit.mat("apia_harbour", "#2C93B5", 0.12)
    kit.diorama(52)
    kit.box("harbour", (0, -21.0, 0), (52, 10.0, 0.07), sea, base=True)
    kit.box("seawall", (0, -15.8, 0), (52, 0.6, 0.8), M.stone, base=True)
    kit.box("beach_road", (0, -12.8, 0), (52, 5.0, 0.07), M.road, base=True)
    for k in range(9):
        kit.box("dash", (-22 + k * 5.5, -12.8, 0.07), (2.2, 0.25, 0.02), M.line, base=True)
    kit.box("forecourt", (0, -6.5, 0), (20.0, 7.0, 0.06), M.plaza, base=True)
    hill(kit, "mount_vaea", 6.0, 24.0, 26.0, 5.0, 16.0, kit.mat("vaea", "#3F7D42", 0.95), rough=0.12, top=0.25)

    fy, L, W, H = -2.0, 20.0, 12.0, 10.0
    kit.box("nave", (0, fy + L / 2, 0.06), (W, L, H), white, base=True)
    kit.gable("nave_roof", (0, fy + L / 2, 0.06 + H), L + 0.4, W + 0.8, 3.6, shade, rot=(0, 0, math.pi / 2))
    for k in range(5):
        kit.opening("window", (W / 2 - 0.05, fy + 4.0 + k * 3.4, 3.0), 1.4, 4.4, 0.2, M.window_glow,
                    rot=(0, 0, math.pi / 2), pointed=False)
    kit.box("front", (0, fy - 0.3, 0.06), (7.0, 0.6, H + 2.0), white, base=True)
    holder = kit.empty("front_gable", (0, fy - 0.3, H + 2.06))
    kit.prism("front_gable", [(-3.5, 0), (3.5, 0), (0, 2.6)], 0.6, white, parent=holder, rot=(math.pi / 2, 0, 0))
    kit.cyl("gable_cross", (0, fy - 0.3, H + 5.4), 0.08, 1.4, shade, 6)
    kit.opening("portal", (0, fy - 0.55, 0.06), 2.8, 5.0, 0.2, M.window_glow, pointed=False)
    kit.opening("great_window", (0, fy - 0.55, 6.0), 2.6, 4.0, 0.2, M.window_glow, pointed=False)
    kit.box("niche", (0, fy - 0.62, 10.4), (0.9, 0.1, 1.4), shade, base=True)
    for sx in (-1, 1):
        tx, ty = sx * 5.8, fy + 0.6
        kit.box("tower", (tx, ty, 0.06), (4.6, 4.6, 20.0), white, base=True)
        for z in (7.0, 14.0, 20.06):
            kit.box("tower_band", (tx, ty, z), (5.0, 5.0, 0.35), shade, base=True)
        kit.opening("tower_window", (tx, ty - 2.25, 9.0), 1.0, 3.0, 0.15, M.window_glow, pointed=False)
        kit.opening("belfry", (tx, ty - 2.25, 15.4), 1.6, 3.6, 0.15, M.dark, pointed=False)
        kit.box("tower_top", (tx, ty, 20.41), (3.4, 3.4, 1.4), white, base=True)
        kit.cyl("tower_spire", (tx, ty, 21.81 + 1.6), 2.2, 3.2, shade, 4, r2=0.0, rot=(0, 0, math.pi / 4))
        kit.cyl("tower_cross", (tx, ty, 26.0), 0.08, 1.4, shade, 6)

    kit.set_walls(["#F4EFE6", "#E9D9B5", "#CFE6E0", "#F2C9A0"])
    for (x, y) in ((-20.0, -5.0), (20.0, -5.0), (-20.0, 6.0), (20.0, 6.0), (-18.0, 15.0), (18.0, 15.0)):
        kit.roofed(x, y, 7.0, 6.0, rnd.uniform(4.5, 6.0), roof="hip", roof_h=1.4, roof_mat=M.red)
    for (x, y) in ((-24, -9.5), (-12, -9.5), (12, -9.5), (24, -9.5), (-11, 2), (11, 2)):
        kit.palm(x, y, rnd.uniform(1.0, 1.2))
    kit.boat(-14.0, -21.0, 0.2, 7.0, "#F2F0EA")
    kit.boat(10.0, -22.0, -0.3, 5.0, "#C9302C", cabin=False)
    wash(kit, (0, fy, 0.06), 22.0, 10.0, energy=0.2)
    lamps(kit, ((-16, -15.0), (-6, -15.0), (6, -15.0), (16, -15.0)), height=4.5)
    for x, lane, col, kind in ((-17, 0, "#F2F0EA", "car"), (2, 1, "#E8C547", "bus"), (16, 0, "#2B2D33", "car")):
        kit.vehicle(x, -11.9 if lane == 0 else -13.8, 0 if lane == 0 else math.pi, col, kind)
