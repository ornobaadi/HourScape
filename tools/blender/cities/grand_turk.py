"""Turks and Caicos: Grand Turk Lighthouse and Cockburn Town.

Drawn from general knowledge of published photos, shapes and colours
only: the white cast-iron lighthouse (1852) on the north point of Grand
Turk, a slender tapering tower with a black lantern and gallery, its
little keeper's house beside it; low limestone walls and scrub; the
pale turquoise sea and reef break; in Cockburn Town on Front Street,
Bermudian-style white houses with stepped stone chimneys, louvred
shutters and hipped roofs, a salt pond with its windmill, and the
island's wild donkeys. The national scene, placed at Providenciales,
the islands' largest town. 1 unit = 1 m."""
import math

from cities._common import lamps, wash

CITY = {
    "id": "grand_turk",
    "national_of": "TC",
    "title": "Grand Turk Lighthouse",
    "places": ["providenciales-tc"],
    "lat": 21.5131, "lon": -71.1335, "tz_hours": -5,
    "north_deg": 0.0,
    "ortho_scale": 92,
    "target": (0.0, 3, 10),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("tc_white", "#F3F1EA", 0.55)
    black = kit.mat("tc_lantern", "#22252A", 0.4)
    sea = kit.mat("tc_sea", "#34C3C8", 0.1)
    reef = kit.mat("tc_reef", "#8ADBD6", 0.15)
    sand = kit.mat("tc_sand", "#EFE6CF", 0.95)
    scrub = kit.mat("tc_scrub", "#7E9A5A", 0.95)
    kit.diorama(52)
    kit.box("sea", (0, 18.5, 0), (52, 15.0, 0.07), sea, base=True)
    kit.box("reef", (0, 22.0, 0), (52, 2.0, 0.09), reef, base=True)
    kit.prism("beach", [(-26, 8.0), (26, 8.0), (26, 11.0), (-26, 11.0)], 0.12, sand)
    kit.box("ground", (0, -4.0, 0), (52, 24.0, 0.05), kit.mat("tc_ground", "#C9C1A3", 0.95), base=True)
    kit.box("front_street", (0, -20.5, 0), (52, 5.0, 0.07), M.road, base=True)
    kit.box("salt_pond", (-14.0, -10.0, 0), (18.0, 7.0, 0.06), kit.mat("salina", "#C6B8C6", 0.3), base=True)

    # the lighthouse, keeper's house beside it
    lx, ly = 6.0, 2.0
    kit.cyl("lh_base", (lx, ly, 0.4), 2.6, 0.8, white, 16)
    kit.lathe("lh_tower", [(2.0, 0.8), (1.75, 6.0), (1.45, 12.0), (1.25, 17.0)], white, 16, loc=(lx, ly, 0))
    for z in (5.0, 10.0):
        kit.opening("lh_window", (lx, ly - 1.55, z), 0.5, 1.0, 0.12, M.window_glow, pointed=False)
    kit.cyl("gallery", (lx, ly, 17.2), 2.0, 0.4, black, 16)
    for k in range(16):
        a = 2 * math.pi * k / 16
        kit.cyl("gallery_rail", (lx + 1.95 * math.cos(a), ly + 1.95 * math.sin(a), 17.9), 0.04, 1.0, black, 4)
    kit.cyl("lantern_glass", (lx, ly, 18.9), 1.0, 2.0,
            kit.mat("tc_lamp", "#F6E7C4", 0.3, "#FFE3A0", 6.0, night=True), 12)
    kit.cyl("lantern_roof", (lx, ly, 20.4), 1.25, 1.0, black, 12, r2=0.3)
    kit.cyl("vent", (lx, ly, 21.2), 0.25, 0.6, black, 8)
    kit.box("keeper_house", (lx + 6.5, ly + 0.5, 0.0), (6.0, 5.0, 3.4), white, base=True)
    kit.prism("keeper_roof", [(-3.2, -2.7), (3.2, -2.7), (3.2, 2.7), (-3.2, 2.7)], 1.8, M.red,
              loc=(lx + 6.5, ly + 0.5, 3.4), top_scale=0.25)
    kit.box("stone_wall", (lx + 2.0, ly - 5.0, 0.0), (18.0, 0.5, 0.9), kit.mat("lime_wall", "#D8D0BE", 0.9),
            base=True)

    # Front Street houses: white Bermudian with stepped chimneys
    for (x, w, roofc) in ((-20.0, 7.0, M.red), (-11.0, 7.0, M.roof), (-2.0, 6.0, M.red), (8.0, 7.0, M.roof),
                          (18.0, 8.0, M.red)):
        y = -15.5
        kit.box("bermudian", (x, y, 0.05), (w, 4.0, 3.4), white, base=True)
        kit.prism("bermudian_roof", [(-w / 2 - 0.2, -2.2), (w / 2 + 0.2, -2.2), (w / 2 + 0.2, 2.2), (-w / 2 - 0.2, 2.2)],
                  1.6, roofc, loc=(x, y, 3.45), top_scale=0.3)
        kit.box("chimney", (x + w / 2 - 0.6, y + 0.5, 0.05), (1.2, 1.4, 5.6), white, base=True)
        kit.box("chimney_step", (x + w / 2 - 0.6, y + 0.5, 0.05), (1.6, 1.8, 3.0), white, base=True)
        for k in range(int(w // 2)):
            kit.box("louvre", (x - w / 2 + 1.2 + k * 2.0, y - 2.04, 0.9), (0.9, 0.1, 1.6),
                    kit.mat("louvre_blue", "#6FA6C9", 0.6), base=True)
    # salt pond windmill, scrub, donkeys
    kit.cyl("windmill_post", (-14.0, -10.0, 2.5), 0.15, 5.0, M.pole, 6)
    for k in range(4):
        a = k * math.pi / 2 + 0.3
        kit.beam("vane", (-14.0, -10.2, 5.0), (-14.0 + 1.8 * math.cos(a), -10.2, 5.0 + 1.8 * math.sin(a)), 0.25,
                 white)
    for (x, y) in ((-20, 4), (-12, 3), (-4, 6), (17, 6), (22, 2), (20, -4), (-22, -3)):
        kit.ico("scrub", (x, y, 0.4), rnd.uniform(0.9, 1.4), scrub, squash=0.6)
    donkey = kit.mat("donkey", "#8A7C6C", 0.9)
    for (x, y, yaw) in ((-6.0, -4.0, 0.3), (-3.5, -5.5, -0.6)):
        e = kit.empty("donkey", (x, y, 0.0), (0, 0, yaw))
        kit.box("donkey_body", (0, 0, 0.8), (1.5, 0.55, 0.7), donkey, e, base=True)
        kit.box("donkey_head", (0.9, 0, 1.3), (0.6, 0.35, 0.4), donkey, e, base=True)
        for sx in (-0.5, 0.5):
            for sy in (-0.18, 0.18):
                kit.box("donkey_leg", (sx, sy, 0.0), (0.15, 0.15, 0.8), donkey, e, base=True)
    for (x, y) in ((-24, -12), (24, -11), (2, -11)):
        kit.palm(x, y, rnd.uniform(0.9, 1.05))
    wash(kit, (lx, ly, 0.0), 20.0, 4.0, energy=0.25)
    lamps(kit, ((-16, -18.0), (0, -18.0), (16, -18.0)), height=4.5)
    kit.vehicle(-8.0, -21.2, 0, "#F2F0EA")
    kit.vehicle(12.0, -19.8, math.pi, "#3E78B8", "van")
