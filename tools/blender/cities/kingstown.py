"""Kingstown, Saint Vincent: St Mary's Cathedral.

Drawn from general knowledge of published photos, shapes and colours
only: the Catholic Cathedral of the Assumption (St Mary's, 1823, rebuilt
in the 1930s by a Flemish monk), an eclectic pile of dark grey volcanic
stone with pale trim, Romanesque arches, crenellated parapets and a
crowd of towers and turrets with little pointed tops; palms and a
churchyard around; Kingstown's arcaded stone and painted houses below,
the green hills behind. 1 unit = 1.5 m."""
import math

from cities._common import hill, lamps, traffic, wash

CITY = {
    "id": "kingstown",
    "national_of": "VC",
    "title": "St Mary's Cathedral",
    "places": ["kingstown-vc"],
    "lat": 13.1587, "lon": -61.2248, "tz_hours": -4,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 4, 10),
}


def turret(kit, x, y, z, w, h, stone, trim, cap):
    kit.box("turret", (x, y, z), (w, w, h), stone, base=True)
    kit.box("turret_band", (x, y, z + h), (w + 0.4, w + 0.4, 0.35), trim, base=True)
    for k in range(4):   # crenels
        a = k * math.pi / 2
        kit.box("crenel", (x + math.cos(a) * w * 0.4, y + math.sin(a) * w * 0.4, z + h + 0.35), (0.6, 0.6, 0.6),
                stone, base=True)
    kit.cyl("turret_top", (x, y, z + h + 0.35 + w * 0.55), w * 0.42, w * 1.1, cap, 8, r2=0.0)
    kit.opening("turret_window", (x, y - w / 2 + 0.05, z + h * 0.45), w * 0.3, w * 0.8, 0.15, kit.M.window_glow,
                pointed=False)


def build(kit):
    M, rnd = kit.M, kit.rnd
    stone = kit.mat("stmary_stone", "#4F4D4B", 0.9)
    trim = kit.mat("stmary_trim", "#C9C1B0", 0.8)
    cap = kit.mat("stmary_cap", "#8C3B2E", 0.7)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("churchyard", (0, -6.0, 0), (30.0, 18.0, 0.06), kit.mat("yard", "#C9C0AC", 0.9), base=True)
    hill(kit, "hills", -12.0, 22.0, 20.0, 5.0, 14.0, kit.mat("vc_green", "#3E7A44", 0.95), rough=0.15, top=0.3)
    hill(kit, "hills", 14.0, 23.0, 18.0, 4.5, 18.0, kit.mat("vc_green2", "#4D8C4C", 0.95), rough=0.15, top=0.25)

    fy, L, W, H = 0.0, 18.0, 10.0, 8.0
    kit.box("nave", (0, fy + L / 2, 0.06), (W, L, H), stone, base=True)
    kit.gable("nave_roof", (0, fy + L / 2, 0.06 + H), L + 0.4, W + 0.6, 3.2, M.roof, rot=(0, 0, math.pi / 2))
    for k in range(4):
        y = fy + 4.0 + k * 3.6
        kit.opening("arch_window", (W / 2 - 0.05, y, 2.4), 1.4, 3.4, 0.2, M.window_glow, rot=(0, 0, math.pi / 2),
                    pointed=False)
        kit.box("buttress", (W / 2 + 0.3, y + 1.8, 0.06), (0.6, 0.8, 6.5), stone, base=True)
    # the front: a big Romanesque portal between two turreted towers, a centre gable tower
    kit.box("front", (0, fy - 0.4, 0.06), (W, 0.8, H + 1.0), stone, base=True)
    kit.arch("portal_arch", (0, fy - 0.9, 4.0), 3.2, 0.5, 0.4, trim)
    kit.opening("portal", (0, fy - 0.75, 0.06), 3.2, 5.6, 0.2, M.window_glow, pointed=False)
    for k in range(5):
        kit.box("front_crenel", (-4.0 + k * 2.0, fy - 0.4, H + 1.06), (0.9, 0.8, 0.8), stone, base=True)
    for sx in (-1, 1):
        turret(kit, sx * 6.6, fy - 0.6, 0.06, 3.4, 14.0, stone, trim, cap)
        turret(kit, sx * 6.2, fy + L - 1.0, 0.06, 2.6, 11.0, stone, trim, cap)
    turret(kit, 0.0, fy + 3.0, H, 3.0, 9.0, stone, trim, cap)   # the central lantern tower
    for sx in (-1, 1):
        kit.box("band", (sx * 6.6, fy - 0.6, 6.0), (3.6, 3.6, 0.3), trim, base=True)
    # St George's Anglican cathedral to the right: plain Georgian tower
    geo = kit.mat("stgeorge", "#E3D8C2", 0.85)
    kit.box("stgeorge", (19.0, 8.0, 0.06), (7.0, 12.0, 6.5), geo, base=True)
    kit.gable("stgeorge_roof", (19.0, 8.0, 6.56), 12.4, 7.6, 2.6, M.roof, rot=(0, 0, math.pi / 2))
    kit.box("stgeorge_tower", (19.0, 1.0, 0.06), (3.2, 3.2, 12.0), geo, base=True)
    kit.prism("stgeorge_cap", [(-1.8, -1.8), (1.8, -1.8), (1.8, 1.8), (-1.8, 1.8)], 0.8, trim,
              loc=(19.0, 1.0, 12.06), top_scale=0.8)

    kit.set_walls(["#E9D9B5", "#F1E6CF", "#D9B99A", "#C9DCCF"])
    for (x, y, h) in ((-21.0, -12.0, 5.5), (-20.0, -2.0, 6.0), (-21.0, 8.0, 5.0), (21.0, -12.0, 5.5)):
        kit.roofed(x, y, 7.0, 6.0, h, roof="hip", roof_h=1.3, roof_mat=M.red)
    for (x, y) in ((-12, -12), (12, -12), (-13, 4), (12, -4), (-10, 14)):
        kit.palm(x, y, rnd.uniform(0.95, 1.1))
    wash(kit, (0, fy + 3.0, 0.06), 18.0, 10.0, energy=0.3)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-5, -8), (5, -8)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#2A9D8F", "van"), (10, 0, "#E8C547"), (21, 1, "#2B2D33")])
