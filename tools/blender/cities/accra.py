"""Accra: the Black Star Gate on Black Star Square (Independence Square).

Checked against Wikipedia (Black Star Gate, Independence Arch; 5 Dec 2026),
shapes and colours only: a white concrete triumphal gate (published about
12 m high) at the head of a vast parade ground, its wide lintel carrying
the black five-pointed Star of Africa; covered grandstands along the
square, the Gulf of Guinea right behind. Gate exaggerated for the tile.
1 unit = 0.8 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "accra",
    "national_of": "GH",
    "title": "Black Star Gate",
    "places": ["accra-gh"],
    "lat": 5.5475, "lon": -0.1917, "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 90,
    "target": (2.0, 0, 11),
}


def star(kit, name, center, r_out, r_in, depth, mat):
    """A five-pointed star standing upright, facing the camera (-Y)."""
    pts = []
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5
        r = r_out if i % 2 == 0 else r_in
        pts.append((r * math.cos(a), r * math.sin(a)))
    x, y, z = center
    return kit.prism(name, pts, depth, mat, loc=(x, y + depth / 2, z), rot=(math.pi / 2, 0, 0))


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("gate_white", "#F2EFE8", 0.6)
    trim = kit.mat("gate_trim", "#D9D3C6", 0.7)
    black = kit.mat("black_star", "#16161A", 0.35)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # the parade ground and the sea behind it
    kit.box("square", (0, -4, 0), (44, 26, 0.08), kit.mat("parade", "#D8CFBF"), base=True)
    kit.box("gulf_of_guinea", (0, 18.5, 0.05), (52, 15, 0.06), kit.mat("gulf", "#3E86B0", 0.12), base=True)
    kit.box("sea_wall", (0, 10.6, 0), (52, 1.2, 0.6), M.stone, base=True)

    # the gate: two broad piers, a deep lintel, and the star on top
    gx, gy, h = 0.0, 4.0, 14.0
    for sx in (-1, 1):
        kit.box("gate_pier", (gx + sx * 7.5, gy, 0), (5.0, 4.0, h), white, base=True)
        kit.box("pier_plinth", (gx + sx * 7.5, gy, 0), (5.6, 4.6, 1.0), trim, base=True)
        for k in (-1, 1):   # shallow vertical fins on each pier
            kit.box("pier_fin", (gx + sx * 7.5 + k * 1.6, gy - 2.05, 1.0), (0.5, 0.3, h - 1.5), trim, base=True)
    kit.box("gate_lintel", (gx, gy, h), (21.0, 4.4, 4.2), white, base=True)
    kit.box("lintel_band", (gx, gy - 2.25, h + 1.3), (19.0, 0.2, 1.4), trim, base=True)
    kit.box("star_plinth", (gx, gy, h + 4.2), (5.0, 3.0, 0.8), trim, base=True)
    star(kit, "BlackStar", (gx, gy, h + 5.0 + 3.0), 3.4, 1.35, 1.0, black)
    wash(kit, (gx, gy, 0.0), 22.0, 12.0, energy=0.35)

    # covered grandstands down both sides of the square
    canopy = kit.mat("stand_canopy", "#E9E4DA", 0.6)
    for sx in (-1, 1):
        x = sx * 19.0
        for i in range(4):
            kit.box("stand_tier", (x - sx * i * 1.1, -4, 0), (1.2, 20, 0.8 + i * 0.8), M.stone, base=True)
        kit.box("stand_roof", (x - sx * 1.6, -4, 4.6), (5.0, 20.5, 0.35), canopy, base=True)
        for y in range(-13, 6, 5):
            kit.cyl("stand_post", (x + sx * 0.6, y, 2.3), 0.15, 4.6, M.pole, 6)
    # flagpoles in Ghana's red, gold and green
    flags = ["#CE1126", "#FCD116", "#006B3F"]
    for i, x in enumerate((-10, -6, -2, 2, 6, 10)):
        kit.cyl("flagpole", (x, -11.5, 4.0), 0.08, 8.0, M.pole, 6)
        kit.box("flag", (x + 0.9, -11.5, 6.8), (1.6, 0.05, 1.0), kit.mat(f"flag{i}", flags[i % 3]), base=True)
    for x in (-23, -15, 15, 23):
        kit.palm(x, -16.0, 0.8)
    for x in (-23, 23):
        kit.palm(x, 6.0, 0.85)
    lamps(kit, ((-12, -16.5), (12, -16.5), (-12, 8), (12, 8)))
    traffic(kit, [(-14, 0, "#E8C547", "taxi", {"roof": "#E8C547"}), (2, 1, "#2E5E9E", "van"), (15, 0, "#F1EFE8")])
