"""Guangzhou: Canton Tower (2010, 604 m) on the Pearl River.

Checked against a Wikipedia photo (4 Dec 2026): a slender twisted lattice
hyperboloid, wider at the base, pinched into a narrow waist high up,
opening slightly again near the top, a central core, and a tall needle
spire; modern towers of Zhujiang New Town across the river. Shape built
from straight steel members joining a lower and an upper ellipse with a
twist (as the real structure is). Not to scale vertically.
1 unit = ~10 m for the tower. Rights: modern building, see PROVENANCE."""
import math

from cities._common import lamps

CITY = {
    "id": "guangzhou",
    "title": "Canton Tower",
    "places": ["guangzhou-cn"],
    "lat": 23.1066, "lon": 113.3245, "tz_hours": 8,
    "north_deg": 0.0,
    "ortho_scale": 106,
    "target": (2.5, 0, 26),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    kit.set_walls(["#DCE3EA", "#C9D3DE", "#E8E4DA", "#BFD0D8"])
    kit.diorama(52)
    kit.water(0, -15.0, 52, 18, z=0.07)  # Pearl River
    kit.box("bank", (0, 9.0, 0), (52, 32, 0.08), M.plaza, base=True)
    steel = kit.mat("canton_steel", "#E9ECEF", 0.35)
    glow = kit.mat("canton_led", "#D9DEE6", 0.4, "#FF5FA8", 3.5, night=True)
    t = kit.empty("CantonTower", (0, 6.0, 0))
    H = 44.0
    n = 24
    rb, rt, twist = (8.0, 5.6), (3.4, 2.8), math.radians(135)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        p0 = (rb[0] * math.cos(a), rb[1] * math.sin(a), 0)
        p1 = (rt[0] * math.cos(a + twist), rt[1] * math.sin(a + twist), H)
        kit.beam("column", p0, p1, 0.32, steel, t)
        pts.append((p0, p1))
    for k in range(1, 12):  # horizontal rings: glow at night
        f = k / 12
        ring = [(p0[0] + (p1[0] - p0[0]) * f, p0[1] + (p1[1] - p0[1]) * f, H * f) for p0, p1 in pts]
        for i in range(n):
            kit.beam("ring", ring[i], ring[(i + 1) % n], 0.16, glow if k % 2 else steel, t)
    kit.cyl("core", (0, 0, H / 2), 1.6, H, kit.mat("canton_core", "#B8C0C8", 0.5), 16, t)
    kit.cyl("top_deck", (0, 0, H + 0.6), 3.0, 1.2, steel, 20, t)
    kit.cyl("spire", (0, 0, H + 1.2 + 7.0), 0.45, 14.0, steel, 10, t, r2=0.08)
    kit.cyl("spire_led", (0, 0, H + 3.0), 0.6, 1.2, glow, 10, t)
    # Zhujiang New Town towers behind, river boats
    glass = kit.mat("zj_glass", "#7FA7C9", 0.2)
    for x, y, w, h in [(-18, 18, 5, 26), (-11, 21, 4.5, 20), (14, 20, 5, 30), (20, 15, 4, 18), (-22, 9, 4, 14)]:
        kit.box("tower", (x, y, 0), (w, w, h), glass, base=True)
        kit.box("tower_cap", (x, y, h), (w * 0.7, w * 0.7, 1.0), steel, base=True)
    kit.building_row(-25.5, 25.8, 24.0, 4.0, (6, 10))
    kit.boat(-14, -14, 0.1, 8.0, "#F4F1E6")
    kit.boat(12, -18, -0.2, 6.0, "#C8343A")
    for x in (-20, -12, 12, 20):
        kit.tree(x, -3.5, 0.8)
    lamps(kit, ((-16, -4.5), (-4, -4.5), (8, -4.5)), height=4.0)
