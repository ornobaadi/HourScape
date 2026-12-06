"""Charlotte Amalie, U.S. Virgin Islands: Fort Christian and the harbour.

Drawn from general knowledge of published photos, shapes and colours
only: Fort Christian (1671-80), the oldest building in the islands,
painted a deep brick red with white trim, a square clock tower with a
crenellated top over the gate, low battlemented walls; beside it the
green lawns of Emancipation Garden; St Thomas harbour with a white
cruise ship; the town's white and pastel houses with red roofs climbing
the green hills behind. 1 unit = 1.5 m."""
import math

from cities._common import hill, hill_z, lamps, wash

CITY = {
    "id": "charlotte_amalie",
    "national_of": "VI",
    "title": "Fort Christian",
    "places": ["charlotte-amalie-vi"],
    "lat": 18.3419, "lon": -64.9307, "tz_hours": -4,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 4, 10),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    red = kit.mat("fort_red", "#A63A2C", 0.85)
    white = kit.mat("fort_white", "#EEE9DF", 0.7)
    sea = kit.mat("st_thomas_sea", "#2C93B8", 0.12)
    kit.diorama(52)
    kit.box("harbour", (0, -20.0, 0), (52, 12.0, 0.07), sea, base=True)
    kit.box("quay", (0, -13.6, 0), (52, 0.8, 0.5), M.stone, base=True)
    kit.box("waterfront_road", (0, -11.2, 0), (52, 4.0, 0.08), M.road, base=True)
    for k in range(9):
        kit.box("dash", (-22 + k * 5.5, -11.2, 0.08), (2.2, 0.25, 0.02), M.line, base=True)
    # a cruise ship in the harbour
    ship = kit.mat("cruise_white", "#F4F3EF", 0.5)
    e = kit.empty("cruise_ship", (-8.0, -20.5, 0.0))
    kit.prism("hull", [(-15, -2.2), (12, -2.2), (16, 0), (12, 2.2), (-15, 2.2)], 3.0, ship, parent=e)
    kit.box("hull_band", (0, -2.25, 0.3), (27.0, 0.1, 0.6), kit.mat("hull_navy", "#23395B", 0.5), e, base=True)
    for k, (w, z) in enumerate(((24.0, 3.0), (20.0, 4.6), (15.0, 6.2), (9.0, 7.8))):
        kit.box("deck", (-2.0 - k * 0.8, 0, z), (w, 4.0, 1.6), ship, e, base=True)
        kit.box("deck_windows", (-2.0 - k * 0.8, -2.02, z + 0.5), (w - 1.0, 0.06, 0.6), M.window_glow, e, base=True)
    kit.cyl("funnel", (-9.0, 0, 10.4), 1.0, 2.4, kit.mat("funnel_blue", "#2E5E9E", 0.5), 12, parent=e)

    # the fort: red curtain walls round a courtyard, the clock tower over the front gate
    fx, fy = 4.0, 2.0
    for (cx, cy, w, d) in ((fx, fy - 6.0, 18.0, 1.6), (fx, fy + 6.0, 18.0, 1.6), (fx - 8.2, fy, 1.6, 12.0),
                           (fx + 8.2, fy, 1.6, 12.0)):
        kit.box("fort_wall", (cx, cy, 0.08), (w, d, 5.0), red, base=True)
        kit.box("wall_coping", (cx, cy, 5.08), (w + 0.2, d + 0.2, 0.3), white, base=True)
    for k in range(10):
        kit.box("crenel", (fx - 8.0 + k * 1.8, fy - 6.4, 5.38), (0.8, 0.8, 0.7), red, base=True)
    for sx in (-1, 1):
        kit.box("bastion", (fx + sx * 9.0, fy - 6.6, 0.08), (3.6, 3.6, 5.6), red, base=True)
        kit.box("bastion_coping", (fx + sx * 9.0, fy - 6.6, 5.68), (3.8, 3.8, 0.3), white, base=True)
    kit.box("inner_range", (fx, fy + 2.0, 0.08), (12.0, 5.0, 7.5), red, base=True)
    kit.box("inner_coping", (fx, fy + 2.0, 7.58), (12.2, 5.2, 0.3), white, base=True)
    for k in range(5):
        kit.opening("range_window", (fx - 4.8 + k * 2.4, fy - 0.45, 5.4), 0.9, 1.6, 0.15, M.window_glow,
                    pointed=False)
    tx, ty = fx, fy - 6.0
    kit.box("clock_tower", (tx, ty, 0.08), (4.2, 4.2, 13.0), red, base=True)
    kit.box("tower_band", (tx, ty, 13.08), (4.6, 4.6, 0.4), white, base=True)
    for k in range(4):
        for sx in (-1, 1):
            kit.box("tower_crenel", (tx + sx * 1.8, ty - 1.8 + k * 1.2, 13.48), (0.6, 0.6, 0.8), red, base=True)
        kit.box("tower_crenel", (tx - 1.8 + k * 1.2, ty - 1.8, 13.48), (0.6, 0.6, 0.8), red, base=True)
    kit.cyl("clock_face", (tx, ty - 2.15, 10.6), 1.0, 0.1, kit.mat("clock_face", "#F4EFE2", 0.4), 18,
            rot=(math.pi / 2, 0, 0))
    kit.opening("gate", (tx, ty - 2.05, 0.08), 2.0, 3.4, 0.2, M.dark, pointed=False)
    kit.box("gate_trim", (tx, ty - 2.12, 0.08), (2.8, 0.06, 4.0), white, base=True)

    # Emancipation Garden to the left, town up the hills behind
    kit.box("garden", (-15.0, 0.0, 0), (14.0, 14.0, 0.1), kit.mat("lawn", "#6FAE5A", 0.95), base=True)
    kit.box("bandstand", (-15.0, 0.0, 0.1), (3.0, 3.0, 0.5), white, base=True)
    kit.cyl("bandstand_roof", (-15.0, 0.0, 3.6), 2.4, 1.2, red, 8, r2=0.2)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.cyl("bandstand_post", (-15.0 + sx * 1.2, sy * 1.2, 1.8), 0.08, 2.6, white, 6)
    hill(kit, "government_hill", 0.0, 21.0, 30.0, 6.0, 16.0, kit.mat("vi_green", "#4C8A4A", 0.95), rough=0.12,
         top=0.35)
    kit.set_walls(["#F4EFE6", "#F2D7C4", "#F1E3A6", "#CFE6E0"])
    for (x, y) in ((-20, 12), (-13, 15), (-6, 17), (6, 17), (13, 15), (20, 12), (-16, 19), (16, 19), (0, 19)):
        z = max(0.0, hill_z(0.0, 21.0, 30.0, 6.0, 16.0, x, y, top=0.35) - 0.8)
        e2 = kit.empty("hill_house", (x, y, z))
        kit.box("house", (0, 0, 0), (4.5, 4.0, 4.0), rnd.choice(M.buildings), e2, base=True)
        kit.prism("house_roof", [(-2.45, -2.2), (2.45, -2.2), (2.45, 2.2), (-2.45, 2.2)], 1.2, M.red,
                  loc=(0, 0, 4.0), top_scale=0.3, parent=e2)
    for (x, y) in ((-21, -6), (-9, -6), (-21, 6), (19, -7), (21, 4)):
        kit.palm(x, y, rnd.uniform(0.95, 1.1))
    wash(kit, (fx, fy - 4.0, 0.08), 13.0, 10.0, energy=0.3)
    lamps(kit, ((-14, -13.0), (14, -13.0), (-5, -8.5), (16, -8.5)))
    for x, lane, col in ((-17, 0, "#F2F0EA"), (2, 1, "#3E78B8"), (16, 0, "#E8C547")):
        kit.vehicle(x, -10.3 if lane == 0 else -12.1, 0 if lane == 0 else math.pi, col, "car" if x != 2 else "van")
