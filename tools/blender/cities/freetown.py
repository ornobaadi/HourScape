"""Freetown: St John's Maroon Church under the hills.

Drawn from general knowledge of published photos, shapes and colours
only: St John's Maroon Church (1820s) on Siaka Stevens Street, built by
the Jamaican Maroons who settled Freetown, a small white church with a
square bell tower on its front, round-headed windows, a red roof;
around it Freetown's old two-storey board houses (Krio houses) with
verandas, painted in bright colours with corrugated roofs; the steep
green hills of the Freetown peninsula behind, covered with houses.
1 unit = 1.2 m."""
import math

from cities._common import hill, hill_z, lamps, traffic, wash

CITY = {
    "id": "freetown",
    "national_of": "SL",
    "title": "St John's Maroon Church",
    "places": ["freetown-sl"],
    "lat": 8.4840, "lon": -13.2350, "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 4, 10),
}


def board_house(kit, x, y, w, h, wall, roofm):
    stone = kit.mat("krio_stone", "#9A8F80", 0.9)
    kit.box("krio_base", (x, y, 0.06), (w, 5.0, 2.6), stone, base=True)
    kit.box("krio_upper", (x, y, 2.66), (w, 5.0, h - 2.6), wall, base=True)
    kit.box("veranda", (x, y - 3.1, 2.66), (w, 1.2, 0.2), wall, base=True)
    for k in range(int(w // 1.8) + 1):
        kit.box("veranda_post", (x - w / 2 + 0.2 + k * (w - 0.4) / int(w // 1.8), y - 3.6, 2.86), (0.12, 0.12, 2.2),
                kit.mat("post_white", "#F2EFE6", 0.6), base=True)
    kit.gable("krio_roof", (x, y - 0.6, h + 0.06), w + 0.4, 6.4, 2.2, roofm)
    for k in range(int(w // 2.2)):
        kit.box("window", (x - w / 2 + 1.2 + k * 2.2, y - 2.53, 3.4), (0.9, 0.1, 1.6), kit.M.window_glow, base=True)


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("maroon_white", "#EFEBE2", 0.7)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("churchyard", (0, -7.0, 0), (16.0, 14.0, 0.06), M.plaza, base=True)
    green = kit.mat("sl_hills", "#3F7D42", 0.95)
    HX, HY, HRX, HRY, HH = 0.0, 24.0, 32.0, 10.0, 22.0
    hill(kit, "peninsula_hills", HX, HY, HRX, HRY, HH, green, rough=0.1, top=0.25)

    fy, L, W, H = 0.0, 14.0, 8.0, 6.0
    kit.box("nave", (0, fy + L / 2, 0.06), (W, L, H), white, base=True)
    kit.gable("nave_roof", (0, fy + L / 2, 0.06 + H), L + 0.4, W + 0.8, 3.0, M.red, rot=(0, 0, math.pi / 2))
    for k in range(4):
        kit.opening("window", (W / 2 - 0.05, fy + 3.0 + k * 3.0, 1.8), 1.0, 2.6, 0.2, M.window_glow,
                    rot=(0, 0, math.pi / 2), pointed=False)
    tx, ty = 0.0, fy - 1.4
    kit.box("tower", (tx, ty, 0.06), (3.4, 3.0, 11.0), white, base=True)
    kit.opening("door", (tx, ty - 1.45, 0.06), 1.6, 3.0, 0.2, M.window_glow, pointed=False)
    kit.opening("tower_window", (tx, ty - 1.45, 5.0), 0.9, 1.8, 0.15, M.window_glow, pointed=False)
    kit.opening("belfry", (tx, ty - 1.45, 8.2), 1.0, 1.8, 0.15, M.dark, pointed=False)
    kit.box("tower_cornice", (tx, ty, 11.06), (3.8, 3.4, 0.4), white, base=True)
    kit.prism("tower_roof", [(-1.9, -1.7), (1.9, -1.7), (1.9, 1.7), (-1.9, 1.7)], 2.4, M.red, loc=(tx, ty, 11.46),
              top_scale=0.1)
    kit.cyl("cross", (tx, ty, 14.4), 0.07, 1.0, M.iron, 6)

    walls = [kit.mat(f"krio_{c}", c, 0.8) for c in ("#E9C46A", "#83C5BE", "#F4A261", "#E5E5D8", "#C77DFF",
                                                     "#7FB069")]
    roofs = [kit.mat("zinc", "#8E949B", 0.5), kit.mat("rust_zinc", "#9E5A3C", 0.7), M.red]
    for (x, y, w, h) in ((-19.0, -9.0, 9.0, 6.5), (-10.5, -9.0, 6.0, 6.0), (10.5, -9.0, 6.0, 6.5),
                         (19.0, -9.0, 9.0, 6.0), (-18.0, 3.0, 10.0, 7.0), (18.0, 3.0, 10.0, 6.5)):
        board_house(kit, x, y, w, h, rnd.choice(walls), rnd.choice(roofs))
    # houses climbing the hills
    for k in range(22):
        x = rnd.uniform(-22, 22)
        y = rnd.uniform(15.5, 23.0)
        z = hill_z(HX, HY, HRX, HRY, HH, x, y, top=0.25) - 0.6
        if z < 0:
            z = 0.0
        e = kit.empty("hill_house", (x, y, z))
        kit.box("house", (0, 0, 0), (2.6, 2.4, 2.4), rnd.choice(walls), e, base=True)
        kit.prism("house_roof", [(-1.5, -1.4), (1.5, -1.4), (1.5, 1.4), (-1.5, 1.4)], 0.8, rnd.choice(roofs),
                  loc=(0, 0, 2.4), top_scale=0.3, parent=e)
    for (x, y) in ((-7, -13), (7, -13), (-12, 11), (12, 11)):
        kit.tree(x, y, rnd.uniform(1.1, 1.3))
    wash(kit, (0, fy, 0.06), 14.0, 8.0, energy=0.22)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-4, -6), (4, -6)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#E8C547", "van"), (10, 0, "#2B2D33"), (21, 1, "#3E9E5B")])
