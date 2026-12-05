"""Astana: the Bayterek tower (2002).

Checked against Wikipedia (Bayterek tower; 5 Dec 2026), shapes and
colours only: a 105 m white tower, a bundle of slender white steel
stems flaring out at the top like the branches of a poplar to cradle a
22 m golden glass sphere (the egg of the Samruk bird); it stands on a
round pool in the middle of the long Nurzhol Boulevard, glass towers on
both sides. 1 unit = 2.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "astana",
    "national_of": "KZ",
    "title": "Bayterek",
    "places": ["astana-kz"],
    "lat": 51.1283, "lon": 71.4305, "tz_hours": 5,
    "north_deg": 0.0,
    "ortho_scale": 104,
    "target": (2.5, 0, 19),
}


def build(kit):
    M = kit.M
    white = kit.mat("bayterek_white", "#F3F2EE", 0.5)
    gold = kit.mat("bayterek_gold", "#E2A93B", 0.2, emit_hex="#F2B84B", emit_strength=0.0)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("boulevard", (0, 0, 0), (18, 36, 0.08), M.plaza, base=True)
    for sx in (-1, 1):
        kit.box("boulevard_lawn", (sx * 6.0, 0, 0.08), (4.0, 30, 0.08), M.grass, base=True)
    kit.cyl("pool", (0, 2.0, 0.12), 6.5, 0.12, kit.mat("pool", "#5FA8C8", 0.1), 32)
    kit.cyl("pool_rim", (0, 2.0, 0.1), 7.0, 0.2, M.stone, 32)
    # the stems: twelve white struts rising, then flaring to hold the sphere
    cx, cy = 0.0, 2.0
    kit.cyl("trunk_base", (cx, cy, 1.2), 2.4, 2.4, white, 12)
    for k in range(12):
        a = 2 * math.pi * k / 12
        c, s = math.cos(a), math.sin(a)
        low = (cx + 1.6 * c, cy + 1.6 * s, 2.0)
        mid = (cx + 1.2 * c, cy + 1.2 * s, 26.0)
        top = (cx + 4.4 * c, cy + 4.4 * s, 34.5)
        kit.beam("bayterek_stem", low, mid, 0.42, white)
        kit.beam("bayterek_branch", mid, top, 0.36, white)
    kit.ico("bayterek_sphere", (cx, cy, 34.0), 4.4, gold)
    kit.cyl("bayterek_ring", (cx, cy, 31.0), 3.4, 0.4, white, 24)
    wash(kit, (cx, cy, 0.2), 40.0, 8.0, energy=0.4)
    # glass towers down both sides of the boulevard
    glass = kit.mat("astana_glass", "#7E9DB8", 0.25)
    for x, y, w, h in [(-16, 12, 6, 22), (-21, 4, 5, 14), (-16, -6, 6, 10), (16, 12, 6, 26), (21, 4, 5, 16),
                       (16, -6, 6, 11)]:
        kit.box("tower", (x, y, 0), (w, w, h), glass, base=True)
        kit.box("tower_cap", (x, y, h), (w - 0.6, w - 0.6, 0.6), M.steel, base=True)
    for y in range(-12, 15, 4):
        kit.conifer(-6.0, y, 0.6)
        kit.conifer(6.0, y, 0.6)
    lamps(kit, ((-9, -16.5), (9, -16.5), (-3, -8), (3, -8)))
    traffic(kit, [(-14, 0, "#F2F0EA"), (2, 1, "#2B2D33"), (15, 0, "#3A8D5C", "bus")])
