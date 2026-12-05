"""Monaco: the Monte Carlo Casino on Place du Casino.

Checked against Wikipedia (Monte Carlo Casino; 6 Dec 2026), shapes and
colours only: a cream Beaux-Arts palace whose front is framed by two
square corner towers under ornate grey-green pavilion caps, a central
bay with a clock over the arched entrance, a copper-green roof and a
round lantern-crowned cupola behind; the oval garden with a fountain in
front, palms, and the sea glimpsed behind. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "monaco",
    "national_of": "MC",
    "title": "Monte Carlo Casino",
    "places": ["monaco-mc"],
    "lat": 43.7393, "lon": 7.4280, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 0, 9),
}


def tower(kit, x, y, z, cream, copper, gold):
    kit.box("casino_tower", (x, y, z), (4.0, 4.0, 13.0), cream, base=True)
    kit.box("tower_cornice", (x, y, z + 13.0), (4.6, 4.6, 0.6), cream, base=True)
    kit.prism("tower_cap", [(-2.2, -2.2), (2.2, -2.2), (2.2, 2.2), (-2.2, 2.2)], 3.6, copper,
              loc=(x, y, z + 13.6), top_scale=0.35)
    kit.box("tower_lantern", (x, y, z + 17.2), (1.0, 1.0, 1.2), copper, base=True)
    kit.cyl("tower_finial", (x, y, z + 18.9), 0.12, 1.0, gold, 6)
    for k in range(2):   # tall arched windows up the tower front
        kit.opening("tower_window", (x, y - 1.95, z + 2.0 + k * 5.0), 1.4, 3.4, 0.2, kit.M.window_glow,
                    pointed=False)


def build(kit):
    M, rnd = kit.M, kit.rnd
    cream = kit.mat("casino_cream", "#EBDDBE", 0.7)
    trim = kit.mat("casino_trim", "#D7C29A", 0.75)
    copper = kit.mat("casino_copper", "#6F9A86", 0.55)
    kit.diorama(52)
    kit.water(0, 23.5, 52, 5.0)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("casino_square", (0, -2, 0), (52, 32, 0.06), kit.mat("square_paving", "#D8CFC0", 0.9), base=True)

    # the palace
    cy = 9.0
    kit.box("casino_body", (0, cy, 0.06), (24.0, 12.0, 10.0), cream, base=True)
    kit.box("casino_cornice", (0, cy, 10.06), (24.8, 12.6, 0.7), trim, base=True)
    kit.prism("casino_roof", [(-12, -6), (12, -6), (12, 6), (-12, 6)], 3.0, copper, loc=(0, cy, 10.76),
              top_scale=0.72)
    kit.lathe("casino_cupola", [(3.2, 0), (3.2, 1.2), (2.9, 2.6), (2.0, 3.8), (0.9, 4.5), (0.5, 4.6),
                                (0.5, 5.8), (0, 6.6)], copper, 16, loc=(0, cy + 2.0, 13.0))
    for sx in (-1, 1):
        tower(kit, sx * 9.0, cy - 6.4, 0.06, cream, copper, M.gold)
    # central bay: arched entrance, clock and a small pediment
    kit.box("central_bay", (0, cy - 6.4, 0.06), (8.0, 1.2, 11.6), cream, base=True)
    kit.opening("casino_door", (0, cy - 6.95, 0.06), 3.4, 5.2, 0.2, M.window_glow, pointed=False)
    kit.cyl("casino_clock", (0, cy - 7.06, 8.6), 1.1, 0.14, kit.mat("clock_face", "#F7F3E8", 0.4), 20,
            rot=(math.pi / 2, 0, 0))
    kit.gable("bay_pediment", (0, cy - 6.4, 11.66), 1.4, 8.4, 1.6, trim, rot=(0, 0, math.pi / 2))
    for sx in (-1, 1):
        kit.opening("casino_window", (sx * 5.5, cy - 6.05, 3.0), 1.3, 4.0, 0.2, M.window_glow, pointed=False)
    kit.box("canopy", (0, cy - 7.6, 5.4), (5.0, 2.2, 0.3), kit.mat("canopy_glass", "#3B4A55", 0.3), base=True)
    for sx in (-1, 1):   # side wings, set back
        kit.box("casino_wing", (sx * 15.5, cy + 2.0, 0.06), (7.0, 9.0, 8.0), cream, base=True)
        kit.prism("wing_roof", [(-3.5, -4.5), (3.5, -4.5), (3.5, 4.5), (-3.5, 4.5)], 2.0, copper,
                  loc=(sx * 15.5, cy + 2.0, 8.06), top_scale=0.7)
        for k in range(3):
            kit.opening("wing_window", (sx * (13.2 + k * 2.3), cy - 2.55, 2.0), 1.2, 3.4, 0.2, M.window_glow,
                        pointed=False)

    # the oval garden and its fountain
    kit.lathe("garden", [(1.0, 0), (1.0, 0.3), (0, 0.3)], M.grass, 32, loc=(0, -7.0, 0.06), sx=10.0, sy=5.5)
    kit.cyl("fountain_basin", (0, -7.0, 0.5), 2.6, 0.6, kit.M.stone, 24)
    kit.cyl("fountain_water", (0, -7.0, 0.82), 2.3, 0.04, M.water, 24)
    kit.cyl("fountain_jet", (0, -7.0, 1.6), 0.2, 1.6, kit.mat("jet", "#DDEFF5", 0.2), 8)
    for (x, y) in ((-7.5, -7.0), (7.5, -7.0), (-4.5, -10.2), (4.5, -10.2), (-4.5, -3.8), (4.5, -3.8)):
        kit.ico("flower_bed", (x, y, 0.4), 0.9, kit.mat("bed_red", "#C8384A", 0.8), squash=0.4)
    for x in (-21, -16, 16, 21):
        kit.palm(x, -13.0, rnd.uniform(0.85, 1.0))
    for x in (-22, 22):
        kit.palm(x, 2.0, 0.9)
    wash(kit, (0, cy, 0.06), 18.0, 12.0, energy=0.5)
    lamps(kit, ((-12, -16.5), (12, -16.5), (-12, 0.5), (12, 0.5)))
    traffic(kit, [(-15, 0, "#C9302C"), (-2, 0, "#F2F0EA"), (11, 1, "#1E2024"), (20, 0, "#E8C547")])
