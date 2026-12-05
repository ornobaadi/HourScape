"""Paris: Eiffel Tower on the Champ de Mars, Haussmann blocks, the Seine.

Proportions from the published figures (toureiffel.paris key figures):
330 m with antenna, 125 m square base, platforms at 57 m, 115 m and 276 m.
Scale here: 1 unit = 5.5 m (tower 60 units), base 22.7 units."""
import math

CITY = {
    "id": "paris",
    "national_of": "FR",
    "title": "Eiffel Tower",
    "places": ["paris-fr"],
    "lat": 48.8584,
    "lon": 2.2945,
    "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 22),
}

S = 1 / 5.5
BRONZE = "#7B5E46"
# half-width of the tower's outer edge at height z (scaled): the curve of the legs
PROFILE = [(0, 62.5), (16, 52), (32, 43), (57, 34), (80, 27), (115, 20), (150, 15.5),
           (190, 11.5), (235, 8.8), (276, 7.4)]


def build(kit):
    M, rnd = kit.M, kit.rnd
    bronze = kit.mat("eiffel_bronze", BRONZE, 0.55, "#FFB860", 0.8, night=True)
    gravel = kit.mat("gravel", "#D9CBA8")
    kit.set_walls(["#EEE6D4", "#E9DEC8", "#F1EADB", "#E4D8C0", "#EDE2CC"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # Champ de Mars: sandy paths, lawns either side of the axis
    kit.box("plaza", (0, -2, 0), (34, 32, 0.06), gravel, base=True)
    for sx in (-1, 1):
        kit.box("lawn", (sx * 11.5, -9.5, 0.06), (8, 13, 0.08), M.grass, base=True)

    tower(kit, bronze)

    # the Seine along the back, with a stone quay
    kit.water(0, 23.5, 52, 5.0)
    kit.box("quay", (0, 20.6, 0), (52, 0.8, 0.5), M.stone, base=True)

    # Haussmann blocks: cream stone, zinc mansard roofs, six storeys
    zinc = kit.mat("zinc", "#6D7886", 0.5)
    y = -15.0
    while y < 17.5:
        d = min(rnd.uniform(5.5, 7.5), 18.5 - y)
        kit.roofed(-22.6, y + d / 2, 5.6, d - 0.4, rnd.uniform(6.5, 8.0), "mansard", roof_h=2.2,
                   roof_mat=zinc)
        kit.roofed(22.6, y + d / 2, 5.6, d - 0.4, rnd.uniform(6.5, 8.0), "mansard", roof_h=2.2,
                   roof_mat=zinc)
        y += d

    # plane trees in rows along the lawns
    for yy in range(-15, 6, 3):
        for x in (-17, -6.5, 6.5, 17):
            kit.tree(x, yy + 0.5, 0.75)
    for p in [(-15, -17), (15, -17), (-15, 12), (15, 12)]:
        kit.lamp(*p)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.floodlight((sx * 6, sy * 6, 0.5), (sx * 2, sy * 2, 30), energy=6000, cone_deg=40)

    for x, yaw, col in [(-14, 0, "#3A4A6A"), (-2, 0, "#E8E4DA"), (9, math.pi, "#8A2B2B"), (19, math.pi, "#2F3A33")]:
        kit.vehicle(x, -21.2 if yaw == 0 else -23.8, yaw, col)


def half_width(z_m):
    for (z0, w0), (z1, w1) in zip(PROFILE, PROFILE[1:]):
        if z0 <= z_m <= z1:
            return (w0 + (w1 - w0) * (z_m - z0) / (z1 - z0)) * S
    return PROFILE[-1][1] * S


def tower(kit, mat):
    """Four lattice legs that lean in and join above the 2nd floor, then one shaft."""
    t = 0.26
    # legs: each a square tube whose outer corner follows the profile and whose
    # width shrinks from 25 m at the ground to the size of the shaft corner.
    leg_levels = [0, 8, 16, 24, 32, 44, 57, 68, 80, 97, 115]
    leg_w = {0: 25, 8: 23.5, 16: 22, 24: 20.7, 32: 19.5, 44: 17.8, 57: 16, 68: 14.5, 80: 13, 97: 11, 115: 9}
    for sx in (-1, 1):
        for sy in (-1, 1):
            rings = []
            for z in leg_levels:
                o = half_width(z)
                w = leg_w[z] * S
                rings.append([(sx * o, sy * o), (sx * (o - w), sy * o), (sx * (o - w), sy * (o - w)),
                              (sx * o, sy * (o - w))])
            zs = [z * S for z in leg_levels]
            for i in range(4):
                for k in range(len(rings) - 1):
                    a, b = rings[k][i], rings[k + 1][i]
                    kit.beam("leg", (*a, zs[k]), (*b, zs[k + 1]), t, mat)
            # X bracing on every face of the leg
            for k in range(len(rings) - 1):
                for i in range(4):
                    a0, a1 = rings[k][i], rings[k][(i + 1) % 4]
                    b0, b1 = rings[k + 1][i], rings[k + 1][(i + 1) % 4]
                    kit.beam("brace", (*a0, zs[k]), (*b1, zs[k + 1]), t * 0.5, mat)
                    kit.beam("brace", (*a1, zs[k]), (*b0, zs[k + 1]), t * 0.5, mat)
    # the great arches between the legs, just under the first floor
    span = 2 * (half_width(8) - 25 * S * 0.8)
    for rot, pos in [((0, 0, 0), (0, -half_width(30), 3.0)), ((0, 0, math.pi / 2), (half_width(30), 0, 3.0)),
                     ((0, 0, 0), (0, half_width(30), 3.0)), ((0, 0, math.pi / 2), (-half_width(30), 0, 3.0))]:
        kit.arch("arch", pos, span, 0.35, 0.3, mat, rot=rot, segs=14)

    # first and second floor platforms (with a parapet band)
    for z_m, size, h in [(57, 2 * half_width(57) + 0.8, 0.9), (115, 2 * half_width(115) + 0.6, 0.7)]:
        z = z_m * S
        kit.box("deck", (0, 0, z - h / 2), (size, size, h), mat, base=True)
        kit.box("rail", (0, 0, z + h / 2), (size + 0.2, size + 0.2, 0.25), mat, base=True)

    # upper shaft: four corner posts and bracing from the 2nd floor to the top
    levels = [115, 132, 150, 170, 190, 212, 235, 255, 276]
    for k in range(len(levels) - 1):
        z0, z1 = levels[k] * S, levels[k + 1] * S
        w0, w1 = half_width(levels[k]), half_width(levels[k + 1])
        corners0 = [(-w0, -w0), (w0, -w0), (w0, w0), (-w0, w0)]
        corners1 = [(-w1, -w1), (w1, -w1), (w1, w1), (-w1, w1)]
        for i in range(4):
            kit.beam("post", (*corners0[i], z0), (*corners1[i], z1), t * 1.3, mat)
            j = (i + 1) % 4
            kit.beam("brace", (*corners0[i], z0), (*corners1[j], z1), t * 0.55, mat)
            kit.beam("brace", (*corners0[j], z0), (*corners1[i], z1), t * 0.55, mat)
            kit.beam("ring", (*corners1[i], z1), (*corners1[j], z1), t * 0.8, mat)
    # inner core so the shaft reads solid at widget size
    kit.prism("core", [(-0.9, -0.9), (0.9, -0.9), (0.9, 0.9), (-0.9, 0.9)], (276 - 115) * S, mat,
              z=115 * S, top_scale=0.6)

    # top: observation cabin, campanile, antenna
    top = 276 * S
    kit.box("top_deck", (0, 0, top), (2.9, 2.9, 0.5), mat, base=True)
    kit.box("cabin", (0, 0, top + 0.5), (2.2, 2.2, 1.4), kit.M.landmark_glow, base=True)
    kit.box("cabin_roof", (0, 0, top + 1.9), (2.5, 2.5, 0.3), mat, base=True)
    kit.cyl("campanile", (0, 0, top + 3.0), 0.7, 2.0, mat, segs=8, r2=0.35)
    kit.cyl("antenna", (0, 0, top + 6.5), 0.14, 5.0, kit.M.iron, segs=6)
