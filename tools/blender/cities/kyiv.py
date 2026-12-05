"""Kyiv: Saint Sophia Cathedral and its bell tower.

Checked against Wikipedia (Saint Sophia Cathedral, Kyiv; 5 Dec 2026),
shapes and colours only: an 11th-century cathedral rebuilt in Ukrainian
Baroque, white walls with pale trim, thirteen green domes (pear-shaped,
gilded tips; the great central dome gold) rising in tiers; in front the
four-tier bell tower, pale blue with white columns and a gold dome.
1 unit = 1.5 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "kyiv",
    "national_of": "UA",
    "title": "Saint Sophia Cathedral",
    "places": ["kyiv-ua"],
    "lat": 50.4529, "lon": 30.5143, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.0, 0, 12),
}


def cupola(kit, x, y, z, r, drum_h, wall, cap):
    """A drum, a pear-shaped dome on top, a gilt spike and cross."""
    kit.cyl("drum", (x, y, z + drum_h / 2), r, drum_h, wall, 16)
    kit.onion("cupola", (x, y, z + drum_h), r * 1.15, r * 2.2, cap)
    kit.cyl("cupola_spike", (x, y, z + drum_h + r * 2.2 + 0.5), 0.08, 1.0, kit.M.gold, 6)
    kit.box("cupola_cross", (x, y, z + drum_h + r * 2.2 + 0.7), (0.6, 0.08, 0.08), kit.M.gold, base=True)


def build(kit):
    M = kit.M
    white = kit.mat("sophia_white", "#F3F0E8", 0.7)
    trim = kit.mat("sophia_trim", "#D9D3C4", 0.75)
    green = kit.mat("sophia_green", "#3F8A62", 0.4)
    blue = kit.mat("bell_blue", "#7FB2D6", 0.6)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("close", (0, 0, 0), (46, 34, 0.1), M.plaza, base=True)
    kit.box("close_lawn", (0, 3, 0.1), (36, 20, 0.08), M.grass, base=True)

    # the cathedral, back
    cy = 7.0
    kit.box("nave", (0, cy, 0.18), (24, 14, 8.0), white, base=True)
    kit.box("nave_cornice", (0, cy, 8.18), (24.6, 14.6, 0.5), trim, base=True)
    kit.box("nave_roof", (0, cy, 8.68), (22, 12, 1.2), green, base=True)
    for x in range(-10, 11, 3):
        kit.opening("nave_window", (x, cy - 7.05, 2.4), 1.0, 3.2, 0.2, M.window_glow, pointed=False)
    for sx in (-1, 1):   # the curved baroque gables on the front
        kit.box("front_gable", (sx * 6.5, cy - 6.9, 8.18), (5.0, 0.6, 2.2), white, base=True)
        kit.cyl("gable_top", (sx * 6.5, cy - 6.9, 10.38), 1.2, 0.6, white, 12, rot=(1.5708, 0, 0))
    cupola(kit, 0, cy, 9.9, 2.6, 4.0, white, M.gold)          # the great dome, gilt
    for sx in (-1, 1):
        cupola(kit, sx * 5.5, cy - 2.5, 9.9, 1.5, 2.6, white, green)
        cupola(kit, sx * 5.5, cy + 3.0, 9.9, 1.5, 2.6, white, green)
        cupola(kit, sx * 9.8, cy, 9.9, 1.1, 1.8, white, green)
    wash(kit, (0, cy, 0.2), 26.0, 16.0, energy=0.3)

    # the bell tower, front left, in four tiers
    bx, by = -14.0, -8.0
    z = 0.18
    for w, h in ((7.0, 6.0), (5.8, 5.0), (4.6, 4.2), (3.4, 3.4)):
        kit.box("bell_tier", (bx, by, z), (w, w, h), blue, base=True)
        kit.box("bell_cornice", (bx, by, z + h), (w + 0.5, w + 0.5, 0.35), white, base=True)
        for sx in (-1, 1):
            kit.box("bell_column", (bx + sx * (w / 2 - 0.4), by - w / 2 - 0.1, z), (0.45, 0.4, h), white, base=True)
        kit.opening("bell_arch", (bx, by - w / 2 - 0.05, z + 0.6), w * 0.35, h * 0.7, 0.2, M.window_glow,
                    pointed=False)
        z += h + 0.35
    kit.onion("bell_dome", (bx, by, z), 1.9, 3.6, M.gold)
    kit.cyl("bell_spike", (bx, by, z + 4.3), 0.1, 1.4, M.gold, 6)
    kit.box("bell_cross", (bx, by, z + 4.6), (0.8, 0.1, 0.1), M.gold, base=True)

    for x, y in [(8, -10), (14, -10), (20, -10), (20, -3), (-21, 4), (21, 4), (6, -14)]:
        kit.tree(x, y, 0.95)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-4, -6), (12, -6)))
    traffic(kit, [(-14, 0, "#F2F0EA"), (2, 1, "#2B2D33"), (15, 0, "#E5B53A", "bus")])
