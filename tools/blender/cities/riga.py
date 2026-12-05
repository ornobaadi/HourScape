"""Riga: the House of the Blackheads on Town Hall Square.

Drawn from general knowledge of published photos, shapes and colours
only: a Dutch Renaissance guild house of red brick with a tall stepped
and scrolled gable crowded with white trim, statues and a gilded clock,
the smaller Schwab House beside it, on the paved Town Hall Square with
the Roland statue; the tall green spire of St Peter's Church behind.
1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "riga",
    "national_of": "LV",
    "title": "House of the Blackheads",
    "places": ["riga-lv"],
    "lat": 56.9473, "lon": 24.1063, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (1.0, 0, 13),
}


def stepped_gable(kit, x, y, z, w, steps, step_h, mat, trim):
    """A stepped gable facing -Y, standing on the eaves line z."""
    for i in range(steps):
        ww = w * (1 - i / steps)
        kit.box("gable_step", (x, y, z + i * step_h), (ww, 1.0, step_h), mat, base=True)
        kit.box("gable_trim", (x, y - 0.55, z + i * step_h), (ww + 0.2, 0.15, 0.3), trim, base=True)
        for sx in (-1, 1):
            kit.cyl("gable_finial", (x + sx * (ww / 2 - 0.2), y - 0.3, z + (i + 1) * step_h + 0.5), 0.15, 1.0,
                    trim, 6, r2=0.02)


def build(kit):
    M = kit.M
    brick = kit.mat("blackheads_brick", "#A9432F", 0.85)
    trim = kit.mat("blackheads_trim", "#F2EEE4", 0.7)
    roof = kit.mat("blackheads_roof", "#6A3A2E", 0.7)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("town_hall_square", (0, -4, 0), (52, 28, 0.06), kit.mat("square_paving", "#BDB5A8", 0.9), base=True)

    hx, hy = -4.0, 6.0
    kit.box("blackheads", (hx, hy, 0.06), (14, 12, 12.0), brick, base=True)
    kit.gable("blackheads_roof", (hx, hy + 0.5, 12.06), 11.0, 14.2, 7.0, roof, rot=(0, 0, math.pi / 2))
    stepped_gable(kit, hx, hy - 5.5, 12.06, 14.0, 6, 2.3, brick, trim)
    for r in range(3):
        for c in range(4):
            kit.opening("bh_window", (hx - 4.5 + c * 3.0, hy - 5.95, 2.0 + r * 3.4), 1.3, 2.4, 0.12,
                        M.window_glow, pointed=False)
        kit.box("bh_cornice", (hx, hy - 6.02, 1.2 + (r + 1) * 3.4 - 0.6), (14.2, 0.2, 0.35), trim, base=True)
    kit.cyl("bh_clock", (hx, hy - 6.08, 19.0), 1.3, 0.12, M.gold, 20, rot=(math.pi / 2, 0, 0))
    kit.cyl("bh_clock_face", (hx, hy - 6.16, 19.0), 1.0, 0.08, kit.mat("clock_blue", "#2D4A86", 0.5), 20,
            rot=(math.pi / 2, 0, 0))
    kit.cyl("bh_spire", (hx, hy - 5.5, 25.86 + 1.2), 0.5, 2.4, M.gold, 8, r2=0.05)
    # the Schwab House, right
    sx_ = 6.5
    kit.box("schwab", (sx_, hy, 0.06), (7, 12, 11.0), kit.building_mat("schwab_wall", "#E6DCC6"), base=True)
    kit.gable("schwab_roof", (sx_, hy + 0.5, 11.06), 11.0, 7.2, 5.0, roof, rot=(0, 0, math.pi / 2))
    stepped_gable(kit, sx_, hy - 5.5, 11.06, 7.0, 4, 1.8, kit.building_mat("schwab_wall", "#E6DCC6"), trim)
    wash(kit, (hx + 3, hy, 0), 24.0, 10.0, energy=1.0)
    # the Roland statue
    kit.box("roland_plinth", (2.0, -8.0, 0.06), (1.6, 1.6, 2.0), M.stone, base=True)
    kit.cyl("roland", (2.0, -8.0, 3.3), 0.4, 2.4, kit.mat("roland_stone", "#D9D2C2", 0.7), 8, r2=0.3)
    kit.beam("roland_sword", (2.4, -8.2, 3.0), (2.4, -8.2, 5.2), 0.12, M.steel)
    # St Peter's spire behind
    px, py = 4.0, 20.0
    kit.box("st_peter", (px, py, 0.0), (12, 8, 14.0), brick, base=True)
    kit.box("st_peter_tower", (px, py - 1.0, 0.0), (5, 5, 22.0), brick, base=True)
    spire = kit.mat("spire_green", "#3F7A66", 0.5)
    kit.cyl("spire_lower", (px, py - 1.0, 22.0 + 1.5), 2.6, 3.0, spire, 8, r2=1.6)
    kit.cyl("spire_lantern", (px, py - 1.0, 25.0 + 1.0), 1.3, 2.0, spire, 8)
    kit.cyl("spire_upper", (px, py - 1.0, 27.0 + 5.0), 1.2, 10.0, spire, 8, r2=0.05)
    kit.ico("spire_cockerel", (px, py - 1.0, 37.3), 0.3, M.gold)
    for x0, x1 in ((-26.0, -13.0), (11.0, 26.0)):
        kit.roofed_row(x0, x1, 18.0, 8, (9, 12), roof="gable", roof_mat=M.terracotta)
    lamps(kit, ((-12, -16.5), (12, -16.5), (-12, -6), (14, -6)), height=4.0)
    traffic(kit, [(-15, 0, "#E7E2D6"), (3, 1, "#2B2D33"), (17, 0, "#C23A2E", "tram")])
