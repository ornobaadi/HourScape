"""Tanzania: Stone Town, Zanzibar.

Drawn from the user's reference photo and general knowledge, shapes and
colours only: the old Swahili-Arab town packed onto its point between
turquoise shallows, a crescent of white sand along the seafront; tall
whitewashed and pale ochre houses under red and terracotta hipped roofs;
on the waterfront the House of Wonders (Beit al-Ajaib), a big white
palace wrapped in tiers of slender-columned verandas with a clock tower
on top, and beside it the brown crenellated walls of the Old Fort;
palms, and dhows with lateen sails in the bay. 1 unit = 2 m."""
import math

CITY = {
    "id": "stone_town",
    "national_of": "TZ",
    "title": "Stone Town, Zanzibar",
    "places": ["zanzibar-tz"],
    "lat": -6.1622, "lon": 39.1921, "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 2, 8),
}


def dhow(kit, x, y, yaw, s=1.0):
    e = kit.empty("dhow", (x, y, -0.05), (0, 0, yaw))
    hull = kit.mat("dhow_hull", "#7A5236", 0.7)
    sail = kit.mat("dhow_sail", "#EFE8D8", 0.8)
    L, W = 6.0 * s, 1.8 * s
    kit.prism("dhow_hull", [(-L / 2, -W / 2), (L * 0.25, -W / 2), (L / 2, 0), (L * 0.25, W / 2), (-L / 2, W / 2)],
              0.8 * s, hull, parent=e)
    kit.box("dhow_mast", (0.3 * s, 0, 0.8 * s), (0.15, 0.15, 4.0 * s), hull, e, base=True)
    kit.mesh("dhow_sail", [(-2.0 * s, 0, 1.4 * s), (2.8 * s, 0, 5.6 * s), (1.2 * s, 0, 1.0 * s)],
             [[0, 1, 2]], sail, e)


