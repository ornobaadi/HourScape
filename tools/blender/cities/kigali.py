"""Kigali: the Kigali Convention Centre (2016).

Reference: Wikipedia (Kigali Convention Centre; 6 Dec 2026) and general
knowledge of published photos, shapes and colours only: a tall
beehive-shaped dome inspired by the roof of the traditional King's
Palace, wrapped in spiralling bands of glass and pale panels that light
up in colours at night; the curved glass hotel block beside it and
landscaped lawns on a green hill. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "kigali",
    "national_of": "RW",
    "title": "Kigali Convention Centre",
    "places": ["kigali-rw"],
    "lat": -1.9536, "lon": 30.0928, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (1.0, 0, 11),
}


def build(kit):
    M = kit.M
    panel = kit.mat("dome_panel", "#E9E6DF", 0.5)
    glass = kit.mat("dome_glass", "#3E5A72", 0.2, "#7FB8FF", 2.5, night=True)
    band = kit.mat("dome_band", "#D6D2C8", 0.5, "#FFB04A", 3.0, night=True)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("forecourt", (0, -10, 0.0), (34, 12, 0.06), M.plaza, base=True)

    # the dome: a beehive of alternating glass and panel tiers
    cx, cy = -4.0, 6.0
    kit.cyl("dome_podium", (cx, cy, 1.0), 13.0, 2.0, panel, 40)
    tiers = 9
    R, H = 11.5, 24.0
    def r_at(t):
        return R * math.sqrt(max(0.0, 1.0 - t ** 1.6))
    for i in range(tiers):
        t0, t1 = i / tiers, (i + 1) / tiers
        mat = glass if i % 2 == 0 else panel
        kit.lathe("dome_tier", [(r_at(t0), 0.0), (r_at(t1) + 0.02, H / tiers)], mat, 40,
                  loc=(cx, cy, 2.0 + H * t0))
    kit.cyl("dome_crown", (cx, cy, 2.0 + H + 0.6), 1.6, 1.2, panel, 16, r2=0.4)
    for k in range(10):   # the spiralling ribs
        a0 = 2 * math.pi * k / 10
        prev = None
        for j in range(13):
            t = j / 12 * 0.96
            a = a0 + t * 1.6
            r = r_at(t) + 0.12
            p = (cx + math.cos(a) * r, cy + math.sin(a) * r, 2.0 + H * t)
            if prev:
                kit.beam("dome_rib", prev, p, 0.35, band)
            prev = p
    wash(kit, (cx, cy, 0), 26.0, 12.0, energy=0.8)
    # the curved hotel block, back right
    hx, hy = 15.0, 12.0
    pts = [(hx - 6 + 12 * i / 8, hy - 3.0 + 2.2 * math.sin(math.pi * i / 8)) for i in range(9)]
    pts += [(x, y + 5.0) for x, y in reversed(pts)]
    kit.prism("hotel", pts, 22.0, kit.mat("hotel_glass", "#7E9DB2", 0.2), z=0.0)
    for r in range(7):
        kit.prism("hotel_band", [(x, y - 0.06) for x, y in pts[:9]] + [(x, y + 0.2) for x, y in reversed(pts[:9])],
                  0.35, M.window_glow, z=2.5 + r * 2.8)
    for x, y in ((-22, -4), (-22, 6), (-20, 16), (6, -4), (22, -4), (22, 2), (-12, 19), (4, 20)):
        kit.tree(x, y, 1.0)
    for x in (-18, -10, 6, 14):
        kit.palm(x, -15, 0.8)
    lamps(kit, ((-8, -16.5), (8, -16.5)))
    traffic(kit, [(-14, 0, "#E7E2D6"), (3, 1, "#2E7D4F", "bus"), (17, 0, "#2B2D33")])
