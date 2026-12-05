"""Tirana: Skanderbeg Square with the Et'hem Bey Mosque and Clock Tower.

Drawn from general knowledge of published photos, shapes and colours
only: the small domed Et'hem Bey Mosque with its arcaded porch and
slender minaret, the tall stone Clock Tower beside it with a clock
stage and a domed top, the bronze equestrian statue of Skanderbeg on
its plinth, and the huge stone-paved square around them. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "tirana",
    "national_of": "AL",
    "title": "Skanderbeg Square",
    "places": ["tirana-al"],
    "lat": 41.3275, "lon": 19.8187, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (1.0, 0, 11),
}


def build(kit):
    M = kit.M
    stone = kit.mat("tirana_stone", "#D8C9A8", 0.85)
    mosque = kit.mat("mosque_wall", "#E9DCC0", 0.85)
    lead = kit.mat("mosque_lead", "#7A8085", 0.5)
    bronze = kit.mat("skanderbeg_bronze", "#4F4434", 0.4)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("skanderbeg_square", (0, -1, 0), (52, 34, 0.06), kit.mat("square_stones", "#C9B9A0", 0.9), base=True)

    # the mosque
    mx, my = -6.0, 9.0
    kit.box("mosque_hall", (mx, my, 0.06), (10, 10, 7.0), mosque, base=True)
    kit.box("mosque_porch", (mx, my - 6.2, 0.06), (11, 2.6, 5.0), mosque, base=True)
    kit.prism("porch_roof", [(-5.7, -1.5), (5.7, -1.5), (5.7, 1.5), (-5.7, 1.5)], 1.0, lead,
              loc=(mx, my - 6.2, 5.06), top_scale=0.6)
    for i in range(4):
        kit.opening("porch_arch", (mx - 3.9 + i * 2.6, my - 7.45, 0.06), 1.6, 3.6, 0.12, M.window_glow)
    kit.cyl("mosque_drum", (mx, my, 7.06 + 0.6), 4.0, 1.2, mosque, 8, rot=(0, 0, math.pi / 8))
    kit.dome("mosque_dome", (mx, my, 8.26), 4.0, lead, h=3.4)
    kit.cyl("dome_finial", (mx, my, 11.66 + 0.6), 0.08, 1.2, M.gold, 6)
    kit.cyl("minaret", (mx + 6.0, my + 3.0, 0.06 + 9.0), 0.8, 18.0, mosque, 8)
    kit.cyl("minaret_balcony", (mx + 6.0, my + 3.0, 14.0), 1.25, 0.4, stone, 8)
    kit.cyl("minaret_cone", (mx + 6.0, my + 3.0, 18.06 + 1.8), 0.85, 3.6, lead, 8, r2=0.0)
    # the Clock Tower
    tx, ty = mx - 10.0, my + 2.0
    kit.box("clock_tower", (tx, ty, 0.06), (3.6, 3.6, 19.0), stone, base=True)
    kit.box("clock_stage", (tx, ty, 19.06), (4.2, 4.2, 3.4), stone, base=True)
    for (dx, dy, rot) in ((0, -2.12, 0), (2.12, 0, math.pi / 2)):
        kit.cyl("clock_face", (tx + dx, ty + dy, 20.8), 1.3, 0.12, kit.mat("clock_face", "#F4EFE2", 0.4), 16,
                rot=(math.pi / 2, 0, rot))
    kit.box("bell_stage", (tx, ty, 22.46), (3.4, 3.4, 2.2), stone, base=True)
    kit.opening("bell_arch", (tx, ty - 1.68, 22.66), 1.4, 1.8, 0.12, M.dark, pointed=False)
    kit.dome("tower_dome", (tx, ty, 24.66), 1.9, lead, h=2.2)
    kit.cyl("tower_finial", (tx, ty, 26.86 + 0.5), 0.07, 1.0, M.gold, 6)
    wash(kit, (mx - 4, my, 0), 24.0, 12.0, energy=1.0)
    # Skanderbeg on horseback
    sx_, sy_ = 7.0, -6.0
    kit.box("statue_plinth", (sx_, sy_, 0.06), (3.2, 5.0, 4.0), kit.mat("plinth_stone", "#8E877B", 0.7), base=True)
    z = 4.06
    kit.cyl("horse_body", (sx_, sy_, z + 1.9), 0.85, 3.6, bronze, 8, rot=(math.pi / 2, 0, 0))
    kit.beam("horse_neck", (sx_, sy_ - 1.7, z + 2.3), (sx_, sy_ - 2.5, z + 3.8), 0.65, bronze)
    kit.beam("horse_head", (sx_, sy_ - 2.5, z + 3.8), (sx_, sy_ - 3.3, z + 3.3), 0.5, bronze)
    for ly in (-1.3, 1.3):
        for lx in (-0.4, 0.4):
            kit.beam("horse_leg", (sx_ + lx, sy_ + ly, z + 1.5), (sx_ + lx, sy_ + ly, z), 0.32, bronze)
    kit.cyl("rider", (sx_, sy_ - 0.1, z + 3.4), 0.5, 2.0, bronze, 8, r2=0.35)
    kit.ico("rider_helmet", (sx_, sy_ - 0.1, z + 4.7), 0.42, bronze)
    kit.beam("rider_arm", (sx_ + 0.5, sy_ - 0.2, z + 3.8), (sx_ + 1.0, sy_ - 1.2, z + 4.4), 0.22, bronze)
    # buildings round the square
    for (x, y, w, d, h, col) in ((19, 6, 12, 16, 12, "#E9C46A"), (14, 18, 18, 7, 16, "#D98C7A"),
                                 (-21, -6, 8, 14, 11, "#F1E3B6")):
        kit.box("square_building", (x, y, 0), (w, d, h), kit.building_mat(f"tirana_{col}", col), base=True)
        for r in range(int(h // 3.2)):
            kit.box("sq_windows", (x, y - d / 2 - 0.02, 1.8 + r * 3.2), (w - 1.6, 0.12, 1.4), M.window_glow,
                    base=True)
    for x, y in ((-22, 14), (-14, -14), (0, -14), (14, -14)):
        kit.tree(x, y, 0.9)
    lamps(kit, ((-10, -16.5), (10, -16.5), (-2, -6), (16, -6)))
    traffic(kit, [(-15, 0, "#E7E2D6"), (3, 1, "#2B2D33"), (17, 0, "#E2B44C", "bus")])
