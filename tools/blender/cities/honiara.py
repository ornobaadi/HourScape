"""Honiara: the National Parliament of Solomon Islands.

Drawn from general knowledge of published photos, shapes and colours
only: the Parliament House (1993) on the hill above Honiara, a round
building under a tall conical dome of grey-blue metal ribbed like a
traditional roof, ringed by a colonnade of slim columns and broad
eaves; a wide stair up to it; inside the rotunda the walls carry
painted traditional designs; palms, frangipani and lawns; the town and
Iron Bottom Sound below. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "honiara",
    "national_of": "SB",
    "title": "National Parliament",
    "places": ["honiara-sb"],
    "lat": -9.4330, "lon": 159.9550, "tz_hours": 11,
    "north_deg": 0.0,
    "ortho_scale": 92,
    "target": (0.0, 3, 8),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("parliament_white", "#ECEAE4", 0.7)
    cone = kit.mat("parliament_cone", "#7E8E9A", 0.45)
    rib = kit.mat("parliament_rib", "#5A6A76", 0.5)
    band = kit.mat("parliament_band", "#8A4A2E", 0.8)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("lawn", (0, -4.0, 0), (44.0, 28.0, 0.06), kit.mat("lawn", "#6FAE5A", 0.95), base=True)
    kit.box("sound", (0, 23.0, 0), (52, 6.0, 0.07), kit.mat("iron_bottom_sound", "#2D7FA8", 0.12), base=True)
    kit.box("hill_terrace", (0, 6.0, 0), (30.0, 22.0, 2.0), kit.mat("terrace", "#C9C0AC", 0.9), base=True)
    T = 2.0
    for k in range(8):
        kit.box("stair", (0, -5.0 - k * 0.6 + 0.3, 0.0), (8.0, 0.6, T - k * 0.25), M.stone, base=True)

    cx, cy = 0.0, 7.0
    R = 8.0
    kit.cyl("rotunda", (cx, cy, T + 3.0), R * 0.8, 6.0, white, 32)
    kit.cyl("design_band", (cx, cy, T + 3.0), R * 0.81, 1.0, band, 32)
    for k in range(16):
        a = 2 * math.pi * k / 16
        kit.opening("rotunda_glass", (cx + R * 0.79 * math.cos(a), cy + R * 0.79 * math.sin(a), T + 0.6), 1.2, 2.0,
                    0.2, M.window_glow, rot=(0, 0, a + math.pi / 2), pointed=False)
    for k in range(20):   # the colonnade
        a = 2 * math.pi * k / 20
        kit.cyl("column", (cx + R * math.cos(a), cy + R * math.sin(a), T + 3.0), 0.22, 6.0, white, 8)
    kit.cyl("eave", (cx, cy, T + 6.2), R + 1.2, 0.4, white, 32)
    kit.lathe("cone", [(R + 1.0, 0.0), (R * 0.75, 3.0), (R * 0.45, 7.0), (R * 0.2, 10.5), (0.0, 12.5)], cone, 32,
              loc=(cx, cy, T + 6.4))
    for k in range(16):   # ribs on the cone
        a = 2 * math.pi * k / 16
        pts = [(R + 1.0, 0.0), (R * 0.75, 3.0), (R * 0.45, 7.0), (R * 0.2, 10.5), (0.0, 12.5)]
        for (r0, z0), (r1, z1) in zip(pts, pts[1:]):
            kit.beam("cone_rib", (cx + r0 * 1.01 * math.cos(a), cy + r0 * 1.01 * math.sin(a), T + 6.4 + z0),
                     (cx + r1 * 1.01 * math.cos(a), cy + r1 * 1.01 * math.sin(a), T + 6.4 + z1), 0.25, rib)
    kit.cyl("finial", (cx, cy, T + 19.2), 0.15, 1.4, M.gold, 6)

    frangipani = kit.mat("frangipani", "#F4EEDC", 0.8)
    for (x, y) in ((-10, -10), (10, -10), (-18, 0), (18, 0)):
        kit.tree(x, y, rnd.uniform(0.8, 0.95))
        kit.ico("frangipani_bloom", (x, y, 3.2), 1.0, frangipani, squash=0.6)
    for (x, y) in ((-21, -14), (21, -14), (-20, 8), (20, 8), (-17, 17), (17, 17)):
        kit.palm(x, y, rnd.uniform(1.0, 1.2))
    kit.cyl("flagpole", (-6.0, -8.0, 5.0), 0.08, 10.0, M.pole, 6)
    kit.box("sb_flag", (-5.2, -8.0, 9.0), (1.6, 0.05, 1.0), kit.mat("sb_blue", "#0051BA", 0.7), base=True)
    wash(kit, (cx, cy, T), 18.0, 12.0, energy=0.22)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-5, -6), (5, -6)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#E8C547", "van"), (10, 0, "#2B2D33"), (21, 1, "#3E78B8")])
