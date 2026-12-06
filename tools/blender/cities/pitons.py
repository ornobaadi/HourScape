"""Saint Lucia: the Pitons.

Drawn from general knowledge of published photos, shapes and colours
only: Petit Piton and Gros Piton, two steep forested volcanic spires
rising straight out of the sea at Soufriere, Petit Piton the slimmer
and sharper, bare grey rock showing on their flanks; the little town on
the bay below with its painted houses and church tower, brightly
painted wooden fishing boats pulled up on a dark sand beach, palms.
The national scene for Saint Lucia (the Pitons are 30 km south of
Castries). 1 unit = 15 m for the peaks, the town enlarged."""
import math

from cities._common import hill, lamps

CITY = {
    "id": "pitons",
    "national_of": "LC",
    "title": "The Pitons",
    "places": ["castries-lc"],
    "lat": 13.8094, "lon": -61.0683, "tz_hours": -4,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (0.0, 4, 13),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    sea = kit.mat("soufriere_sea", "#2A93B5", 0.12)
    sand = kit.mat("dark_sand", "#7D6E5E", 0.95)
    forest = kit.mat("piton_forest", "#2F6E3B", 0.95)
    forest2 = kit.mat("piton_forest_light", "#45874A", 0.95)
    rock = kit.mat("piton_rock", "#7C7A72", 0.95)
    kit.diorama(52)
    kit.box("sea", (0, -18.0, 0), (52, 16.0, 0.07), sea, base=True)
    kit.box("sea_bay", (-6.0, 6.0, 0), (40.0, 32.0, 0.07), sea, base=True)
    kit.prism("beach", [(-26, -10.0), (26, -10.0), (26, -6.0), (14, -5.0), (14, 26.0), (8.0, 26.0), (8.0, -4.0),
                        (-26, -6.5)], 0.12, sand)

    # Petit Piton (left, slim and sharp) and Gros Piton (right, broad)
    hill(kit, "petit_piton", -12.0, 12.0, 7.0, 6.5, 40.0, forest, rough=0.12, top=0.06, power=1.05,
         cap=rock, cap_from=0.78)
    hill(kit, "petit_piton_skirt", -12.0, 12.0, 10.0, 9.0, 7.0, forest2, rough=0.18, top=0.55)
    hill(kit, "gros_piton", 15.0, 20.0, 10.0, 6.0, 44.0, forest2, rough=0.1, top=0.14, power=1.3,
         cap=forest, cap_from=0.7)
    hill(kit, "gros_piton_skirt", 15.0, 20.0, 12.0, 6.5, 8.0, forest, rough=0.18, top=0.6)
    for (x, y, h) in ((-13.5, 7.0, 14.0), (16.0, 14.2, 18.0)):   # bare rock faces
        kit.prism("rock_face", [(x - 1.5, y - 0.2), (x + 1.5, y), (x + 1.0, y + 1.2), (x - 1.2, y + 1.0)], h, rock,
                  z=h * 0.6, top_scale=0.3)

    # the town on the beach: painted houses and a church tower
    kit.set_walls(["#F2C14E", "#7FC8C2", "#EE8F7B", "#B5D99C", "#F4EFE6", "#C6A6E0"])
    for (x, y, w, h) in ((10.5, -1.5, 5.0, 4.5), (16.0, -2.5, 5.0, 5.0), (16.0, 4.0, 5.0, 4.0)):
        kit.roofed(x, y, w, 5.0, h, roof="hip", roof_h=1.3, roof_mat=rnd.choice([M.red, M.roof, M.terracotta]))
    church = kit.mat("soufriere_church", "#E8E2D4", 0.8)
    kit.box("church", (22.5, 6.0, 0.0), (6.0, 9.0, 6.0), church, base=True)
    kit.gable("church_roof", (22.5, 6.0, 6.0), 9.4, 6.6, 2.6, M.red, rot=(0, 0, math.pi / 2))
    kit.box("church_tower", (22.5, 0.1, 0.0), (3.0, 3.0, 11.0), church, base=True)
    kit.cyl("church_spire", (22.5, 0.1, 11.0 + 1.6), 2.2, 3.2, M.red, 4, r2=0.0, rot=(0, 0, math.pi / 4))
    kit.opening("church_window", (22.5, -1.35, 7.0), 0.9, 2.0, 0.15, M.window_glow, pointed=False)

    # fishing boats on the sand and in the bay
    for (x, y, yaw, c) in ((-6.0, -8.0, 1.3, "#E63946"), (-3.0, -8.2, 1.5, "#F2C14E"), (0.5, -8.0, 1.7, "#2A9D8F"),
                           (4.0, -8.3, 1.4, "#3E78B8")):
        kit.boat(x, y, yaw, 4.5, c, cabin=False)
    kit.boat(-18.0, -16.0, 0.2, 7.0, "#F2F0EA")
    kit.boat(10.0, -19.0, -0.4, 9.0, "#F4F1E6")
    for (x, y) in ((-24, -8), (-9, -7), (9, -7.5), (13, -6), (24, -7), (11, 3), (11, 9)):
        kit.palm(x, y, rnd.uniform(0.95, 1.15))
    lamps(kit, ((-14, -6.5), (19, -6.0)), height=4.5)
