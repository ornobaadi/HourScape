"""Shanghai: the Oriental Pearl Tower on the Lujiazui bank of the Huangpu,
Pudong towers behind.

Proportions (from memory of published figures, not verified this session): 468 m. Three columns on three slanted legs; a
50 m sphere low down (~90 m), a 45 m sphere at ~263 m, small spheres on
the columns between, the "space module" sphere at ~350 m, then the mast.
Scale: 1 unit = 7.4 m (~63 units); spheres enlarged 1.25x so they read.
The backdrop towers are generic, not portraits of specific buildings."""
import math

CITY = {
    "id": "shanghai",
    "title": "Oriental Pearl Tower",
    "places": ["shanghai-cn"],
    "lat": 31.2397,
    "lon": 121.4998,
    "tz_hours": 8,
    "north_deg": 0.0,
    "ortho_scale": 104,
    "target": (2.0, 0, 24),
}

S = 1 / 7.4


def build(kit):
    M, rnd = kit.M, kit.rnd
    pearl = kit.mat("pearl_pink", "#C9507E", 0.25, "#FF7FB0", 1.6, night=True)
    column = kit.mat("pearl_column", "#E6E3DC", 0.6)
    kit.set_walls(["#B9C8D6", "#A6B8C9", "#C9D3DC", "#8FA3B8", "#D6DCE2"])

    kit.diorama(52)
    kit.water(0, -18.5, 52, 15)          # the Huangpu
    kit.box("bund_wall", (0, -10.7, 0), (52, 0.8, 0.7), M.stone, base=True)
    kit.box("ground", (0, 7, 0), (52, 34, 0.06), M.plaza, base=True)
    kit.road(-7.6, 4.0, 52)

    pearl_tower(kit, -1.0, 4.0, pearl, column)

    # Pudong backdrop: tall glass towers, one twisting, one with a cut-out top
    glass = kit.building_mat("pudong_glass", "#9FB3C6", pitch=0.9, floor=1.1)
    twist_tower(kit, 14.0, 15.0, glass)
    kit.prism("tower_b", [(19.5, 3.5), (24.0, 3.5), (24.0, 8.0), (19.5, 8.0)], 34, glass, top_scale=0.7)
    kit.box("tower_b_top", (21.75, 5.75, 34), (2.8, 2.8, 1.2), M.steel, base=True)
    for k, h in enumerate([30, 26, 22]):  # stepped pagoda-like tower
        kit.box("tower_c", (-14.0, 16.0, k * 9.5), (6 - k * 1.2, 6 - k * 1.2, 9.5), glass, base=True)
    kit.cyl("tower_c_spire", (-14.0, 16.0, 30.5), 0.5, 4, M.steel, 6, r2=0.05)
    for x, yy, w, h in [(-22, 4, 5, 16), (-21, 12, 5, 20), (-5, 21, 6, 18), (6, 22, 5, 14), (22, 14, 5, 22)]:
        kit.building(x, yy, w, w, h, rooftop_tank=0, stair_room=0)
    for x in (-24, -18, -12, 8, 14, 20, 24):
        kit.tree(x, -9.2, 0.75)
    for p in [(-16, -9.6), (10, -9.6), (-8, 12), (8, 12)]:
        kit.lamp(*p)
    kit.floodlight((8, -5, 0.6), (-1, 4, 30), energy=12000, cone_deg=30)
    kit.vehicle(-10, -6.7, 0, "#3B4A5E", "car")
    kit.vehicle(8, -8.5, math.pi, "#E8E4DA", "taxi", top="#2E6FD0")
    kit.boat(-10, -19, 0.1, 8.0, "#F4F1E6")
    kit.boat(12, -22, -0.2, 6.0, "#C9A35A")


def pearl_tower(kit, x, y, pearl, column):
    R = 1.25
    # three slanted legs and three vertical columns
    for k in range(3):
        a = math.radians(90 + 120 * k)
        cx, cy = x + math.cos(a) * 2.2, y + math.sin(a) * 2.2
        fx, fy = x + math.cos(a) * 7.5, y + math.sin(a) * 7.5
        kit.beam("leg", (fx, fy, 0), (x + math.cos(a) * 1.4, y + math.sin(a) * 1.4, 95 * S), 1.0, column)
        kit.cyl("column", (cx, cy, 263 * S / 2), 1.0, 263 * S, column, 10)
    zl, zu, zs = 90 * S, 263 * S, 350 * S
    sphere(kit, x, y, zl, 25 * S * R, pearl)
    for z in (140 * S, 175 * S, 210 * S):  # small pearls up the columns
        for k in range(3):
            a = math.radians(90 + 120 * k)
            sphere(kit, x + math.cos(a) * 2.2, y + math.sin(a) * 2.2, z, 1.0, pearl, segs=10)
    sphere(kit, x, y, zu, 22.5 * S * R, pearl)
    kit.cyl("upper_shaft", (x, y, (zu + zs) / 2), 1.1, zs - zu, column, 10)
    sphere(kit, x, y, zs, 7 * S * R * 1.4, pearl, segs=12)
    kit.cyl("mast", (x, y, zs + (468 - 350) * S / 2), 0.5, (468 - 350) * S, column, 8, r2=0.12)
    kit.ico("beacon", (x, y, 468 * S + 0.2), 0.2, kit.M.bulb)


def sphere(kit, x, y, z, r, mat, segs=20):
    prof = [(0, z - r)] + [(math.cos(math.radians(a)) * r, z + math.sin(math.radians(a)) * r)
                           for a in range(-75, 90, 15)] + [(0, z + r)]
    kit.lathe("pearl", prof, mat, segs, (x, y, 0))


def twist_tower(kit, x, y, mat):
    """Generic twisting supertall: stacked rounded-triangle floors rotating."""
    levels = 16
    for i in range(levels):
        a = math.radians(i * 7)
        r = 4.2 * (1 - 0.45 * i / levels)
        pts = []
        for k in range(9):
            t = a + 2 * math.pi * k / 9
            rr = r * (1.0 if k % 3 else 0.82)
            pts.append((x + math.cos(t) * rr, y + math.sin(t) * rr))
        kit.prism("twist", pts, 2.6, mat, z=i * 2.6, top_scale=0.985)
    kit.cyl("twist_crown", (x, y, levels * 2.6 + 1.2), 2.2, 2.4, kit.M.steel, 9, r2=1.6)
