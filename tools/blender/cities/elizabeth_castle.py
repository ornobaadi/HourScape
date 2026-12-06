"""Saint Helier, Jersey: Elizabeth Castle.

Drawn from general knowledge of published photos, shapes and colours
only: the castle (begun 1590s) on a tidal rock island in St Aubin's
Bay, reached on foot across the causeway at low tide; low granite
walls and batteries of grey-pink stone stepping up the rock, the
Mount with the Governor's House and a tall flagstaff at the top,
barracks with slate roofs; the amphibious "castle ferry" on the sands;
beyond, the hermitage rock; the wide sandy bay, St Helier's seafront
and the Fort Regent hill on the near shore. 1 unit = 2.5 m."""
import math

from cities._common import hill, lamps, traffic

CITY = {
    "id": "elizabeth_castle",
    "national_of": "JE",
    "title": "Elizabeth Castle",
    "places": ["saint-helier-je"],
    "lat": 49.1770, "lon": -2.1240, "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 4, 8),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    granite = kit.mat("jersey_granite", "#9C8E86", 0.9)
    granite2 = kit.mat("jersey_granite_pink", "#B09A8E", 0.9)
    rock = kit.mat("islet_rock", "#6E6660", 0.95)
    slate = kit.mat("slate", "#4E555E", 0.6)
    sea = kit.mat("st_aubin_sea", "#3A86A8", 0.12)
    sand = kit.mat("bay_sand", "#DCCBA6", 0.95)
    kit.diorama(52)
    kit.box("sea", (0, 14.0, 0), (52, 24.0, 0.07), sea, base=True)
    kit.box("sands", (0, -6.0, 0), (52, 16.0, 0.1), sand, base=True)
    kit.box("seafront", (0, -15.5, 0), (52, 3.0, 0.9), M.stone, base=True)
    kit.road(-20.5, 5.0, 52)
    kit.box("causeway", (-4.0, -4.0, 0.1), (3.0, 18.0, 0.25), kit.mat("causeway", "#8C8378", 0.9), base=True)

    # the rock and the castle stepping up it
    cx, cy = 0.0, 9.0
    hill(kit, "castle_rock", cx, cy, 17.0, 8.0, 5.0, rock, rough=0.15, top=0.6, power=0.8)
    hill(kit, "the_mount", cx + 5.0, cy + 2.0, 6.0, 4.5, 9.0, rock, rough=0.2, top=0.3)
    # lower ward: curtain walls with bastions
    kit.box("lower_wall_front", (cx - 4.0, cy - 6.2, 0.1), (20.0, 1.2, 6.5), granite, base=True)
    kit.box("lower_wall_side", (cx - 14.2, cy - 1.0, 0.1), (1.2, 11.0, 6.0), granite, base=True)
    for (x, y) in ((cx - 14.6, cy - 6.6), (cx + 6.4, cy - 6.6)):
        kit.prism("bastion", [(-2.0, -2.0), (2.0, -2.0), (2.6, 0.0), (2.0, 2.0), (-2.0, 2.0), (-2.6, 0.0)], 6.8,
                  granite2, loc=(x, y, 0.1))
    kit.opening("gate", (cx - 4.0, cy - 6.85, 0.1), 2.2, 3.4, 0.2, M.dark, pointed=False)
    # barracks with slate roofs inside the walls
    for (x, y, w) in ((cx - 9.0, cy - 1.0, 8.0), (cx - 1.0, cy - 2.0, 6.0)):
        kit.box("barracks", (x, y, 4.0), (w, 4.0, 4.0), granite2, base=True)
        kit.gable("barracks_roof", (x, y, 8.0), w + 0.4, 4.4, 2.0, slate)
        for k in range(int(w // 2)):
            kit.box("barracks_window", (x - w / 2 + 1.0 + k * 2.0, y - 2.03, 5.4), (0.8, 0.08, 1.2),
                    M.window_glow, base=True)
    # the Mount: upper ward walls, Governor's House, flagstaff
    mx, my = cx + 5.0, cy + 2.0
    kit.box("upper_wall", (mx, my - 3.2, 6.0), (9.0, 1.0, 5.0), granite, base=True)
    for k in range(6):
        kit.box("crenel", (mx - 3.8 + k * 1.5, my - 3.2, 11.0), (0.8, 1.0, 0.8), granite, base=True)
    kit.box("governors_house", (mx, my, 7.0), (6.0, 4.0, 6.0), granite2, base=True)
    kit.gable("governors_roof", (mx, my, 13.0), 6.4, 4.4, 2.0, slate)
    kit.cyl("flagstaff", (mx + 2.5, my - 1.0, 9.0 + 5.0), 0.1, 10.0, M.pole, 6)
    kit.box("flag", (mx + 3.3, my - 1.0, 17.8), (1.6, 0.05, 1.0), kit.mat("je_white", "#F4F1EA", 0.7), base=True)
    kit.box("flag_saltire", (mx + 3.3, my - 1.04, 18.2), (1.6, 0.05, 0.2), kit.mat("je_red", "#CF142B", 0.7),
            base=True)
    # the hermitage rock out in the bay
    hill(kit, "hermitage_rock", 16.0, 18.0, 3.0, 2.5, 4.5, rock, rough=0.2, top=0.3)
    kit.box("hermitage", (16.0, 18.0, 4.0), (1.6, 1.6, 1.6), granite, base=True)
    # the castle ferry on the sands, seafront and Fort Regent
    e = kit.empty("castle_ferry", (-4.0, -8.0, 0.1), (0, 0, math.pi / 2))
    kit.box("duck_hull", (0, 0, 0.6), (5.0, 2.2, 1.4), kit.mat("duck_yellow", "#E8C547", 0.6), e, base=True)
    kit.box("duck_canopy", (0, 0, 2.6), (4.4, 2.2, 0.15), kit.mat("duck_canopy", "#2E5E9E", 0.6), e, base=True)
    for sx in (-1.6, 1.6):
        for sy in (-1.2, 1.2):
            kit.cyl("duck_wheel", (sx, sy, 0.6), 0.6, 0.3, M.tire, 10, parent=e, rot=(math.pi / 2, 0, 0))
    hill(kit, "fort_regent", 21.0, -14.0, 6.0, 4.0, 6.0, kit.mat("regent_green", "#5E8E4E", 0.95), rough=0.1,
         top=0.5)
    for x in (-22, -14, -6, 6):
        kit.palm(x, -15.5, 0.9)
    lamps(kit, ((-18, -17.0), (-2, -17.0), (12, -17.0)), height=5.0)
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#2B2D33"), (8, 0, "#3E78B8")])
