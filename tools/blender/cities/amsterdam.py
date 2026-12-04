"""Amsterdam: a row of gabled canal houses on the Herengracht, a humpback
bridge, houseboats and bicycles.

Proportions from memory of published figures, not verified this session.
No single monument: the canal-house row is the city's signature. Houses
are 3-5 bays wide (4-8 m), 4-5 storeys, dark brick or plaster, with step,
bell, neck and spout gables and a hoist beam at the top.
Scale: 1 unit = 1.4 m."""
import math

CITY = {
    "id": "amsterdam",
    "title": "Canal houses",
    "places": ["amsterdam-nl"],
    "lat": 52.3680,
    "lon": 4.8890,
    "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}

WALLS = ["#5E3A2F", "#7B4936", "#3F3B3C", "#8C5B45", "#EFE9DE", "#6A4032", "#4A3A34", "#E6D8BF"]


def build(kit):
    M, rnd = kit.M, kit.rnd
    kit.set_walls(WALLS)
    trim = kit.mat("white_trim", "#F4F1EA", 0.7)
    roof = kit.mat("pantile", "#3E3A3A", 0.7)
    kit.diorama(52)
    # canal along X, quays and a brick street in front
    kit.water(0, -4.0, 52, 8.0)
    for yy in (-8.3, 0.3):
        kit.box("quay", (0, yy, 0), (52, 0.6, 0.6), M.brick, base=True)
    kit.box("street", (0, -14, 0), (52, 11, 0.06), kit.mat("klinkers", "#9A6E5A"), base=True)
    kit.box("street_back", (0, 2.5, 0), (52, 4, 0.06), kit.mat("klinkers", "#9A6E5A"), base=True)

    # the row on the far bank, facing the canal (-Y)
    x = -25.5
    i = 0
    while x < 25:
        w = rnd.choice([3.4, 3.8, 4.2, 4.8, 5.6])
        w = min(w, 25.6 - x)
        if w < 2.5:
            break
        h = rnd.uniform(10.5, 14.0)
        canal_house(kit, x + w / 2, 8.5, w - 0.08, 9.0, h, ["step", "bell", "neck", "spout", "cornice"][i % 5], trim, roof)
        x += w
        i += 1
    # trees and bikes along the near quay, a humpback bridge
    for x in range(-22, 23, 6):
        kit.tree(x + 1.5, -9.6, 0.85)
    bridge(kit, 6.0, -4.0)
    for x in (-18, -12.5, -3, 12, 17):
        bike(kit, x, -10.3, rnd.uniform(-0.3, 0.3))
    for x, col in [(-14, "#2F5D3A"), (16, "#3B4A6E")]:
        houseboat(kit, x, -2.0, col)
    kit.boat(-3, -5.5, 0.05, 6.5, "#F4F1E6")
    for p in [(-20, -9.2), (-6, -9.2), (11, -9.2), (22, -9.2)]:
        kit.lamp(*p, height=4.2)
    kit.floodlight((0, -16, 0.6), (0, 8, 8), energy=6000, cone_deg=70)
    kit.vehicle(-9, -15.5, 0, "#E8E4DA", "car")
    kit.vehicle(10, -17.5, math.pi, "#2F6FC8", "tram")


def canal_house(kit, x, y, w, d, h, gable, trim, roof):
    m = kit.rnd.choice(kit.M.buildings)
    kit.box("house", (x, y, 0), (w, d, h), m, base=True)
    kit.box("plinth", (x, y - d / 2 - 0.05, 0), (w, 0.12, 1.2), kit.M.dark, base=True)
    kit.box("door", (x - w * 0.25, y - d / 2 - 0.08, 0.6), (0.9, 0.1, 1.9), trim, base=True)
    # gable profile drawn in (x, z) and extruded a little towards the canal
    gw, gh = w, min(w * 1.05, 5.0)
    if gable == "step":
        n = 3
        pts = [(-gw / 2, 0), (gw / 2, 0)]
        for k in range(n):
            xr = gw / 2 - k * gw / (2 * n + 1)
            pts += [(xr, gh * (k + 1) / (n + 1)), (xr - gw / (2 * n + 1), gh * (k + 1) / (n + 1))]
        pts += [(gw / (2 * n + 1) / 2, gh), (-gw / (2 * n + 1) / 2, gh)]
        left = [(-px, pz) for px, pz in reversed(pts[2:-2])]
        pts = pts[:-2] + pts[-2:] + left
    elif gable == "bell":
        pts = [(-gw / 2, 0), (gw / 2, 0)]
        for k in range(1, 8):
            a = math.pi * k / 8
            pts.append((math.cos(a) * gw / 2 * (0.55 + 0.45 * math.sin(a) ** 0.3), gh * math.sin(a) ** 0.7 * (0.6 + 0.4 * k / 8)))
        pts = [(-gw / 2, 0), (gw / 2, 0), (gw / 2, gh * 0.25), (gw * 0.28, gh * 0.55), (gw * 0.22, gh * 0.85),
               (0, gh), (-gw * 0.22, gh * 0.85), (-gw * 0.28, gh * 0.55), (-gw / 2, gh * 0.25)]
    elif gable == "neck":
        pts = [(-gw / 2, 0), (gw / 2, 0), (gw / 2, gh * 0.3), (gw * 0.25, gh * 0.4), (gw * 0.25, gh * 0.9),
               (0, gh), (-gw * 0.25, gh * 0.9), (-gw * 0.25, gh * 0.4), (-gw / 2, gh * 0.3)]
    elif gable == "spout":
        pts = [(-gw / 2, 0), (gw / 2, 0), (gw * 0.15, gh * 0.9), (gw * 0.15, gh), (-gw * 0.15, gh), (-gw * 0.15, gh * 0.9)]
    else:  # straight cornice with a raised centre
        pts = [(-gw / 2, 0), (gw / 2, 0), (gw / 2, gh * 0.35), (gw * 0.2, gh * 0.35), (0, gh * 0.55),
               (-gw * 0.2, gh * 0.35), (-gw / 2, gh * 0.35)]
    holder = kit.empty("gable", (x, y - d / 2 + 0.5, h), (0, 0, 0))
    kit.prism("gable", pts, 0.6, m, parent=holder, rot=(math.pi / 2, 0, 0))
    kit.box("cornice", (x, y - d / 2 - 0.12, h - 0.05), (w + 0.1, 0.3, 0.25), trim, base=True)
    kit.box("hoist_beam", (x, y - d / 2 - 0.5, h + gh * 0.72), (0.15, 1.0, 0.15), kit.M.dark, base=True)
    # pitched roof behind the gable, ridge running back from the canal
    kit.gable("roof", (x, y + 0.3, h), d - 0.6, w - 0.1, min(gh, w * 0.8), roof, rot=(0, 0, math.pi / 2))


def bridge(kit, x, y):
    brick = kit.M.brick
    kit.arch("bridge_arch", (x, y, -0.5), 5.0, 0.7, 4.6, brick, rot=(0, 0, math.pi / 2), segs=10)
    kit.prism("bridge_deck", [(x - 2.3, y - 5.0), (x + 2.3, y - 5.0), (x + 2.3, y + 5.0), (x - 2.3, y + 5.0)], 0.3, brick,
              z=2.6)
    for sx in (-1, 1):
        kit.box("bridge_rail", (x + sx * 2.2, y, 2.9), (0.25, 10, 0.7), kit.mat("rail_white", "#F4F1EA", 0.7), base=True)
        for sy in (-1, 1):
            kit.beam("bridge_ramp", (x + sx * 2.2, y + sy * 5.0, 2.9), (x + sx * 2.2, y + sy * 6.6, 0.6), 0.25, brick)


def bike(kit, x, y, yaw):
    e = kit.empty("bike", (x, y, 0.06), (0, 0, yaw))
    frame = kit.mat("bike_black", "#1E1F22", 0.5)
    for wx in (-0.55, 0.55):
        kit.cyl("wheel", (wx, 0, 0.45), 0.42, 0.06, frame, 12, e, (math.pi / 2, 0, 0))
    kit.beam("frame", (-0.55, 0, 0.45), (0.3, 0, 0.95), 0.06, frame, e)
    kit.box("bar", (0.4, 0, 0.95), (0.08, 0.5, 0.08), frame, e, base=True)
    kit.box("seat", (-0.25, 0, 0.95), (0.3, 0.15, 0.08), frame, e, base=True)


def houseboat(kit, x, y, colour):
    hull = kit.mat(f"houseboat_{colour}", colour, 0.6)
    kit.box("hb_hull", (x, y, 0), (10, 2.8, 0.8), kit.M.dark, base=True)
    kit.box("hb_cabin", (x, y, 0.8), (8.6, 2.5, 1.8), hull, base=True)
    kit.box("hb_windows", (x, y - 1.27, 1.2), (7.6, 0.06, 0.8), kit.M.window_glow, base=True)
    kit.box("hb_roof", (x, y, 2.6), (9.0, 2.8, 0.2), kit.M.dark, base=True)
    for k in range(3):
        kit.ico("plant", (x - 3 + k * 3, y, 2.95), 0.4, kit.M.leaves[k], squash=0.8)
