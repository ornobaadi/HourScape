"""New Delhi: India Gate at the end of Kartavya Path, the empty canopy
behind it, lawns and canals, green-and-yellow auto-rickshaws.

Proportions (from memory of published figures, not verified this session): 42 m tall; the arch stands on a red
Bharatpur stone base and rises in buff sandstone through a cornice and
stepped attic to a shallow domed bowl. The canopy (chhatri) stands
~150 m east. Scale: 1 unit = 1.6 m."""
import math

CITY = {
    "id": "new_delhi",
    "national_of": "IN",
    "title": "India Gate",
    "places": ["new-delhi-in", "delhi-in"],
    "lat": 28.6129,
    "lon": 77.2295,
    "tz_hours": 5.5,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}

S = 1 / 1.6


def build(kit):
    M, rnd = kit.M, kit.rnd
    buff = kit.mat("buff_sandstone", "#D9B98E", 0.85)
    buff_dark = kit.mat("buff_shade", "#C09E72", 0.85)
    red = kit.mat("red_sandstone", "#A45A45", 0.85)
    kit.set_walls(["#E8DCC8", "#D9C3A5", "#EADFCB"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # hexagon plaza, lawns and the twin canals along the axis
    kit.box("plaza", (0, -2, 0), (30, 26, 0.06), M.plaza, base=True)
    for sx in (-1, 1):
        kit.water(sx * 19.5, -2, 3.0, 30)
        kit.box("canal_edge", (sx * 19.5, -2, 0), (3.6, 30.4, 0.04), M.stone, base=True)

    india_gate(kit, 0, -3.0, buff, buff_dark, red)
    canopy(kit, 0, 14.5, red, buff)

    for x in (-24, -14.5, 14.5, 24):
        for yy in range(-14, 14, 5):
            kit.tree(x, yy, 0.75)
    for p in [(-12, -16), (12, -16), (-12, 9), (12, 9)]:
        kit.lamp(*p)
    for sx in (-1, 1):
        kit.floodlight((sx * 8, -13, 0.6), (0, -3, 14), energy=13000, cone_deg=50)

    for x, lane in [(-14, 0), (-2, 1), (9, 0), (19, 1)]:
        auto(kit, x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi)
    kit.vehicle(2, -21.2, 0, "#E8E4DA", "car")


def india_gate(kit, x, y, buff, shade, red):
    e = kit.empty("IndiaGate", (x, y, 0))
    W, D = 24 * S, 9.5 * S
    for i, (w, d, h) in enumerate([(W + 4.0, D + 4.0, 0.5), (W + 2.8, D + 2.8, 0.5), (W + 1.6, D + 1.6, 0.5)]):
        kit.box("step", (0, 0, i * 0.5), (w, d, h), red, e, base=True)
    z = 1.5
    pier_w = (W - 9.1 * S) / 2
    span = 9.1 * S
    spring = 18 * S
    for sx in (-1, 1):
        px = sx * (span / 2 + pier_w / 2)
        kit.box("pier_base", (px, 0, z), (pier_w + 0.2, D + 0.2, 3.0), red, e, base=True)
        kit.box("pier", (px, 0, z + 3.0), (pier_w, D, spring - 3.0 + span / 2 + 2.0), buff, e, base=True)
        # the small cross arch through each pier
        for fx in (-1, 1):
            f = kit.empty("pier_face", (px + fx * (pier_w / 2 + 0.02), 0, z), (0, 0, fx * math.pi / 2), e)
            kit.opening("cross_arch", (0, 0.3, 0), 3.4 * S * 1.6, 9.0, 0.4, kit.M.dark, f, pointed=False)
    top = z + spring + span / 2 + 2.0
    kit.box("spandrel", (0, 0, z + spring), (span + 0.2, D, span / 2 + 2.0), buff, e, base=True)
    for fy in (-1, 1):
        f = kit.empty("face", (0, fy * (D / 2 + 0.02), z), (0, 0, 0 if fy < 0 else math.pi), e)
        kit.opening("main_arch", (0, 0.4, 0), span, spring + span / 2, 0.5, kit.M.dark, f, pointed=False)
        kit.arch("arch_ring", (0, -0.12, spring), span, 0.5, 0.3, shade, f, segs=12)
        kit.box("inscription", (0, -0.08, spring + span / 2 + 0.9), (span * 0.9, 0.1, 0.8), shade, f, base=True)
    # cornice, stepped attic and the shallow bowl on top
    kit.box("cornice", (0, 0, top), (W + 0.8, D + 0.8, 0.6), shade, e, base=True)
    kit.box("attic1", (0, 0, top + 0.6), (W - 0.4, D - 0.4, 2.4), buff, e, base=True)
    kit.box("attic1_band", (0, 0, top + 3.0), (W + 0.0, D + 0.0, 0.4), shade, e, base=True)
    kit.box("attic2", (0, 0, top + 3.4), (W - 3.2, D - 2.4, 1.8), buff, e, base=True)
    kit.box("attic3", (0, 0, top + 5.2), (W - 6.6, D - 3.6, 1.0), shade, e, base=True)
    kit.lathe("bowl", [(1.6, top + 6.2), (2.8, top + 6.9), (3.0, top + 7.4), (2.4, top + 7.5)], buff, 20, (0, 0, 0), e)


def canopy(kit, x, y, red, buff):
    e = kit.empty("Canopy", (x, y, 0))
    kit.box("plinth", (0, 0, 0), (8, 8, 1.0), red, e, base=True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.box("post", (sx * 2.6, sy * 2.6, 1.0), (1.0, 1.0, 6.0), buff, e, base=True)
    kit.box("entablature", (0, 0, 7.0), (6.8, 6.8, 1.0), buff, e, base=True)
    kit.dome("canopy_dome", (0, 0, 8.0), 2.8, buff, h=2.4, segs=16, parent=e)
    kit.cyl("canopy_finial", (0, 0, 10.8), 0.2, 0.9, red, 8, e)


def auto(kit, x, y, yaw):
    """Delhi auto-rickshaw (CNG green body, yellow canopy, three wheels)."""
    e = kit.empty("auto", (x, y, 0.06), (0, 0, yaw))
    green = kit.mat("auto_green", "#2E8B45", 0.5)
    yellow = kit.mat("auto_yellow", "#F2C230", 0.5)
    kit.box("body", (0, 0, 0.35), (2.6, 1.3, 0.8), green, e, base=True)
    kit.box("canopy", (-0.2, 0, 1.15), (2.2, 1.35, 0.9), yellow, e, base=True)
    kit.box("glass", (0.95, 0, 1.15), (0.1, 1.1, 0.6), kit.mat("glass", "#2C3A4E", 0.2), e, base=True)
    for wx, wy in [(1.0, 0), (-0.8, -0.6), (-0.8, 0.6)]:
        kit.cyl("wheel", (wx, wy, 0.3), 0.3, 0.2, kit.M.tire, 10, e, (math.pi / 2, 0, 0))
