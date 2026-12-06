"""San Juan: Castillo San Felipe del Morro.

Drawn from general knowledge of published photos, shapes and colours
only: the 16th-18th-century Spanish citadel on the headland at the mouth
of San Juan Bay, its sandy-grey sloping walls rising in stepped
batteries to a prow facing the sea; round stone sentry boxes (garitas)
with domed caps on the corners; a square lighthouse on the top level;
the wide green lawn in front where people fly kites; the Atlantic all
around. 1 unit = 3 m."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "san_juan",
    "national_of": "PR",
    "title": "Castillo San Felipe del Morro",
    "places": ["san-juan-pr"],
    "lat": 18.4709, "lon": -66.1241, "tz_hours": -4,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.0, 6, 6),
}


def garita(kit, x, y, z, stone, cap):
    kit.cyl("garita", (x, y, z + 1.2), 0.8, 2.4, stone, 12)
    kit.box("garita_slit", (x, y - 0.75, z + 1.3), (0.3, 0.12, 0.7), kit.M.dark, base=True)
    kit.dome("garita_cap", (x, y, z + 2.4), 0.9, cap, h=0.9, segs=12)
    kit.cyl("garita_knob", (x, y, z + 3.4), 0.15, 0.3, cap, 8)


def build(kit):
    M, rnd = kit.M, kit.rnd
    stone = kit.mat("morro_stone", "#C9B590", 0.9)
    stone2 = kit.mat("morro_stone_dark", "#B49E78", 0.9)
    cap = kit.mat("garita_cap", "#D8C9A8", 0.85)
    sea = kit.mat("atlantic", "#2F86B8", 0.12)
    kit.diorama(52)
    kit.box("sea", (0, 19.0, 0), (52, 14.0, 0.07), sea, base=True)
    kit.box("sea_side", (20.0, 5.0, 0), (12.0, 14.0, 0.07), sea, base=True)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("path", (2.0, -10.0, 0), (2.4, 16.0, 0.06), M.plaza, base=True)

    # the stepped batteries: each a battered polygon, smaller and higher toward the back-right prow
    levels = (
        (0.0, 3.0, [(-14, -2), (8, -2), (14, 4), (14, 10), (2, 16), (-14, 10)], stone2),
        (3.0, 3.0, [(-11, 0), (6, 0), (11, 5), (11, 10), (2, 14), (-11, 9)], stone),
        (6.0, 3.0, [(-8, 2), (4, 2), (8, 6), (8, 10), (2, 12.5), (-8, 8)], stone2),
        (9.0, 2.2, [(-5, 4), (2, 4), (5, 7), (4, 10), (0, 11), (-5, 8)], stone),
    )
    for z, h, pts, mat in levels:
        kit.prism("battery", pts, h, mat, z=z, top_scale=0.97)
        cx = sum(p[0] for p in pts) / len(pts)
        cy = sum(p[1] for p in pts) / len(pts)
        kit.prism("battery_floor", [(cx + (px - cx) * 0.94, cy + (py - cy) * 0.94) for px, py in pts], 0.06,
                  kit.mat("battery_floor", "#BFAF8F", 0.95), z=z + h)
    # garitas on the salient corners
    for (x, y, z) in ((14, 4, 3.0), (14, 10, 3.0), (2, 16, 3.0), (-14, 10, 3.0), (8, 6, 9.0), (2, 12.5, 9.0)):
        garita(kit, x * 0.93, y * 0.95, z, stone, cap)
    # the lighthouse on the top level
    lx, ly, lz = -1.0, 7.0, 11.2
    kit.box("lighthouse", (lx, ly, lz), (2.4, 2.4, 6.0), kit.mat("lighthouse", "#D9CDB4", 0.8), base=True)
    kit.box("lighthouse_gallery", (lx, ly, lz + 6.0), (3.0, 3.0, 0.3), M.iron, base=True)
    kit.cyl("lantern", (lx, ly, lz + 6.3 + 0.8), 0.9, 1.6, kit.mat("lantern", "#FFF2C8", 0.3, "#FFE7A8", 8.0,
                                                                 night=True), 10)
    kit.dome("lantern_cap", (lx, ly, lz + 7.9), 1.0, M.iron, h=0.8, segs=10)
    for k in range(3):   # embrasures facing the sea
        kit.box("cannon", (9.0 + k * 1.4, 6.0 + k * 1.2, 6.6), (1.4, 0.35, 0.35), M.iron, base=True,
                rot=(0, 0, math.radians(30)))
    kit.box("flagpole", (-6.0, 6.0, 9.0), (0.15, 0.15, 5.0), M.pole, base=True)
    kit.box("flag", (-5.2, 6.0, 12.8), (1.6, 0.06, 1.0), kit.mat("pr_flag", "#C8302F", 0.7), base=True)

    # the lawn: kites, a few palms, old San Juan's houses at the left edge
    for (x, y, z, col) in ((-8, -8, 11, "#E84A3A"), (6, -4, 14, "#F2C230"), (12, -10, 9, "#3E78B8")):
        m = kit.mat(f"kite_{col}", col, 0.6)
        kit.box("kite", (x, y, z), (1.2, 0.08, 1.2), m, rot=(0, 0.2, math.pi / 4))
        kit.beam("kite_string", (x, y, z - 0.8), (x - 1.5, y - 2.0, 0.1), 0.03, M.iron)
    kit.set_walls(["#F2C9B8", "#B9D7E3", "#F2D27A", "#C9E3C2", "#E7A9A0"])
    for (x, y, h) in ((-22.0, -12.0, 6.0), (-22.0, -5.0, 7.0), (-22.0, 2.0, 7.0), (-21.5, 8.5, 6.0)):
        kit.roofed(x, y, 5.5, 6.0, h, roof="hip", roof_h=0.6, roof_mat=M.stone)
    for (x, y) in ((-15, -14), (-9, -14), (15, -14), (21, -13)):
        kit.palm(x, y, rnd.uniform(0.9, 1.05))
    lamps(kit, ((-4, -16.5), (8, -16.5), (0, -6), (5, -6)))
    for ang in (-120, -70, -25):
        a = math.radians(ang)
        kit.floodlight((1 + math.cos(a) * 24, 7 + math.sin(a) * 24, 3.0), (1, 7, 5), energy=2400 * (24 / 14) ** 2,
                       cone_deg=45)
    traffic(kit, [(-15, 0, "#F2F0EA"), (-2, 1, "#2B2D33"), (11, 0, "#3E78B8", "van")])
