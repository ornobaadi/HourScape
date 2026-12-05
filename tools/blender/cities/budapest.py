"""Budapest: the Hungarian Parliament Building on the Danube bank, with its
ribbed central dome, neo-Gothic spires and red roofs; a yellow tram.

Proportions from memory of published figures, not verified this session:
~268 m long, the dome ~96 m tall on a sixteen-sided drum flanked by two
slender spires, a long riverfront of pointed arcades and pinnacles, and
twin towered pavilions at the ends of the two wings.
Scale: 1 unit = 5.6 m (river facade 48 units)."""
import math

from cities._common import lamps

CITY = {
    "id": "budapest",
    "national_of": "HU",
    "title": "Hungarian Parliament",
    "places": ["budapest-hu"],
    "lat": 47.5071,
    "lon": 19.0456,
    "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}

S = 1 / 5.6


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("parliament_white", "#EDE6D6", 0.75)
    shade = kit.mat("parliament_shade", "#D2C8B2", 0.8)
    red = kit.mat("parliament_roof", "#9E3B2E", 0.6)
    lead = kit.mat("parliament_dome", "#B5473A", 0.6)
    kit.diorama(52)
    kit.water(0, -16.5, 52, 19)          # the Danube in front
    kit.box("embankment", (0, -6.6, 0), (52, 1.0, 0.7), M.stone, base=True)
    kit.box("kossuth_ter", (0, 10, 0), (52, 32, 0.06), M.plaza, base=True)
    parliament(kit, 0.0, 3.0, white, shade, red, lead)
    lamps(kit, ((-20, -5.8), (-7, -5.8), (7, -5.8), (20, -5.8)), height=4.2)
    for sx in (-1, 1):
        kit.floodlight((sx * 12, -12, 0.6), (sx * 4, 3, 10), energy=16000, cone_deg=55)
    kit.floodlight((0, -14, 0.6), (0, 3, 18), energy=14000, cone_deg=35)
    kit.boat(-12, -15, 0.05, 10.0, "#F4F1E6")
    kit.boat(14, -21, 3.1, 7.0, "#F4F1E6")
    kit.vehicle(-14, 20.5, 0, "#F2C200", "tram")


def pinnacle_row(kit, x0, x1, y, z, n, mat, parent, h=1.6):
    for k in range(n + 1):
        px = x0 + k * (x1 - x0) / n
        kit.cyl("pinnacle", (px, y, z + h / 2), 0.18, h, mat, 6, parent, r2=0.03)


def parliament(kit, x, y, white, shade, red, lead):
    e = kit.empty("Parliament", (x, y, 0))
    L = 268 * S
    D = 8.0
    kit.box("plinth", (0, 0, 0), (L, D + 1.2, 1.0), shade, e, base=True)
    # long riverfront wings
    for sx in (-1, 1):
        cx = sx * L / 4
        kit.box("wing", (cx, 0, 1.0), (L / 2 - 4, D, 7.0), white, e, base=True)
        kit.gable("wing_roof", (cx, 0, 8.0), L / 2 - 4, D + 0.2, 2.6, red, e)
        for k in range(18):  # pointed windows in two storeys
            wx = cx - (L / 2 - 6) / 2 + k * (L / 2 - 6) / 17
            for z in (2.0, 5.0):
                kit.opening("win", (wx, -D / 2 + 0.2, z), 0.6, 1.9, 0.3, kit.M.window_glow, e)
            kit.box("buttress", (wx + (L / 2 - 6) / 34, -D / 2 - 0.1, 1.0), (0.3, 0.3, 7.6), shade, e, base=True)
        pinnacle_row(kit, cx - (L / 2 - 6) / 2, cx + (L / 2 - 6) / 2, -D / 2 - 0.1, 8.6, 17, white, e)
        # end pavilions with paired towers
        px = sx * (L / 2 - 2.5)
        kit.box("pavilion", (px, 0, 1.0), (5, D + 1.0, 9.0), white, e, base=True)
        kit.prism("pavilion_roof", [(px - 2.5, -D / 2 - 0.5), (px + 2.5, -D / 2 - 0.5), (px + 2.5, D / 2 + 0.5),
                                    (px - 2.5, D / 2 + 0.5)], 3.0, red, z=10.0, parent=e, top_scale=0.4)
        for ty in (-D / 2, D / 2):
            kit.box("ptower", (px + sx * 1.6, ty, 1.0), (1.4, 1.4, 12.0), white, e, base=True)
            kit.prism("ptower_spire", [(px + sx * 1.6 - 0.75, ty - 0.75), (px + sx * 1.6 + 0.75, ty - 0.75),
                                       (px + sx * 1.6 + 0.75, ty + 0.75), (px + sx * 1.6 - 0.75, ty + 0.75)], 3.6,
                      white, z=13.0, parent=e, top_scale=0.06)
    # the central block: arcaded porch, drum, ribbed dome, lantern spire
    kit.box("centre", (0, 0, 1.0), (10, D + 2.0, 10.0), white, e, base=True)
    for k in range(-3, 4):
        kit.opening("centre_arch", (k * 1.35, -D / 2 - 1.0 + 0.25, 1.0), 0.9, 3.4, 0.3, kit.M.dark, e)
    R = 5.0
    kit.cyl("drum", (0, 0.5, 11.0 + 2.5), R, 5.0, white, 16, e)
    for k in range(16):
        a = 2 * math.pi * k / 16
        kit.box("drum_rib", (math.cos(a) * R, 0.5 + math.sin(a) * R, 11.0), (0.4, 0.4, 5.6), shade, e, base=True,
                rot=(0, 0, a))
        kit.opening("drum_win", (math.cos(a + 0.2) * (R - 0.15), 0.5 + math.sin(a + 0.2) * (R - 0.15), 12.0), 0.7, 2.6,
                    0.3, kit.M.window_glow, e, rot=(0, 0, a + 0.2 + math.pi / 2))
    zd = 16.0
    prof = [(R + 0.2, zd), (R * 0.98, zd + 2.2), (R * 0.86, zd + 4.2), (R * 0.62, zd + 6.0), (R * 0.32, zd + 7.2),
            (R * 0.12, zd + 7.6)]
    kit.lathe("dome", prof, lead, 16, (0, 0.5, 0), e)
    for k in range(16):  # white ribs with crockets
        a = 2 * math.pi * k / 16
        pts = [(math.cos(a) * (r + 0.08), 0.5 + math.sin(a) * (r + 0.08), z) for r, z in prof]
        for p0, p1 in zip(pts, pts[1:]):
            kit.beam("dome_rib", p0, p1, 0.22, white, e)
    kit.cyl("lantern", (0, 0.5, zd + 8.6), 0.9, 2.2, white, 8, e)
    kit.cyl("lantern_spire", (0, 0.5, zd + 11.6), 0.7, 4.0, white, 8, e, r2=0.04)
    for sx in (-1, 1):  # the two slender towers beside the dome
        kit.cyl("flank_tower", (sx * 6.5, 0.5, 1.0 + 8.0), 0.7, 16.0, white, 8, e)
        kit.cyl("flank_spire", (sx * 6.5, 0.5, 17.0 + 2.2), 0.75, 4.4, white, 8, e, r2=0.04)
