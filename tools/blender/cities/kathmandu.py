"""Kathmandu: Boudhanath Stupa, its ring of monasteries and houses, prayer
flags radiating from the spire.

Proportions (from memory of published figures, not verified this session): one of the largest stupas in the world,
~36 m tall, the white dome (anda) on three stepped mandala terraces; a
gilded cube (harmika) painted with the Buddha's eyes on each side, then a
thirteen-step gilded spire and canopy. Scale: 1 unit = 2 m, plan reduced
to fit the tile."""
import math

CITY = {
    "id": "kathmandu",
    "national_of": "NP",
    "title": "Boudhanath Stupa",
    "places": ["kathmandu-np"],
    "lat": 27.7215,
    "lon": 85.3620,
    "tz_hours": 5.75,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}

FLAGS = ["#2E62B5", "#F4F1EA", "#C2362B", "#2F8C5A", "#E5B92E"]


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("stupa_white", "#F4F1EA", 0.75)
    terrace = kit.mat("stupa_terrace", "#E6E0D2", 0.8)
    gold = M.gold
    kit.set_walls(["#B8643F", "#D9B48C", "#C97D52", "#E6D3B2", "#9E5338"])

    kit.diorama(52)
    kit.box("plaza", (0, 0, 0), (52, 52, 0.06), kit.mat("brick_paving", "#B07A5A"), base=True)
    cx, cy = 1.0, 1.0
    # three stepped terraces with indented corners (mandala plan)
    z = 0.0
    for half, h in [(13.0, 1.4), (11.2, 1.4), (9.6, 1.3)]:
        pts = []
        for k in range(4):
            a = k * math.pi / 2
            for (u, v) in [(half, -half * 0.55), (half, half * 0.55), (half * 0.8, half * 0.75), (half * 0.55, half)]:
                ca, sa = math.cos(a), math.sin(a)
                pts.append((cx + u * ca - v * sa, cy + u * sa + v * ca))
        kit.prism("terrace", pts, h, terrace, z=z)
        z += h
    # dome (anda)
    r = 8.6
    prof = [(r, z), (r * 0.99, z + 1.5), (r * 0.9, z + 3.6), (r * 0.72, z + 5.6), (r * 0.45, z + 7.0), (r * 0.2, z + 7.5),
            (0, z + 7.6)]
    kit.lathe("anda", prof, white, 32, (cx, cy, 0))
    kit.lathe("saffron_arcs", [(r * 0.985, z + 1.7), (r * 0.975, z + 2.1)], kit.mat("saffron", "#E39A2B", 0.7), 32,
              (cx, cy, 0), caps=False)
    # harmika with the eyes on all four faces
    hz = z + 7.2
    kit.box("harmika", (cx, cy, hz), (4.0, 4.0, 2.8), gold, base=True)
    eye = kit.mat("eye_dark", "#1E2A44", 0.5)
    for k in range(4):
        face = kit.empty("eyes", (cx, cy, hz), (0, 0, k * math.pi / 2))
        for sx in (-1, 1):
            kit.box("eye", (sx * 0.85, -2.03, 1.25), (0.95, 0.08, 0.38), white, face, base=True)
            kit.box("pupil", (sx * 0.85, -2.08, 1.3), (0.35, 0.06, 0.3), eye, face, base=True)
            kit.box("brow", (sx * 0.85, -2.05, 1.9), (1.0, 0.06, 0.14), eye, face, base=True)
        kit.box("nose", (0, -2.06, 0.55), (0.22, 0.06, 0.6), eye, face, base=True)
    # thirteen-step gilded spire and canopy
    sz = hz + 2.8
    for i in range(13):
        s = 1.75 - i * 0.11
        kit.box("spire_step", (cx, cy, sz + i * 0.48), (s * 2, s * 2, 0.48), gold, base=True)
    top = sz + 13 * 0.48
    kit.cyl("canopy", (cx, cy, top + 0.3), 1.2, 0.6, gold, 12, r2=0.6)
    kit.cyl("pinnacle", (cx, cy, top + 1.6), 0.25, 2.0, gold, 8, r2=0.05)

    # prayer flag lines from the spire down to the ring of buildings
    for k in range(8):
        a = 2 * math.pi * k / 8 + 0.2
        end = (cx + math.cos(a) * 17.5, cy + math.sin(a) * 17.5, 7.0)
        start = (cx, cy, top + 0.8)
        n = 9
        for i in range(1, n):
            u = i / n
            p = tuple(s + (e - s) * u for s, e in zip(start, end))
            p = (p[0], p[1], p[2] - math.sin(math.pi * u) * 1.2)
            kit.box("flag", p, (0.45, 0.06, 0.45), kit.mat(f"flag{i % 5}", FLAGS[i % 5], 0.8), base=False,
                    rot=(0, 0, a + math.pi / 2))
    # ring of monasteries and houses around the circular square
    for k in range(18):
        a = 2 * math.pi * k / 18
        if -0.9 < math.sin(a) < -0.4 and math.cos(a) > 0:   # leave the gate open towards the camera
            continue
        rr = 19.5
        bx, by = cx + math.cos(a) * rr, cy + math.sin(a) * rr
        if abs(bx) > 23 or abs(by) > 23:
            continue
        h = rnd.uniform(3.5, 6.0)   # kept low so the stupa reads
        kit.roofed(bx, by, 5.0, 4.6, h, "hip", roof_h=1.2, roof_mat=kit.M.terracotta, rot_z=a)
    for p in [(-12, -14), (14, -12), (-14, 14), (15, 14)]:
        kit.lamp(*p, height=4.0)
    for sx in (-1, 1):
        kit.floodlight((cx + sx * 10, cy - 13, 0.6), (cx, cy, 10), energy=12000, cone_deg=60)
    for x, yy in [(22, -20), (-22, -20), (20, 22)]:
        kit.tree(x, yy, 0.9)
