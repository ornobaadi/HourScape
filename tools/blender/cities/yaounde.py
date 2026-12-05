"""Yaoundé: the Reunification Monument (1974).

Checked against Wikipedia and Ancient Origins (Reunification Monument;
5 Dec 2026), shapes and colours only: a tall concrete cone formed by two
intertwined spiral ramps winding up to meet at a terrace at the top,
symbol of the 1961 union of the French and British parts of the country;
its blocks carry reliefs; a bronze group of a family holding a torch
stands in front; it rises from a park on a hill. 1 unit = 1.2 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "yaounde",
    "national_of": "CM",
    "title": "Reunification Monument",
    "places": ["yaounde-cm"],
    "lat": 3.8890, "lon": 11.5160, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.0, 0, 11),
}


def build(kit):
    M = kit.M
    concrete = kit.mat("reunification_concrete", "#CFC8BA", 0.85)
    ramp = kit.mat("reunification_ramp", "#E2DCD0", 0.8)
    bronze = kit.mat("reunification_bronze", "#5A4733", 0.4)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("park", (0, 2, 0.05), (46, 32, 0.1), M.grass, base=True)
    kit.cyl("plaza", (0, 3.0, 0.2), 13.0, 0.2, M.plaza, 40)
    cx, cy = 0.0, 4.0
    # the cone and the two spiral ramps round it
    kit.cyl("cone", (cx, cy, 0.3 + 10.0), 8.0, 20.0, concrete, 24, r2=2.2)
    for k in range(2):   # two ramps, half a turn apart
        prev = None
        for i in range(37):
            t = i / 36
            a = k * math.pi + t * 2.6 * math.pi
            r = 9.0 - 6.2 * t
            p = (cx + r * math.cos(a), cy + r * math.sin(a), 0.6 + 19.0 * t)
            if prev:
                kit.beam("spiral_ramp", prev, p, 1.6, ramp, d=0.5)
                kit.beam("ramp_parapet", (prev[0], prev[1], prev[2] + 0.55), (p[0], p[1], p[2] + 0.55), 0.25, concrete)
            prev = p
    kit.cyl("summit_terrace", (cx, cy, 20.6), 3.2, 0.6, ramp, 20)
    kit.cyl("summit_mast", (cx, cy, 22.4), 0.12, 3.0, M.pole, 6)
    # the family holding the torch, in front
    fx, fy = 0.0, -10.0
    kit.box("group_plinth", (fx, fy, 0.4), (4.0, 2.4, 1.6), M.stone, base=True)
    for i, (dx, h) in enumerate(((-1.0, 3.4), (0.2, 3.8), (1.3, 2.4))):
        kit.cyl("figure", (fx + dx, fy, 2.0 + h / 2), 0.42, h, bronze, 8, r2=0.32)
        kit.ico("figure_head", (fx + dx, fy, 2.0 + h + 0.35), 0.32, bronze)
    kit.beam("torch_arm", (fx + 0.2, fy, 5.0), (fx + 0.5, fy, 6.6), 0.2, bronze)
    kit.cyl("torch_flame", (fx + 0.5, fy, 7.0), 0.3, 0.8, M.bulb, 8, r2=0.0)
    wash(kit, (cx, cy, 0.3), 24.0, 12.0, energy=0.4)
    kit.building_row(-25, -15, 15.0, 6, (4, 9))
    kit.building_row(15, 25, 15.0, 6, (4, 9))
    for x, y in [(-20, -12), (-16, -6), (16, -6), (20, -12), (-20, 6), (20, 6), (-12, 14), (12, 14)]:
        kit.tree(x, y, 1.0)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-10, -4), (10, -4)))
    traffic(kit, [(-14, 0, "#E5B53A", "taxi", {"roof": "#E5B53A"}), (2, 1, "#F2F0EA"), (15, 0, "#2F7A5B", "bus")])
