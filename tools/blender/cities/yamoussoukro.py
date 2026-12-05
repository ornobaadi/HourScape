"""Yamoussoukro: the Basilica of Our Lady of Peace (1989).

Checked against Wikipedia (Basilica of Our Lady of Peace of
Yamoussoukro; 5 Dec 2026), shapes and colours only: a vast church in
cream marble under a great pale grey-blue dome with a lantern and gilt
cross; the dome rises over a ring of tall columns and the church is
embraced by two sweeping colonnades of Doric columns enclosing a huge
plaza; palm gardens round it. 1 unit = 4 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "yamoussoukro",
    "national_of": "CI",
    "title": "Basilica of Our Lady of Peace",
    "places": ["yamoussoukro-ci"],
    "lat": 6.8114, "lon": -5.2969, "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 13),
}


def build(kit):
    M = kit.M
    cream = kit.mat("peace_cream", "#EFE8DA", 0.7)
    dome_mat = kit.mat("peace_dome", "#A9B8C4", 0.45)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plaza", (0, -4, 0), (40, 24, 0.08), M.plaza, base=True)
    cx, cy = 0.0, 6.0
    # the round base and the ring of columns under the dome
    kit.cyl("peace_base", (cx, cy, 1.5), 10.0, 3.0, cream, 32)
    for k in range(20):
        a = 2 * math.pi * k / 20
        kit.cyl("peace_column", (cx + 8.4 * math.cos(a), cy + 8.4 * math.sin(a), 3.0 + 3.0), 0.45, 6.0, cream, 8)
    kit.cyl("peace_drum", (cx, cy, 3.0 + 3.0), 7.4, 6.0, kit.mat("peace_glass", "#6F8AA6", 0.3), 24)
    kit.cyl("peace_ring", (cx, cy, 9.25), 9.0, 0.5, cream, 32)
    kit.dome("peace_dome", (cx, cy, 9.5), 7.8, dome_mat, h=10.5)
    kit.cyl("peace_lantern", (cx, cy, 21.0), 1.3, 2.4, cream, 12)
    kit.dome("lantern_cap", (cx, cy, 22.2), 1.3, dome_mat, h=1.4)
    kit.cyl("peace_cross", (cx, cy, 24.6), 0.12, 2.0, M.gold, 6)
    kit.box("cross_bar", (cx, cy, 24.9), (1.1, 0.12, 0.12), M.gold, base=True)
    # the two colonnades sweeping forward round the plaza
    for side in (-1, 1):
        for k in range(10):
            a = math.radians(200 + k * 12) if side < 0 else math.radians(-20 - k * 12)
            x, y = cx + 15.0 * math.cos(a), cy - 2.0 + 15.0 * math.sin(a) * 0.9
            kit.cyl("colonnade_column", (x, y, 2.4), 0.4, 4.8, cream, 8)
    for side in (-1, 1):   # the colonnades' entablature, as straight segments
        prev = None
        for k in range(11):
            a = math.radians(200 + k * 12) if side < 0 else math.radians(-20 - k * 12)
            p = (cx + 15.0 * math.cos(a), cy - 2.0 + 15.0 * math.sin(a) * 0.9, 5.1)
            if prev:
                kit.beam("colonnade_beam", prev, p, 1.1, cream, d=0.6)
            prev = p
    wash(kit, (cx, cy, 0), 26.0, 16.0, energy=0.4)
    for x, y in [(-22, -14), (-22, -6), (-22, 2), (22, -14), (22, -6), (22, 2), (-20, 12), (20, 12)]:
        kit.palm(x, y, 0.85)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-8, -9), (8, -9)))
    traffic(kit, [(-14, 0, "#E8862E", "taxi", {"roof": "#E8862E"}), (2, 1, "#F2F0EA"), (15, 0, "#2F7A5B", "van")])
