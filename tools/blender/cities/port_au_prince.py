"""Port-au-Prince: Le Marron Inconnu (Neg Mawon) on the Champ de Mars.

Drawn from general knowledge of published photos, shapes and colours
only: the bronze statue of an escaped slave kneeling on one leg with
his head thrown back, blowing a conch shell to call the uprising, a
broken chain at his ankle, raised on a stepped plinth; the open paved
Champ de Mars with palms, and a brightly painted tap-tap bus on the
road, painted houses behind. Statue enlarged for the tile. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "port_au_prince",
    "national_of": "HT",
    "title": "Le Marron Inconnu",
    "places": ["port-au-prince-ht"],
    "lat": 18.5434, "lon": -72.3378, "tz_hours": -5,
    "north_deg": 0.0,
    "ortho_scale": 84,
    "target": (1.0, 0, 7),
}


def build(kit):
    M = kit.M
    bronze = kit.mat("marron_bronze", "#3F3328", 0.35)
    plinth = kit.mat("plinth_stone", "#D9D2C2", 0.8)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("champ_de_mars", (0, -1, 0), (52, 34, 0.06), kit.mat("champ_paving", "#CFC6B4", 0.9), base=True)
    for sx in (-1, 1):
        kit.box("lawn", (sx * 15, 0, 0.06), (14, 24, 0.1), M.grass, base=True)
    kit.cyl("plaza_ring", (0, 0, 0.1), 11.0, 0.1, M.stone, 40)

    # the stepped plinth
    for i, (r, h) in enumerate(((13.0, 0.6), (11.6, 0.6), (10.2, 0.6))):
        kit.box("plinth_step", (0, 0, 0.15 + i * 0.6), (r, r, h), plinth, base=True)
    kit.box("plinth", (0, 0, 1.95), (6.0, 10.0, 3.2), plinth, base=True)
    z = 5.15
    # the figure, about twice life size, kneeling on his right knee, facing -Y
    s = 2.6
    kit.beam("thigh_back", (0.7 * s, 0.4 * s, z + 0.35 * s), (0.6 * s, -0.3 * s, z + 1.2 * s), 0.55 * s, bronze)
    kit.beam("shin_back", (0.7 * s, 0.4 * s, z + 0.3 * s), (0.7 * s, 1.2 * s, z + 0.25 * s), 0.45 * s, bronze)
    kit.beam("thigh_front", (-0.5 * s, -0.3 * s, z + 1.2 * s), (-0.6 * s, -1.4 * s, z + 1.15 * s), 0.55 * s, bronze)
    kit.beam("shin_front", (-0.6 * s, -1.4 * s, z + 1.15 * s), (-0.6 * s, -1.5 * s, z), 0.45 * s, bronze)
    kit.box("foot_front", (-0.6 * s, -1.75 * s, z), (0.4 * s, 0.8 * s, 0.25 * s), bronze, base=True)
    kit.cyl("chain_link", (-0.6 * s, -1.5 * s, z + 0.35 * s), 0.3 * s, 0.12 * s, M.iron, 8)
    # torso leaning back, chest open
    kit.beam("torso", (0, -0.2 * s, z + 1.2 * s), (0, 0.3 * s, z + 2.9 * s), 1.0 * s, bronze, d=0.7 * s)
    kit.ico("head", (0, 0.55 * s, z + 3.45 * s), 0.38 * s, bronze)
    # left arm up holding the conch to the lips, right arm back holding a machete
    kit.beam("arm_left", (-0.5 * s, 0.3 * s, z + 2.7 * s), (-0.35 * s, 0.1 * s, z + 3.6 * s), 0.28 * s, bronze)
    kit.ico("conch", (-0.1 * s, 0.3 * s, z + 3.85 * s), 0.35 * s, kit.mat("conch_bronze", "#4A3B2C", 0.35),
            squash=1.6)
    kit.beam("arm_right", (0.55 * s, 0.3 * s, z + 2.7 * s), (1.2 * s, 0.9 * s, z + 1.8 * s), 0.28 * s, bronze)
    kit.beam("machete", (1.2 * s, 0.9 * s, z + 1.8 * s), (1.5 * s, 1.6 * s, z + 1.0 * s), 0.14 * s, bronze,
             d=0.04 * s)
    wash(kit, (0, 0, z), 10.0, 5.0, energy=0.9)

    for x, y in ((-21, -10), (-21, -2), (-21, 6), (21, -10), (21, -2), (21, 6), (-9, 12), (9, 12)):
        kit.palm(x, y, 1.0)
    kit.set_walls(["#F2C94C", "#7FB8D6", "#E58E73", "#9BCB8B", "#F4EFE6"])
    kit.roofed_row(-25.5, 25.5, 21.8, 6.5, (6.5, 9.5), roof="hip", roof_h=2.2, roof_mat=M.terracotta)
    for x in (-18, -6, 6, 18):
        kit.tree(x, 15.5, 1.0)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-8, 8), (8, 8)))
    traffic(kit, [(-13, 0, "#D63A3A", "van", {"top": "#F2C31B"}), (2, 1, "#2B2D33"), (16, 0, "#2E7DD1", "van")])
