"""Macau: the Ruins of St. Paul's.

Drawn from general knowledge of published photos, shapes and colours
only: the free-standing granite facade of the 17th-century Church of
Mother of God, all that survived the 1835 fire, in five tiers narrowing
upward to a triangular pediment, columns between the openings, its doors
and windows open to the sky; it stands at the top of a broad flight of
68 stone steps, with pastel colonial houses and banyan trees on either
side. 1 unit = 1.2 m."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "macau",
    "national_of": "MO",
    "title": "Ruins of St. Paul's",
    "places": ["macau-mo"],
    "lat": 22.1974, "lon": 113.5409, "tz_hours": 8,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 3, 11),
}

T = 1.3   # facade thickness


def tier(kit, y, z0, w, h, n, ow, oh, stone, col):
    """One tier of the facade with n real openings (sky shows through)."""
    sill = 0.6
    pier = (w - n * ow) / (n + 1)
    x = -w / 2
    for k in range(n + 1):
        kit.box("pier", (x + pier / 2, y, z0), (pier, T, h), stone, base=True)
        # a column on the face of each pier
        kit.cyl("column", (x + pier / 2, y - T / 2 - 0.2, z0 + h / 2), 0.32, h - 0.4, col, 10)
        x += pier + ow
    for k in range(n):
        ox = -w / 2 + pier * (k + 1) + ow * k + ow / 2
        kit.box("sill", (ox, y, z0), (ow, T, sill), stone, base=True)
        kit.box("lintel", (ox, y, z0 + sill + oh), (ow, T, h - sill - oh), stone, base=True)
    kit.box("cornice", (0, y - 0.15, z0 + h), (w + 0.6, T + 0.6, 0.45), stone, base=True)


def build(kit):
    M, rnd = kit.M, kit.rnd
    stone = kit.mat("st_pauls_granite", "#A39785", 0.85)
    col = kit.mat("st_pauls_column", "#B4A895", 0.8)
    steps_mat = kit.mat("st_pauls_steps", "#BDB3A3", 0.9)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("calcada", (0, -15.0, 0), (30.0, 6.0, 0.08), kit.mat("calcada", "#E6E0D4", 0.9), base=True)

    # the stair: three flights up to the terrace at z = 6
    top = 6.0
    for k in range(12):
        z = (k + 1) * top / 12
        kit.box("step", (0, -11.5 + k * 1.0, 0.0), (18.0 - (k // 4) * 1.0, 1.0, z), steps_mat, base=True)
    kit.box("terrace", (0, 6.0, 0.0), (24.0, 12.0, top), steps_mat, base=True)
    for sx in (-1, 1):
        kit.box("stair_wall", (sx * 9.4, -6.0, 0.0), (0.8, 11.0, top + 0.6), stone, base=True)

    # the facade, tiers narrowing upwards, then the pediment
    fy = 1.6
    z, tops = top, []
    for (w, h, n, ow, oh) in ((19.0, 6.0, 3, 2.6, 4.6), (19.0, 4.6, 3, 2.0, 3.0), (15.0, 3.8, 3, 1.6, 2.4),
                              (11.0, 3.2, 1, 2.0, 2.2)):
        tier(kit, fy, z, w, h, n, ow, oh, stone, col)
        z += h + 0.45
        tops.append(z)
    holder = kit.empty("pediment_holder", (0, fy + T / 2, z), parent=None)
    kit.prism("pediment", [(-5.5, 0), (5.5, 0), (0, 3.8)], T, stone, parent=holder, rot=(math.pi / 2, 0, 0))
    kit.cyl("cross", (0, fy, z + 4.4), 0.12, 1.4, stone, 6)
    kit.box("cross_bar", (0, fy, z + 4.4), (0.9, 0.2, 0.2), stone)
    for sx in (-1, 1):   # obelisks on the shoulders
        kit.cyl("obelisk", (sx * 6.5, fy, tops[2] + 1.4), 0.4, 2.8, stone, 4, r2=0.05)
        kit.cyl("obelisk", (sx * 8.5, fy, tops[1] + 1.3), 0.4, 2.6, stone, 4, r2=0.05)
    # foundations of the lost nave behind
    kit.box("nave_footing", (0, 8.0, top), (17.0, 9.0, 0.6), stone, base=True)

    # pastel colonial houses and banyans either side
    kit.set_walls(["#F2D27A", "#E9B7A8", "#B9D7C7", "#F3E7C6", "#E7C08A"])
    for (x, y, w, d, h) in ((-19.0, -12.0, 7, 6, 6.0), (19.0, -12.0, 7, 6, 6.0), (-19.0, -3.0, 7, 7, 9.0),
                            (19.0, -3.0, 7, 7, 9.0), (-19.0, 7.0, 7, 7, 13.0), (19.0, 7.0, 7, 7, 12.0),
                            (-13.0, 20.0, 10, 6, 15.0), (2.0, 20.5, 10, 5, 14.0), (16.0, 20.0, 9, 6, 16.0)):
        kit.roofed(x, y, w, d, h, roof="hip", roof_h=1.4, roof_mat=M.terracotta)
        for k in range(int(w / 2.2)):
            kit.box("shutter", (x - w / 2 + 1.1 + k * 2.2, y - d / 2 - 0.03, h * 0.6), (1.0, 0.08, 1.6),
                    M.window_glow, base=True)
    for (x, y) in ((-12, -13), (12, -13), (-13, -7), (13, -7)):
        kit.tree(x, y, rnd.uniform(1.0, 1.2))
    lamps(kit, ((-10, -16.5), (10, -16.5), (-11, -3), (11, -3)))
    for sx in (-1, 1):   # the facade glows gold at night
        kit.floodlight((sx * 7.0, -13.0, 1.0), (0, fy, 14.0), energy=4000, cone_deg=50)
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#2B2D33"), (9, 0, "#E8C547", "bus"), (21, 1, "#C9302C")])
