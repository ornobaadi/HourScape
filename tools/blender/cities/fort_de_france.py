"""Fort-de-France: the Schoelcher Library.

Drawn from general knowledge of published photos, shapes and colours
only: the library (1887, Pierre-Henri Picq), first shown in Paris and
shipped to Martinique, an exuberant iron-framed building in ochre,
red and blue: a square main hall with tall arched windows, a cornice
and corner pinnacles, an entrance pavilion with a glazed arch, and a
patterned dome with a lantern, all on a terrace with railings; the
palms of La Savane park in front. 1 unit = 1 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "fort_de_france",
    "national_of": "MQ",
    "title": "Schoelcher Library",
    "places": ["fort-de-france-mq"],
    "lat": 14.6019, "lon": -61.0710, "tz_hours": -4,
    "north_deg": 0.0,
    "ortho_scale": 92,
    "target": (0.0, 3, 9),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    ochre = kit.mat("schoelcher_ochre", "#D9A24E", 0.75)
    red = kit.mat("schoelcher_red", "#A9412F", 0.7)
    blue = kit.mat("schoelcher_blue", "#3D6E9E", 0.6)
    cream = kit.mat("schoelcher_cream", "#EFE3C6", 0.7)
    dome_mat = kit.mat("schoelcher_dome", "#C65A3A", 0.55)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)

    cx, cy = 0.0, 6.0
    kit.box("terrace", (cx, cy - 1.5, 0.0), (24.0, 21.0, 1.0), cream, base=True)
    kit.box("terrace_step", (cx, cy - 12.3, 0.0), (8.0, 0.6, 0.55), cream, base=True)
    z = 1.0
    W = 15.0
    kit.box("hall", (cx, cy, z), (W, W, 9.0), ochre, base=True)
    kit.box("hall_base", (cx, cy, z), (W + 0.3, W + 0.3, 1.2), red, base=True)
    kit.box("cornice", (cx, cy, z + 9.0), (W + 0.8, W + 0.8, 0.8), red, base=True)
    kit.box("frieze", (cx, cy, z + 7.6), (W + 0.1, W + 0.1, 1.4), blue, base=True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.cyl("pinnacle", (cx + sx * W / 2, cy + sy * W / 2, z + 9.8 + 1.4), 0.5, 2.8, ochre, 8, r2=0.1)
            kit.ico("pinnacle_ball", (cx + sx * W / 2, cy + sy * W / 2, z + 12.8), 0.45, red)
    for k in range(4):   # tall arched windows: front and right side
        o = -W / 2 + 2.2 + k * (W - 4.4) / 3
        kit.opening("window", (cx + o, cy - W / 2 + 0.05, z + 1.6), 1.8, 5.4, 0.2, M.window_glow, pointed=False)
        kit.opening("window", (cx + W / 2 - 0.05, cy + o, z + 1.6), 1.8, 5.4, 0.2, M.window_glow, pointed=False,
                    rot=(0, 0, math.pi / 2))
    # the entrance pavilion with its great glazed arch
    py = cy - W / 2 - 2.0
    kit.box("pavilion", (cx, py, z), (7.0, 4.0, 11.0), ochre, base=True)
    kit.box("pavilion_cornice", (cx, py, z + 11.0), (7.6, 4.6, 0.6), red, base=True)
    kit.gable("pavilion_pediment", (cx, py, z + 11.6), 4.6, 7.6, 2.2, blue, rot=(0, 0, math.pi / 2))
    kit.opening("glazed_arch", (cx, py - 1.95, z), 4.2, 8.6, 0.2, M.window_glow, pointed=False)
    kit.arch("arch_band", (cx, py - 2.1, z + 6.5), 4.2, 0.5, 0.3, red, segs=12)
    # the dome
    kit.cyl("drum", (cx, cy + 1.0, z + 9.8 + 1.5), 4.8, 3.0, blue, 24)
    for k in range(12):
        a = 2 * math.pi * k / 12
        kit.box("drum_window", (cx + 4.8 * math.cos(a), cy + 1.0 + 4.8 * math.sin(a), z + 10.4), (0.3, 0.9, 1.8),
                M.window_glow, base=True, rot=(0, 0, a))
    kit.lathe("dome", [(5.0, 0), (5.0, 1.5), (4.4, 3.4), (3.3, 5.0), (1.8, 6.0), (0, 6.4)], dome_mat, 24,
              loc=(cx, cy + 1.0, z + 12.8))
    for k in range(12):   # patterned ribs
        a = 2 * math.pi * k / 12
        prof = [(5.05, 0.0), (5.05, 1.5), (4.45, 3.4), (3.35, 5.0), (1.85, 6.0)]
        for (r0, h0), (r1, h1) in zip(prof, prof[1:]):
            kit.beam("dome_rib", (cx + r0 * math.cos(a), cy + 1.0 + r0 * math.sin(a), z + 12.8 + h0),
                     (cx + r1 * math.cos(a), cy + 1.0 + r1 * math.sin(a), z + 12.8 + h1), 0.25, cream)
    kit.cyl("lantern", (cx, cy + 1.0, z + 19.2 + 0.9), 1.0, 1.8, cream, 12)
    kit.dome("lantern_cap", (cx, cy + 1.0, z + 21.0), 1.1, dome_mat, h=1.3, segs=12)

    # railings, La Savane's palms, the town round the park
    for sx in (-1, 1):
        for k in range(5):
            kit.box("rail_post", (sx * (4.5 + k * 1.8), cy - 11.7, 1.0), (0.12, 0.12, 0.9), M.iron, base=True)
        kit.box("rail_top", (sx * 8.1, cy - 11.7, 1.85), (7.4, 0.08, 0.08), cream, base=True)
    for (x, y) in ((-16, -14), (-8, -14), (8, -14), (16, -14), (-18, -6), (18, -6), (-12, -8), (12, -8)):
        kit.palm(x, y, rnd.uniform(1.0, 1.2), lean=0.05)
    kit.set_walls(["#F2C9B8", "#F7E08C", "#B9D7E3", "#C9E3C2"])
    for (x, y, h) in ((-21.5, 6.0, 9.0), (21.5, 6.0, 8.0), (-14.0, 21.5, 10.0), (14.0, 21.5, 9.0)):
        kit.roofed(x, y, 6.0, 7.0, h, roof="hip", roof_h=1.4, roof_mat=M.roof)
    wash(kit, (cx, cy, z), 18.0, 9.0, energy=0.22)
    lamps(kit, ((-4, -16.5), (4, -16.5), (-6, -10.5), (6, -10.5)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#C9302C"), (9, 0, "#2B2D33"), (21, 1, "#E8C547", "bus")])
