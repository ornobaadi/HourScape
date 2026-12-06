"""Port Moresby: Parliament House.

Drawn from general knowledge of published photos, shapes and colours
only: the National Parliament (1984) built in the form of a Sepik
haus tambaran (spirit house); its front is a huge triangular gable that
leans forward over the entrance, faced with a bright mosaic of
red, yellow, black and white; the long chamber behind under a sweeping
roof; a low cone-roofed hall beside; lawns, frangipani and palms.
1 unit = 2 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "port_moresby",
    "national_of": "PG",
    "title": "Parliament House",
    "places": ["port-moresby-pg"],
    "lat": -9.4318, "lon": 147.1870, "tz_hours": 10,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 4, 11),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    roof = kit.mat("haus_roof", "#5E5048", 0.75)
    wall = kit.mat("parl_wall", "#E4DCCB", 0.8)
    red = kit.mat("mosaic_red", "#B8322A", 0.7)
    yellow = kit.mat("mosaic_yellow", "#E3B23C", 0.7)
    black = kit.mat("mosaic_black", "#2A2626", 0.7)
    white = kit.mat("mosaic_white", "#EFE9DD", 0.7)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("forecourt", (0, -10.0, 0), (20.0, 14.0, 0.06), M.plaza, base=True)

    # the chamber: a long hall under a steep saddle roof rising to the front
    cy0, L = -2.0, 20.0
    kit.box("chamber", (0, cy0 + L / 2, 0.06), (18.0, L, 6.0), wall, base=True)
    verts = [(-10.5, cy0 + L, 6.0), (10.5, cy0 + L, 6.0), (0, cy0 + L, 14.0),
             (-11.5, cy0, 6.0), (11.5, cy0, 6.0), (0, cy0 - 3.0, 26.0)]
    faces = [[0, 3, 5, 2], [1, 2, 5, 4], [0, 2, 1], [3, 4, 5], [0, 1, 4, 3]]
    kit.mesh("haus_roof", verts, faces, roof)
    # the leaning gable front: bands of mosaic, a stylised face
    gy = cy0 - 0.05
    def tri_band(name, z0, z1, mat, inset):
        w0 = 11.5 * (1 - (z0 - 6.0) / 20.0) - inset
        w1 = 11.5 * (1 - (z1 - 6.0) / 20.0) - inset
        y0 = gy - 3.0 * (z0 - 6.0) / 20.0
        y1 = gy - 3.0 * (z1 - 6.0) / 20.0
        v = [(-w0, y0 - 0.1, z0), (w0, y0 - 0.1, z0), (w1, y1 - 0.1, z1), (-w1, y1 - 0.1, z1)]
        kit.mesh(name, v, [[0, 1, 2, 3]], mat)
    bands = ((6.0, 9.0, red), (9.0, 10.2, black), (10.2, 13.5, yellow), (13.5, 14.6, black), (14.6, 18.5, red),
             (18.5, 19.5, white), (19.5, 23.5, yellow))
    for k, (z0, z1, m) in enumerate(bands):
        tri_band("mosaic_band", z0, z1, m, 0.6)
    for sx in (-1, 1):   # the spirit face: two great eyes
        z = 15.8
        y = gy - 3.0 * (z - 6.0) / 20.0 - 0.25
        kit.cyl("eye", (sx * 2.6, y, z), 1.3, 0.2, white, 16, rot=(math.pi / 2, 0, 0))
        kit.cyl("pupil", (sx * 2.6, y - 0.12, z), 0.6, 0.2, black, 12, rot=(math.pi / 2, 0, 0))
    kit.box("gable_tip_post", (0, cy0 - 3.0, 26.0), (0.4, 0.4, 3.0), black, base=True)
    # the glazed entrance under the gable
    kit.box("entrance", (0, cy0 - 0.4, 0.06), (12.0, 1.2, 5.2), M.window_glow, base=True)
    for k in range(7):
        kit.box("entrance_post", (-6.0 + k * 2.0, cy0 - 1.05, 0.06), (0.3, 0.3, 5.6), black, base=True)
    # the low cone-roofed hall beside
    kit.cyl("side_hall", (18.0, 8.0, 0.06 + 2.5), 4.5, 5.0, wall, 20)
    kit.cyl("side_roof", (18.0, 8.0, 5.06 + 2.5), 5.5, 5.0, roof, 20, r2=0.6)

    for (x, y) in ((-14, -12), (-8, -14), (8, -14), (14, -12), (-18, 2), (-20, 12), (20, -4)):
        kit.palm(x, y, rnd.uniform(0.95, 1.15))
    bloom = kit.mat("frangipani", "#F6E9D6", 0.7)
    for (x, y) in ((-12, -5), (10, -5)):
        kit.tree(x, y, 0.8)
    for (x, y) in ((-5, -15.5), (5, -15.5)):
        kit.ico("frangipani", (x, y, 0.9), 1.0, bloom, squash=0.6)
    hills = kit.mat("moresby_hills", "#8C9A62", 0.95)
    for (x0, x1, h) in ((-26.0, -2.0, 9.0), (-8.0, 26.0, 11.0)):
        kit.prism("hill", [(x0, 20.5), (x1, 20.5), (x1, 25.8), (x0, 25.8)], h, hills, top_scale=0.3)
    wash(kit, (0, cy0, 0.06), 22.0, 9.0, energy=0.22)
    lamps(kit, ((-10, -16.5), (10, -16.5), (-7, -7), (7, -7)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#2B2D33"), (9, 0, "#3E78B8", "van"), (21, 1, "#E8C547")])