def build(kit):
    M, rnd = kit.M, kit.rnd
    sea = kit.mat("zanzibar_sea", "#36B7B4", 0.12)
    sand = kit.mat("zanzibar_sand", "#EBDDB8", 0.95)
    white = kit.mat("wonders_white", "#E9E4D8", 0.7)
    fort = kit.mat("old_fort", "#9C7556", 0.9)
    roofred = kit.mat("zanzibar_roof", "#BF5B36", 0.8)
    kit.diorama(52)
    kit.box("sea", (0, -19.0, 0), (52, 14.0, 0.07), sea, base=True)
    kit.box("sea_side", (21.5, 4.0, 0), (9.0, 32.0, 0.07), sea, base=True)
    kit.prism("beach", [(-26, -12.0), (17, -12.0), (19.5, -9.0), (19.5, 20.0), (17, 20.0), (17, -6.0), (-26, -6.0)],
              0.12, sand)
    kit.box("promenade", (-4.0, -5.0, 0), (42.0, 2.4, 0.2), M.stone, base=True)

    # the House of Wonders, centre front, facing the sea
    hx, hy = -1.5, 1.0
    W, D = 14.0, 9.0
    kit.box("wonders", (hx, hy + D / 2, 0.06), (W, D, 11.0), white, base=True)
    for k, z in enumerate((0.06, 3.7, 7.3)):   # three tiers of verandas on slender columns
        kit.box("veranda_floor", (hx, hy - 1.0, z + 3.3), (W + 4.4, 2.4, 0.3), white, base=True)
        for c in range(10):
            x = hx - W / 2 - 2.0 + c * (W + 4.0) / 9
            kit.cyl("veranda_column", (x, hy - 2.0, z + 1.65), 0.14, 3.3, white, 8)
        for c in range(6):
            kit.opening("wonders_window", (hx - W / 2 + 1.6 + c * (W - 3.2) / 5, hy + 0.05, z + 0.6), 1.2, 2.2, 0.15,
                        M.window_glow, pointed=False)
    kit.box("wonders_roof", (hx, hy + D / 2 - 1.0, 11.0), (W + 4.6, D + 3.0, 0.4), kit.M.roof, base=True)
    kit.box("clock_tower", (hx, hy + 3.0, 11.4), (3.0, 3.0, 5.0), white, base=True)
    kit.cyl("clock_face", (hx, hy + 1.46, 14.6), 0.8, 0.1, kit.mat("clock_face", "#F4EFE2", 0.4), 16,
            rot=(math.pi / 2, 0, 0))
    kit.prism("clock_roof", [(-1.8, -1.8), (1.8, -1.8), (1.8, 1.8), (-1.8, 1.8)], 1.6, kit.M.roof,
              loc=(hx, hy + 3.0, 16.4), top_scale=0.15)

    # the Old Fort to its left
    fx, fy = -18.5, 4.0
    for (cx, cy, w, d) in ((fx, fy - 5.0, 12.0, 1.4), (fx, fy + 5.0, 12.0, 1.4), (fx - 5.3, fy, 1.4, 10.0),
                           (fx + 5.3, fy, 1.4, 10.0)):
        kit.box("fort_wall", (cx, cy, 0.06), (w, d, 5.0), fort, base=True)
    for k in range(9):
        kit.box("crenel", (fx - 5.4 + k * 1.35, fy - 5.0, 5.06), (0.7, 1.4, 0.7), fort, base=True)
    for sx in (-1, 1):
        kit.cyl("fort_tower", (fx + sx * 5.6, fy - 5.3, 0.06 + 3.3), 1.5, 6.6, fort, 12)
    kit.opening("fort_gate", (fx, fy - 5.75, 0.06), 2.0, 3.2, 0.2, M.dark, pointed=False)
    for (x, y) in ((fx - 2.5, fy), (fx + 2.0, fy + 1.5)):
        kit.tree(x, y, 0.8)

    # the packed town behind and along the point, under red hipped roofs
    kit.set_walls(["#F1EDE3", "#E8DCC4", "#EFE6D2", "#DCC7A4", "#F2EFE8", "#E4D3B2"])
    for (x, y, w, d, h) in ((10.5, 3.25, 4, 5.5, 8.0), (14.5, 0.0, 4.0, 6, 6.0), (9.0, 9.5, 6, 6, 10.0),
                            (14.5, 8.0, 4.5, 7, 8.0), (14.5, 16.0, 4.5, 6, 9.0), (8.5, 17.0, 6, 5, 8.0),
                            (-2.0, 15.5, 7, 5, 9.0), (-10.0, 14.5, 6, 6, 10.0), (-18.0, 15.0, 7, 6, 8.0),
                            (-23.0, 21.5, 5, 6, 10.0), (-15.0, 22.0, 7, 5, 12.0), (-6.0, 22.0, 7, 5, 9.0),
                            (2.5, 22.5, 6, 5, 11.0), (10.0, 23.0, 7, 5, 9.0), (-24.0, 12.5, 4, 5, 7.0)):
        kit.roofed(x, y, w, d, h, roof="hip", roof_h=1.6, roof_mat=roofred)
        for k in range(int(w / 1.8)):
            kit.box("shutter", (x - w / 2 + 0.9 + k * 1.8, y - d / 2 - 0.03, h * 0.6), (0.8, 0.08, 1.4),
                    M.window_glow, base=True)
    for (x, y) in ((-24, -8), (-11, -8.5), (5, -8.5), (12, -8.0), (18, -10.5), (16, 21)):
        kit.palm(x, y, rnd.uniform(0.9, 1.1))
    for (x, y, yaw) in ((-16, -18, 0.2), (6, -21, -0.3), (22, -6, 1.4)):
        dhow(kit, x, y, yaw, 1.0)
    kit.boat(-2.0, -16.0, 0.4, 5.0, "#F2F0EA")
    for (x, y) in ((-14, -4.2), (-6, -4.2), (2, -4.2), (10, -4.2)):
        kit.lamp(x, y, 4.5)
    for ang in (-115, -60, -20):
        a = math.radians(ang)
        kit.floodlight((hx + math.cos(a) * 20, hy + 4.0 + math.sin(a) * 20, 3.0), (hx, hy + 4.0, 6.0),
                       energy=2200 * (20 / 14) ** 2, cone_deg=50)
