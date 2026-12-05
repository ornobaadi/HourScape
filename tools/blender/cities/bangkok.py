"""Bangkok: Wat Arun on the Chao Phraya, long-tail boats, a tuk-tuk.

Proportions (from memory of published figures, not verified this session): central Khmer-
style prang ~70-82 m on stepped terraces with steep stairs, four satellite
prangs at the terrace corners; surfaces encrusted with white and pastel
porcelain. Scale: 1 unit = 2.4 m (central prang ~32 units)."""
import math

from cities._common import wash

CITY = {
    "id": "bangkok",
    "national_of": "TH",
    "title": "Wat Arun",
    "places": ["bangkok-th"],
    "lat": 13.7437,
    "lon": 100.4889,
    "tz_hours": 7,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    porcelain = kit.mat("wat_porcelain", "#EEE8DC", 0.6)
    accent = kit.mat("wat_accent", "#D8C39A", 0.6)
    pastel = [kit.mat("wat_pink", "#E8B9B0", 0.6), kit.mat("wat_blue", "#A9C6D8", 0.6), kit.mat("wat_green", "#B8D3A8", 0.6)]
    roof_red = kit.mat("thai_roof", "#B33A2A", 0.6)
    roof_green = kit.mat("thai_roof_green", "#2E7D54", 0.6)
    kit.set_walls(["#EFE6D2", "#E3D2B4", "#F1E7D8"])

    kit.diorama(52)
    kit.water(0, -18.0, 52, 16)  # Chao Phraya
    kit.box("embankment", (0, -9.6, 0), (52, 0.8, 0.6), M.stone, base=True)
    kit.box("temple_ground", (0, 7, 0), (52, 34, 0.06), M.plaza, base=True)

    cx, cy = 1.0, 5.0
    # stepped terraces with stairways
    for i, (half, h) in enumerate([(12.5, 1.6), (10.0, 1.6), (7.8, 1.6)]):
        z = sum(t[1] for t in [(12.5, 1.6), (10.0, 1.6), (7.8, 1.6)][:i])
        kit.box("terrace", (cx, cy, z), (2 * half, 2 * half, h), porcelain, base=True)
        kit.box("terrace_rail", (cx, cy, z + h), (2 * half + 0.2, 2 * half + 0.2, 0.3), accent, base=True)
    for k in range(4):  # steep stairs up the middle of each side
        a = k * math.pi / 2
        dx, dy = math.cos(a - math.pi / 2), math.sin(a - math.pi / 2)
        kit.beam("stair", (cx + dx * 13.5, cy + dy * 13.5, 0.2), (cx + dx * 7.5, cy + dy * 7.5, 5.0), 1.6, accent, d=0.4)
    prang(kit, cx, cy, 4.8, 1.0, porcelain, accent, pastel)
    wash(kit, (cx, cy, 0.0), 34.0, 13.0)
    for sx in (-1, 1):
        for sy in (-1, 1):
            prang(kit, cx + sx * 10.5, cy + sy * 10.5, 1.6, 0.42, porcelain, accent, pastel)

    # riverside pavilions with layered Thai roofs
    for x in (-17.0, 19.0):
        sala(kit, x, -5.5, roof_red, roof_green, accent)
    for x in (-22, -12, 12, 22):
        kit.palm(x, 20.5, 0.9)
    for x, yy in [(-22, 4), (23, 6), (-21, 13), (22, 14)]:
        kit.tree(x, yy, 0.9)
    for p in [(-10, -8.5), (12, -8.5), (-14, 18), (16, 18)]:
        kit.lamp(*p)
    for sx in (-1, 1):
        kit.floodlight((cx + sx * 9, -8, 0.6), (cx, cy, 18), energy=15000, cone_deg=45)
    for x, yy, yaw in [(-12, -14, 0.1), (8, -19, 2.9), (17, -13, 0.3)]:
        longtail(kit, x, yy, yaw)
    kit.boat(-2, -22, 0.05, 9.0, "#F2C230")


def prang(kit, x, y, z0, s, porcelain, accent, pastel):
    """Corn-cob tower: a tall stack of indented, banded rings tapering to a
    trident spike."""
    r = 6.5 * s
    prof, z = [], z0
    rings = [(1.0, 3.0), (0.92, 2.6), (0.84, 2.6), (0.76, 2.4), (0.68, 2.6), (0.62, 2.8), (0.56, 3.0),
             (0.48, 3.0), (0.40, 2.8), (0.32, 2.4), (0.24, 2.0), (0.16, 1.8)]
    for i, (f, h) in enumerate(rings):
        rr = r * f
        hh = h * s * 1.25
        kit.cyl("prang_ring", (x, y, z + hh / 2), rr, hh, porcelain if i % 3 else accent, 12, r2=rr * 0.94)
        kit.cyl("prang_band", (x, y, z + hh * 0.85), rr * 0.99, hh * 0.18, pastel[i % 3], 12)
        z += hh
    kit.cyl("prang_tip", (x, y, z + 1.2 * s), 0.5 * s, 2.4 * s, accent, 8, r2=0.15 * s)
    kit.cyl("trident", (x, y, z + 3.6 * s), 0.12 * s, 2.4 * s, kit.M.gold, 6, r2=0.02)
    if s > 0.8:  # niches with figures on the four sides of the lower tiers
        for k in range(4):
            a = k * math.pi / 2
            kit.box("niche", (x + math.cos(a) * r * 0.86, y + math.sin(a) * r * 0.86, z0 + 5.5),
                    (1.6, 1.6, 3.0), accent, base=True, rot=(0, 0, a))


def sala(kit, x, y, red, green, accent):
    e = kit.empty("sala", (x, y, 0))
    kit.box("floor", (0, 0, 0), (7, 4.5, 0.6), accent, e, base=True)
    for px in (-3.0, 3.0):
        for py in (-1.8, 1.8):
            kit.cyl("post", (px, py, 2.1), 0.2, 3.0, kit.M.marble, 8, e)
    kit.gable("roof_lower", (0, 0, 3.6), 8.4, 5.4, 1.4, green, e)
    kit.gable("roof_upper", (0, 0, 4.6), 6.4, 3.6, 2.2, red, e)
    for sx in (-1, 1):  # chofa finials
        kit.beam("chofa", (sx * 3.2, 0, 6.6), (sx * 3.7, 0, 7.6), 0.15, kit.M.gold, e)


def longtail(kit, x, y, yaw):
    e = kit.empty("longtail", (x, y, 0.02), (0, 0, yaw))
    hull = kit.mat("longtail_wood", "#7A4A2C", 0.7)
    kit.prism("hull", [(-3.5, -0.6), (2.6, -0.6), (4.0, 0), (2.6, 0.6), (-3.5, 0.6)], 0.6, hull, parent=e)
    kit.box("canopy", (-0.5, 0, 0.6), (4.0, 1.3, 0.08), kit.mat("canopy_blue", "#2E62B5", 0.6), e, base=True)
    kit.beam("prop_shaft", (-3.5, 0, 0.8), (-6.0, 0, 0.1), 0.1, kit.M.iron)
