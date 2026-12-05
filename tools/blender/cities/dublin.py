"""Dublin: the Ha'penny Bridge over the River Liffey (1816).

Reference: Wikipedia (Ha'penny Bridge; 6 Dec 2026) and general
knowledge of published photos, shapes and colours only: a single
shallow elliptical arch of white-painted cast iron carrying a footpath
over the Liffey, lattice railings and three lamp standards arching over
the deck; stone quay walls, and a row of brick and painted Georgian
fronts along the far quay with the Merchant's Arch beside the bridge.
1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "dublin",
    "national_of": "IE",
    "title": "Ha'penny Bridge",
    "places": ["dublin-ie"],
    "lat": 53.3464, "lon": -6.2632, "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 92,
    "target": (1.0, 0, 6),
}


def build(kit):
    M = kit.M
    iron = kit.mat("bridge_iron", "#F3F2EE", 0.45)
    quay = kit.mat("quay_granite", "#A9A49A", 0.85)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # the river between two quay walls
    y0, y1 = -18.0, 0.0
    kit.box("liffey", (0, (y0 + y1) / 2, -0.05), (52, y1 - y0, 0.12), kit.mat("liffey", "#3F6E7E", 0.12), base=True)
    for y in (y0 - 0.3, y1 + 0.3):
        kit.box("quay_wall", (0, y, -0.05), (52, 0.6, 0.9), quay, base=True)
    # the far quay: road, footpath and the row of fronts
    kit.road(3.6, 5.0, 52)
    kit.box("far_footpath", (0, 7.0, 0), (52, 1.8, 0.18), M.stone, base=True)
    rnd = kit.rnd
    x = -26.0
    for col in ("#8E3B2E", "#D9C9A0", "#2F5D7C", "#A24A35", "#EDE3CF", "#5E7F4F", "#9B3F33", "#E2B44C"):
        w = rnd.uniform(5.5, 7.0)
        if x + w > 26:
            w = 26 - x
        h = rnd.uniform(11.0, 15.0)
        m = kit.building_mat(f"georgian_{col}", col)
        if abs(x + w / 2 - 0.0) < 3.6:   # the Merchant's Arch behind the bridge
            kit.box("merchants_arch", (x + w / 2, 12.0, 0), (w - 0.3, 8, h), m, base=True)
            kit.opening("merchants_arch_gate", (x + w / 2, 8.03, 0.0), 2.6, 4.2, 0.12, M.dark, pointed=False)
        else:
            kit.box("georgian", (x + w / 2, 12.0, 0), (w - 0.3, 8, h), m, base=True)
        for r in range(3):
            kit.box("georgian_windows", (x + w / 2, 7.96, 4.0 + r * 3.0), (w - 1.8, 0.12, 1.5), M.window_glow, base=True)
        kit.box("georgian_cornice", (x + w / 2, 12.0, h), (w - 0.1, 8.2, 0.5), M.stone, base=True)
        x += w
        if x >= 26:
            break
    # the bridge: a shallow elliptical arch across the river along Y
    span, rise, n = (y1 - y0) + 2.0, 2.6, 18
    pts = []
    for i in range(n + 1):
        t = i / n
        yy = y0 - 1.0 + span * t
        zz = 0.7 + rise * math.sin(math.pi * t)
        pts.append((yy, zz))
    for (ya, za), (yb, zb) in zip(pts, pts[1:]):
        kit.beam("deck", (0, ya, za), (0, yb, zb), 2.4, iron, d=0.3)
        for sx in (-1, 1):
            kit.beam("arch_rib", (sx * 1.0, ya, za - 0.7), (sx * 1.0, yb, zb - 0.7), 0.3, iron, d=0.7)
            kit.beam("rail_top", (sx * 1.15, ya, za + 1.2), (sx * 1.15, yb, zb + 1.2), 0.14, iron)
    for i, (yy, zz) in enumerate(pts):
        for sx in (-1, 1):
            kit.beam("rail_post", (sx * 1.15, yy, zz), (sx * 1.15, yy, zz + 1.25), 0.1, iron)
            if i % 2 == 0 and i < n:
                yb, zb = pts[i + 1]
                kit.beam("rail_lattice", (sx * 1.15, yy, zz + 0.1), (sx * 1.15, yb, zb + 1.15), 0.07, iron)
    # three lamp standards arching over the deck
    for i in (5, 9, 13):
        yy, zz = pts[i]
        kit.arch("lamp_arch", (0, yy, zz + 2.0), 2.3, 0.12, 0.12, iron, rot=(0, 0, 0))
        for sx in (-1, 1):
            kit.beam("lamp_post", (sx * 1.21, yy, zz + 1.2), (sx * 1.21, yy, zz + 2.05), 0.12, iron)
        kit.ico("lamp_globe", (0, yy, zz + 3.6), 0.32, M.bulb)
    lamps(kit, ((-14, -16.8), (14, -16.8), (-14, 6.4), (14, 6.4)))
    traffic(kit, [(-12, 0, "#F2C31B", "doubledecker"), (10, 1, "#2B2D33"), (18, 0, "#C9C2B0")])
