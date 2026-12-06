"""Roseau, Dominica: the bayfront and the cathedral under green mountains.

Drawn from general knowledge of published photos, shapes and colours
only: the Cathedral of Our Lady of Fair Haven (1840s), dark volcanic
stone with a square tower and Gothic windows; Roseau's two-storey
Creole houses of painted timber over stone ground floors, with
balconies and steep corrugated roofs; the bayfront promenade and the
Caribbean in front; the steep rainforest mountains of the interior
rising straight behind the town. 1 unit = 1.5 m."""
import math

from cities._common import hill, lamps, wash

CITY = {
    "id": "roseau",
    "national_of": "DM",
    "title": "Roseau Cathedral",
    "places": ["roseau-dm"],
    "lat": 15.3017, "lon": -61.3881, "tz_hours": -4,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 4, 11),
}


def creole(kit, x, y, w, h, wall, roofm):
    """Painted timber upper floor over a stone base, balcony, steep roof."""
    stone = kit.mat("creole_stone", "#8F8A80", 0.9)
    kit.box("creole_base", (x, y, 0.06), (w, 5.0, 2.8), stone, base=True)
    kit.box("creole_upper", (x, y, 2.86), (w, 5.0, h - 2.8), wall, base=True)
    kit.box("balcony", (x, y - 3.0, 2.86), (w, 1.1, 0.2), wall, base=True)
    kit.box("balcony_rail", (x, y - 3.5, 3.06), (w, 0.1, 0.9), kit.mat("rail_white", "#F2EFE6", 0.6), base=True)
    kit.gable("creole_roof", (x, y, h + 0.06), w + 0.4, 5.6, 2.6, roofm)
    for k in range(int(w // 2.2)):
        kit.box("shutter", (x - w / 2 + 1.3 + k * 2.2, y - 2.53, 3.4), (1.0, 0.1, 1.8), kit.M.window_glow, base=True)
        kit.box("door", (x - w / 2 + 1.3 + k * 2.2, y - 2.53, 0.06), (1.0, 0.1, 2.2), kit.M.dark, base=True)


def build(kit):
    M, rnd = kit.M, kit.rnd
    basalt = kit.mat("cathedral_basalt", "#5D5A57", 0.9)
    trim = kit.mat("cathedral_trim", "#B9B2A4", 0.85)
    sea = kit.mat("roseau_sea", "#2F8FB0", 0.12)
    forest = kit.mat("rainforest", "#2E6B3A", 0.95)
    forest2 = kit.mat("rainforest_light", "#3F8442", 0.95)
    kit.diorama(52)
    kit.box("sea", (0, -21.0, 0), (52, 10.0, 0.07), sea, base=True)
    kit.box("sea_wall", (0, -15.9, 0), (52, 0.4, 0.7), M.stone, base=True)
    kit.box("bayfront", (0, -12.9, 0), (52, 3.6, 0.12), M.road, base=True)
    kit.box("promenade", (0, -15.3, 0), (52, 1.0, 0.2), M.plaza, base=True)

    # the mountains behind
    hill(kit, "morne", -14.0, 22.0, 18.0, 6.0, 22.0, forest, rough=0.15, top=0.18)
    hill(kit, "morne", 12.0, 23.0, 20.0, 5.5, 26.0, forest2, rough=0.15, top=0.12)
    hill(kit, "morne_low", 0.0, 17.0, 26.0, 3.5, 9.0, forest, rough=0.1, top=0.4)

    # the cathedral, centre, its tower on the front
    fy, L, W, H = 0.0, 16.0, 10.0, 7.5
    kit.box("nave", (0, fy + L / 2, 0.06), (W, L, H), basalt, base=True)
    kit.gable("nave_roof", (0, fy + L / 2, 0.06 + H), L + 0.4, W + 0.8, 4.0, M.roof, rot=(0, 0, math.pi / 2))
    for k in range(4):
        y = fy + 4.0 + k * 3.2
        kit.opening("window", (W / 2 - 0.05, y, 2.0), 1.2, 3.8, 0.2, M.window_glow, rot=(0, 0, math.pi / 2))
    kit.box("tower", (0, fy - 1.6, 0.06), (4.6, 3.6, 14.0), basalt, base=True)
    kit.opening("door", (0, fy - 3.35, 0.06), 2.0, 3.6, 0.2, M.window_glow)
    kit.opening("tower_window", (0, fy - 3.35, 6.0), 1.2, 3.0, 0.2, M.window_glow)
    kit.opening("belfry", (0, fy - 3.35, 10.2), 1.4, 2.6, 0.2, M.dark)
    kit.box("tower_band", (0, fy - 1.6, 14.06), (5.0, 4.0, 0.4), trim, base=True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.cyl("pinnacle", (sx * 2.1, fy - 1.6 + sy * 1.6, 14.46 + 0.9), 0.3, 1.8, trim, 6, r2=0.05)
    kit.box("tower_parapet", (0, fy - 1.6, 14.46), (4.6, 3.6, 0.8), basalt, base=True)
    for sx in (-1, 1):
        kit.box("buttress", (sx * (W / 2 + 0.3), fy + 0.6, 0.06), (0.6, 1.2, 5.5), basalt, base=True)

    # Creole houses along the bayfront and up the sides
    walls = [kit.mat(f"creole_{c}", c, 0.8) for c in ("#E9C46A", "#83C5BE", "#F4A261", "#E5E5D8", "#B7D7A8")]
    roofs = [kit.mat("corrugated_red", "#A63D2F", 0.6), kit.mat("corrugated_green", "#3F6E5A", 0.6), M.roof]
    for (x, y, w, h) in ((-20.0, -7.5, 9.0, 6.5), (-10.5, -7.5, 7.0, 6.0), (10.5, -7.5, 7.0, 6.5),
                         (20.0, -7.5, 9.0, 6.0), (-19.0, 5.0, 10.0, 7.0), (19.0, 5.0, 10.0, 6.5)):
        creole(kit, x, y, w, h, rnd.choice(walls), rnd.choice(roofs))
    for (x, y) in ((-6, -10.5), (6, -10.5), (-24, -11), (24, -11)):
        kit.palm(x, y, rnd.uniform(0.95, 1.1))
    for (x, y) in ((-12, 13), (12, 13), (-6, 15), (7, 15)):
        kit.tree(x, y, rnd.uniform(1.0, 1.3))
    kit.boat(-14.0, -21.0, 0.2, 6.0, "#F2F0EA")
    kit.boat(12.0, -22.0, -0.3, 5.0, "#E8C547")
    wash(kit, (0, fy + 2.0, 0.06), 15.0, 9.0, energy=0.3)
    lamps(kit, ((-14, -15.3), (14, -15.3), (-4, -10.6), (4, -10.6)))
    for x, lane, col in ((-17, 0, "#F2F0EA"), (2, 1, "#3E78B8"), (16, 0, "#2B2D33")):
        kit.vehicle(x, -12.0 if lane == 0 else -13.8, 0 if lane == 0 else math.pi, col)
