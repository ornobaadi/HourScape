"""Cairo: the Giza pyramids and the Great Sphinx, desert sand, camels,
palms at the edge of the Nile valley.

Proportions (Wikipedia / Supreme Council of Antiquities): Khufu base 230 m,
originally 146.6 m tall (138.5 m today); Khafre 215 m base, 136.4 m, on
higher bedrock and still capped with casing stones; Menkaure 102 m base,
65 m. Sphinx 73 m long, 20 m high, facing east.
Scale: 1 unit = 11 m (Sphinx enlarged 2x so it reads)."""
import math

CITY = {
    "id": "cairo",
    "title": "Pyramids of Giza",
    "places": ["cairo-eg", "giza-eg"],
    "lat": 29.9792,
    "lon": 31.1342,
    "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}

S = 1 / 11


def build(kit):
    M, rnd = kit.M, kit.rnd
    sand = kit.mat("giza_sand", "#E2C48E")
    lime = kit.mat("pyramid_limestone", "#D6B27A", 0.9)
    casing = kit.mat("pyramid_casing", "#EADBB9", 0.8)
    kit.set_walls(["#E2CBA2", "#D7B98C", "#EADCC0"])

    kit.diorama(52)
    kit.box("sand", (0, 0, 0), (52, 52, 0.05), sand, base=True)
    # soft dunes and low mastaba tombs give the plateau texture
    for (dx, dy, r, h) in [(-20, 16, 9, 2.2), (2, 22, 7, 1.4), (22, -2, 6, 1.2), (-3, -15, 5, 0.7)]:
        kit.lathe("dune", [(r, 0), (r * 0.6, h * 0.7), (0, h)], sand, 10, (dx, dy, 0), sy=0.6)
    for i in range(4):
        for j in range(2):
            kit.box("mastaba", (22.0 + j * 2.6 - 4, 12 + i * 2.8, 0), (2.0, 2.2, 0.9), lime, base=True)
    kit.road(-22.5, 6.0, 52)

    # Khufu (NE), Khafre (centre, on higher ground), Menkaure (SW)
    pyramid(kit, "khufu", 12.5, 11.5, 230 * S, 146.6 * S, lime, None)
    kit.box("bedrock", (-8.0, -4.0, 0), (215 * S + 1.2, 215 * S + 1.2, 0.6), lime, base=True)
    pyramid(kit, "khafre", -8.0, -4.0, 215 * S, 136.4 * S, lime, casing, z=0.6)
    pyramid(kit, "menkaure", -21.0, -18.0, 102 * S, 65 * S, lime, None)
    for i in range(3):  # queens' pyramids
        pyramid(kit, "queen", -13.5 + i * 2.6, -16.8, 2.0, 1.4, lime, None)

    sphinx(kit, 12.0, -12.0)

    for x, yy in [(20, -15), (23, -11), (22, -3), (19, 4)]:
        kit.palm(x, yy, rnd.uniform(0.85, 1.0))
    for i, (x, yy) in enumerate([(2, -14), (4.5, -15.5), (6.5, -13.8)]):
        camel(kit, x, yy, math.radians(10 + i * 25))
    for p in [(-6, -17), (8, -17), (17, 0), (-20, 4)]:
        kit.lamp(*p)
    for tx, ty in [(12.5, 11.5), (-8.0, -4.0)]:
        kit.floodlight((tx + 8, ty - 12, 0.8), (tx, ty, 6), energy=16000, cone_deg=45)
    kit.floodlight((18, -15, 0.8), (13.5, -10.5, 2), energy=5000, cone_deg=50)

    kit.vehicle(-10, -21.2, 0, "#F2F0EA", "bus")
    kit.vehicle(8, -23.8, math.pi, "#C9CED4", "car")


def pyramid(kit, name, x, y, base, h, mat, cap, z=0.0):
    half = base / 2
    pts = [(x - half, y - half), (x + half, y - half), (x + half, y + half), (x - half, y + half)]
    if cap is None:
        kit.prism(name, pts, h, mat, z=z, top_scale=0.0)
        return
    # Khafre: weathered body, smooth casing on the top fifth
    k = 0.8
    kit.prism(name, pts, h * k, mat, z=z, top_scale=1 - k)
    inner = [(x - half * (1 - k), y - half * (1 - k)), (x + half * (1 - k), y - half * (1 - k)),
             (x + half * (1 - k), y + half * (1 - k)), (x - half * (1 - k), y + half * (1 - k))]
    kit.prism(name + "_cap", inner, h * (1 - k), cap, z=z + h * k, top_scale=0.0)


def sphinx(kit, x, y):
    stone = kit.mat("sphinx", "#CFA46C", 0.9)
    e = kit.empty("Sphinx", (x, y, 0), (0, 0, math.radians(-20)))  # faces east (+X), turned to camera a bit
    s = 2.0 * S
    kit.box("plinth", (0, 0, 0), (80 * s, 22 * s, 1.0), kit.M.stone, e, base=True)
    kit.box("body", (-8 * s, 0, 1.0), (48 * s, 14 * s, 10 * s), stone, e, base=True)
    kit.box("haunch", (-28 * s, 0, 1.0), (12 * s, 15 * s, 8 * s), stone, e, base=True)
    for py in (-4 * s, 4 * s):
        kit.box("paw", (24 * s, py, 1.0), (22 * s, 4 * s, 3 * s), stone, e, base=True)
    kit.box("chest", (16 * s, 0, 1.0), (8 * s, 12 * s, 14 * s), stone, e, base=True)
    # head with nemes headdress
    kit.prism("nemes", [(-5 * s, -7 * s), (5 * s, -7 * s), (5 * s, 7 * s), (-5 * s, 7 * s)], 9 * s, stone,
              z=1.0 + 12 * s, parent=e, loc=(16 * s, 0, 0), top_scale=0.6)
    kit.box("face", (21 * s, 0, 1.0 + 15 * s), (2 * s, 5 * s, 6 * s), stone, e, base=True)


def camel(kit, x, y, yaw):
    fur = kit.mat("camel", "#B98A56", 0.9)
    e = kit.empty("camel", (x, y, 0.05), (0, 0, yaw))
    for lx in (-0.55, 0.55):
        for ly in (-0.2, 0.2):
            kit.box("leg", (lx, ly, 0), (0.14, 0.14, 1.3), fur, e, base=True)
    kit.box("body", (0, 0, 1.3), (1.6, 0.6, 0.6), fur, e, base=True)
    kit.ico("hump", (0, 0, 1.95), 0.38, fur, e, squash=0.9)
    kit.box("neck", (0.95, 0, 1.7), (0.25, 0.25, 0.9), fur, e, base=True, rot=(0, math.radians(30), 0))
    kit.box("head", (1.35, 0, 2.45), (0.5, 0.25, 0.25), fur, e, base=True)
    kit.box("blanket", (0, 0, 1.85), (0.9, 0.66, 0.12), kit.mat("camel_rug", "#B8322B", 0.8), e, base=True)
