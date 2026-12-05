"""Algiers: Maqam Echahid, the Martyrs' Memorial (1982).

Checked against Wikipedia (Maqam Echahid; 5 Dec 2026), shapes and
colours only: three tall concrete palm fronds, 92 m, rising from a broad
terrace, leaning together to meet at about a third of their height and
then parting again to their tips; an eternal flame burns under the join,
a bronze soldier stands at the foot of each frond; the memorial looks
out over the bay of Algiers from its hill. 1 unit = 2.2 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "algiers",
    "national_of": "DZ",
    "title": "Maqam Echahid",
    "places": ["algiers-dz"],
    "lat": 36.7456, "lon": 3.0700, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 104,
    "target": (2.5, 0, 19),
}


def frond(kit, a, cx, cy, concrete, rib):
    """One frond: from its foot out on the terrace, in to the join, then out and up to its tip."""
    foot = (cx + 6.5 * math.cos(a), cy + 6.5 * math.sin(a), 1.6)
    join = (cx + 1.4 * math.cos(a), cy + 1.4 * math.sin(a), 13.0)
    mid = (cx + 3.2 * math.cos(a), cy + 3.2 * math.sin(a), 28.0)
    tip = (cx + 5.4 * math.cos(a), cy + 5.4 * math.sin(a), 41.5)
    kit.beam("frond_low", foot, join, 2.6, concrete)
    kit.beam("frond_mid", join, mid, 2.2, concrete)
    kit.beam("frond_top", mid, tip, 1.5, concrete)
    # the fine rib down the outer face
    o = 1.15
    kit.beam("frond_rib", (join[0] + o * math.cos(a), join[1] + o * math.sin(a), join[2]),
             (mid[0] + o * math.cos(a), mid[1] + o * math.sin(a), mid[2]), 0.35, rib)
    return foot


def build(kit):
    M, rnd = kit.M, kit.rnd
    concrete = kit.mat("maqam_concrete", "#E4DED2", 0.75)
    rib = kit.mat("maqam_rib", "#CFC7B8", 0.8)
    bronze = kit.mat("maqam_bronze", "#4D3B2A", 0.4)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("bay_of_algiers", (0, 19.0, 0.05), (52, 14, 0.06), kit.mat("bay", "#3E86B0", 0.12), base=True)
    # the hill and the terrace
    kit.box("hill", (0, 0, 0), (44, 26, 1.0), kit.mat("hill_green", "#7F9A5C"), base=True)
    kit.cyl("terrace", (0, 2.0, 1.3), 13.0, 0.6, kit.mat("terrace", "#E8E2D6"), 48)
    for i in range(5):
        kit.box("stairs", (0, -15.0 + i * 0.5, i * 0.32), (12.0, 0.55, 0.32), M.stone, base=True)
    kit.box("esplanade", (0, -8.5, 1.0), (12.0, 10.0, 0.1), M.plaza, base=True)

    cx, cy = 0.0, 2.0
    feet = [frond(kit, math.pi / 2 + k * 2 * math.pi / 3, cx, cy, concrete, rib) for k in range(3)]
    kit.cyl("flame_base", (cx, cy, 2.0), 1.1, 0.8, M.stone, 12)
    kit.cyl("eternal_flame", (cx, cy, 3.0), 0.55, 1.4, M.bulb, 8, r2=0.0)
    for fx, fy, _ in feet:   # a soldier at the foot of each frond
        sx, sy = fx + (cx - fx) * 0.25, fy + (cy - fy) * 0.25
        kit.box("soldier_plinth", (sx, sy, 1.6), (1.8, 1.8, 1.4), M.stone, base=True)
        kit.cyl("soldier", (sx, sy, 4.0), 0.45, 2.0, bronze, 8, r2=0.35)
        kit.ico("soldier_head", (sx, sy, 5.25), 0.33, bronze)
    wash(kit, (cx, cy, 1.6), 44.0, 9.0, energy=0.35)

    # white Algiers down the slope by the bay
    kit.building_row(-25, -12, 9.0, 4, (3, 6))
    kit.building_row(12, 25, 9.0, 4, (3, 6))
    for x, y in [(-20, -6), (-16, -12), (20, -6), (16, -12), (-21, 2), (21, 2)]:
        kit.palm(x, y, 0.8)
    lamps(kit, ((-7, -16.5), (7, -16.5), (-6, -4.5), (6, -4.5)))
    traffic(kit, [(-14, 0, "#F2F0EA"), (2, 1, "#E5B53A", "taxi", {"roof": "#E5B53A"}), (15, 0, "#2B5D8C", "bus")])
