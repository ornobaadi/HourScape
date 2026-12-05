"""Helsinki: Helsinki Cathedral over Senate Square (1852).

Checked against Wikipedia (Helsinki Cathedral, Senate Square; 5 Dec 2026),
shapes and colours only: a white neoclassical church on a high base,
Greek-cross plan with a columned portico on each arm, a tall green dome
on a drum ringed with columns and four small green domes at the
corners, zinc statues of the apostles on the roofline; a long broad
flight of steps down to Senate Square with the statue of Alexander II;
pale yellow and blue neoclassical buildings round the square.
1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "helsinki",
    "national_of": "FI",
    "title": "Helsinki Cathedral",
    "places": ["helsinki-fi"],
    "lat": 60.1704, "lon": 24.9522, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 13),
}


def portico(kit, cx, cy, face, white):
    """Six columns and a pediment on the arm facing `face` (-1 front / +1 back on Y)."""
    for i in range(6):
        x = cx - 3.75 + i * 1.5
        kit.cyl("portico_column", (x, cy + face * 0.9, 5.0 + 3.0), 0.45, 6.0, white, 12)
    kit.box("portico_entab", (cx, cy + face * 0.9, 11.0), (9.4, 2.4, 0.8), white, base=True)
    kit.prism("pediment", [(-4.7, 0), (4.7, 0), (0, 1.8)], 2.4, white, loc=(cx, cy + face * 0.9 + 1.2, 11.8),
              rot=(1.5708, 0, 0))


def build(kit):
    M = kit.M
    white = kit.mat("cathedral_white", "#F5F4F0", 0.6)
    green = kit.mat("cathedral_green", "#5E9C8A", 0.4)
    zinc = kit.mat("apostle_zinc", "#9AA3A8", 0.4)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("senate_square", (0, -10.0, 0), (34, 14, 0.1), kit.mat("cobbles", "#B9B4AA", 0.9), base=True)
    # the statue of Alexander II
    kit.box("statue_plinth", (0, -12.0, 0.1), (2.0, 2.0, 2.4), M.stone, base=True)
    kit.cyl("statue", (0, -12.0, 3.4), 0.45, 2.0, kit.mat("statue_bronze", "#4E5A4E", 0.4), 8, r2=0.35)
    # the steps and the base
    for i in range(10):
        kit.box("cathedral_steps", (0, -3.0 + i * 0.5, i * 0.5), (16 - i * 0.3, 0.55, 0.5), M.stone, base=True)
    cx, cy = 0.0, 8.0
    kit.box("cathedral_base", (cx, cy, 0), (22, 18, 5.0), kit.mat("base_granite", "#C9C4BA", 0.8), base=True)
    # the cross: two white arms
    kit.box("arm_ns", (cx, cy, 5.0), (9.0, 16.0, 7.0), white, base=True)
    kit.box("arm_ew", (cx, cy, 5.0), (16.0, 9.0, 6.85), white, base=True)
    portico(kit, cx, cy - 8.0, -1, white)
    for x in range(-3, 4, 3):
        kit.opening("cathedral_window", (cx + x, cy - 4.55, 6.5), 1.0, 3.0, 0.15, M.window_glow, pointed=False)
    # the drum, its colonnade, the great dome
    kit.cyl("drum", (cx, cy, 11.8 + 3.1), 4.2, 6.2, white, 24)
    for k in range(16):
        a = 2 * math.pi * k / 16
        kit.cyl("drum_column", (cx + 4.6 * math.cos(a), cy + 4.6 * math.sin(a), 11.8 + 3.1), 0.25, 6.2, white, 8)
    kit.cyl("drum_entab", (cx, cy, 18.2), 5.0, 0.5, white, 24)
    kit.dome("great_dome", (cx, cy, 18.4), 4.8, green, h=6.0)
    kit.cyl("lantern", (cx, cy, 25.2), 0.8, 1.6, white, 12)
    kit.dome("lantern_dome", (cx, cy, 26.0), 0.8, green, h=1.0)
    kit.cyl("cross", (cx, cy, 27.6), 0.08, 1.6, M.gold, 6)
    for sx in (-1, 1):   # the four small corner domes
        for sy in (-1, 1):
            x, y = cx + sx * 6.0, cy + sy * 6.0
            kit.cyl("corner_drum", (x, y, 11.8 + 1.3), 1.4, 2.6, white, 16)
            kit.dome("corner_dome", (x, y, 14.4), 1.5, green, h=2.0)
    for x in range(-4, 5, 2):   # apostles on the front pediment line
        kit.cyl("apostle", (cx + x, cy - 8.9, 13.6 + 0.6), 0.22, 1.2, zinc, 6)
    wash(kit, (cx, cy, 5.0), 30.0, 18.0, energy=0.4)
    # neoclassical buildings round the square
    for sx, col in ((-1, "#E9D9A6"), (1, "#C9D6E2")):
        kit.box("senate_side", (sx * 19.0, -4.0, 0), (8, 22, 8.0), kit.mat(f"side{sx}", col, 0.8), base=True)
        for y in range(-13, 6, 3):
            kit.box("side_window", (sx * 14.95, y, 2.0), (0.12, 1.0, 1.8), M.window_glow, base=True)
            kit.box("side_window_up", (sx * 14.95, y, 5.0), (0.12, 1.0, 1.8), M.window_glow, base=True)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-6, -6), (6, -6)))
    traffic(kit, [(-14, 0, "#F2F0EA"), (2, 1, "#2B2D33"),
                  (15, 0, "#3A6EA5", "bus")])
