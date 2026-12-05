"""Bishkek: Ala-Too Square with the Manas monument.

Reference: Wikipedia (Ala-Too Square; 6 Dec 2026) and general knowledge
of published photos, shapes and colours only: the white marble cube of
the State Historical Museum with its tall dark-glass recessed front,
the bronze equestrian statue of the epic hero Manas on a red granite
plinth before it, a very tall flagpole with the red flag, and the
broad paved square with flower beds; the Tian Shan in the far
distance. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "bishkek",
    "national_of": "KG",
    "title": "Ala-Too Square",
    "places": ["bishkek-kg"],
    "lat": 42.8765, "lon": 74.6036, "tz_hours": 6,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (1.0, 0, 10),
}


def build(kit):
    M = kit.M
    marble = kit.mat("museum_marble", "#F1EFE9", 0.55)
    glass = kit.mat("museum_glass", "#3D4C5A", 0.25, "#FFC878", 2.0, night=True)
    granite = kit.mat("red_granite", "#8A3E35", 0.5)
    bronze = kit.mat("manas_bronze", "#4E4030", 0.4)
    red = kit.mat("flag_red", "#D3242C", 0.7)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("ala_too_square", (0, -1, 0), (52, 34, 0.06), kit.mat("square_paving", "#CFC7BA", 0.9), base=True)
    for sx in (-1, 1):
        kit.box("flower_bed", (sx * 14, -11, 0.06), (12, 4, 0.3), kit.mat("flowers", "#C8463E", 0.8), base=True)
        kit.box("lawn", (sx * 14, -11, 0.06), (13, 5, 0.2), M.grass, base=True)

    # the museum
    mx, my = 0.0, 11.0
    kit.box("museum_podium", (mx, my, 0.06), (30, 16, 1.4), marble, base=True)
    kit.box("museum", (mx, my + 0.5, 1.46), (24, 13, 10.0), marble, base=True)
    kit.box("museum_recess", (mx, my - 5.9, 1.46), (14, 0.4, 9.0), glass, base=True)
    for i in range(7):
        kit.box("recess_fin", (mx - 6.0 + i * 2.0, my - 6.12, 1.46), (0.3, 0.3, 9.0), marble, base=True)
    kit.box("museum_cornice", (mx, my + 0.5, 11.46), (24.6, 13.6, 0.8), marble, base=True)
    for i in range(5):
        kit.box("podium_step", (mx, my - 8.3 - i * 0.5, 0.06), (16, 0.5, 1.4 - i * 0.28), marble, base=True)
    wash(kit, (mx, my, 0), 13.0, 14.0, energy=0.9)
    # Manas on horseback
    sx_, sy_ = 0.0, -4.0
    kit.box("manas_plinth", (sx_, sy_, 0.06), (3.6, 5.6, 4.6), granite, base=True)
    z = 4.66
    kit.cyl("horse_body", (sx_, sy_, z + 2.2), 0.95, 4.0, bronze, 8, rot=(math.pi / 2 - 0.25, 0, 0))
    kit.beam("horse_neck", (sx_, sy_ - 1.8, z + 2.8), (sx_, sy_ - 2.6, z + 4.4), 0.7, bronze)
    kit.beam("horse_head", (sx_, sy_ - 2.6, z + 4.4), (sx_, sy_ - 3.4, z + 3.9), 0.55, bronze)
    for lx in (-0.45, 0.45):
        kit.beam("horse_hind_leg", (sx_ + lx, sy_ + 1.4, z + 1.8), (sx_ + lx, sy_ + 1.6, z), 0.36, bronze)
        kit.beam("horse_fore_leg", (sx_ + lx, sy_ - 1.5, z + 2.2), (sx_ + lx, sy_ - 1.7, z), 0.36, bronze)
    kit.cyl("manas", (sx_, sy_ - 0.1, z + 3.9), 0.55, 2.2, bronze, 8, r2=0.38)
    kit.ico("manas_helmet", (sx_, sy_ - 0.1, z + 5.35), 0.45, bronze)
    kit.beam("manas_sword", (sx_ + 0.6, sy_ - 0.3, z + 4.4), (sx_ + 1.3, sy_ - 1.2, z + 6.2), 0.18, M.steel)
    kit.cyl("manas_cloak", (sx_, sy_ + 0.5, z + 3.6), 0.6, 1.6, bronze, 8, r2=0.2,
            rot=(0.5, 0, 0))
    # the flagpole
    kit.cyl("flagpole", (-11.0, 0.0, 0.06 + 13.0), 0.18, 26.0, M.steel, 8)
    kit.box("flag", (-9.5, 0.0, 23.5), (3.0, 0.1, 2.0), red, base=True)
    kit.ico("flag_sun", (-9.5, -0.08, 24.5), 0.45, kit.mat("flag_sun", "#F4C430", 0.5), squash=0.15)
    # the Tian Shan on the skyline, kept inside the tile
    snow = kit.mat("snow", "#F1F3F5", 0.6)
    for (x, h) in ((-20, 9.0), (-10, 12.0), (2, 10.0), (13, 13.0), (22, 9.5)):
        kit.cyl("mountain", (x, 21.5, h / 2), 4.4, h, kit.mat("mountain_blue", "#7D8FA6", 0.9), 6, r2=0.4)
        kit.cyl("mountain_snow", (x, 21.5, h - 1.0), 1.9, 2.0, snow, 6, r2=0.4)
    for x in (-20, -14, 14, 20):
        kit.tree(x, 3, 1.0)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-8, -6), (8, -6)))
    traffic(kit, [(-15, 0, "#E7E2D6"), (3, 1, "#2B2D33"), (17, 0, "#E2B44C", "bus")])
