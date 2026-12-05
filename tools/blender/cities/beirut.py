"""Beirut: the Raouche Pigeon Rocks off the Corniche.

Drawn from general knowledge of published photos, shapes and colours
only: two great limestone sea stacks standing just off the cliffs of
western Beirut, the larger pierced by a natural arch, honey-coloured
rock with green scrub on the top; the cliff edge with the railings of
the Corniche and a row of tall white apartment blocks behind.
1 unit = 1.5 m."""
import math


CITY = {
    "id": "beirut",
    "national_of": "LB",
    "title": "Pigeon Rocks",
    "places": ["beirut-lb"],
    "lat": 33.8900, "lon": 35.4706, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (1.0, 0, 9),
}


def crag(kit, x, y, z, rx, ry, h, mat, rnd, lumps=7):
    """A rough rock column built from squashed lumps stacked upward."""
    kit.prism("crag_core", [(x - rx, y - ry), (x + rx, y - ry * 0.8), (x + rx * 0.9, y + ry), (x - rx * 0.8, y + ry * 0.9)],
              h, mat, z=z, top_scale=0.75)
    for i in range(lumps):
        t = i / max(1, lumps - 1)
        kit.ico("crag_lump", (x + rnd.uniform(-rx, rx) * 0.6, y + rnd.uniform(-ry, ry) * 0.6, z + h * t),
                (rx + ry) * 0.42 * (1.0 - 0.25 * t), mat, squash=0.8)


def build(kit):
    M = kit.M
    rnd = kit.rnd
    rock = kit.mat("raouche_rock", "#CDB07E", 0.95)
    rock_dark = kit.mat("raouche_rock_dark", "#AE8F62", 0.95)
    scrub = kit.mat("rock_scrub", "#6E8A4A", 0.9)
    kit.diorama(52)
    kit.box("sea", (0, -9.0, 0.0), (52, 34, 0.1), kit.mat("med_sea", "#2F7FA8", 0.12), base=True)
    # the cliff and the Corniche on top
    kit.box("cliff", (0, 16.0, 0.0), (52, 20, 9.0), rock_dark, base=True)
    for i in range(9):
        kit.ico("cliff_lump", (-24 + i * 6.0, 6.4, rnd.uniform(1.5, 6.5)), rnd.uniform(2.2, 3.2), rock_dark, squash=0.9)
    kit.box("corniche", (0, 8.6, 9.0), (52, 3.4, 0.2), M.stone, base=True)
    kit.box("corniche_rail", (0, 7.0, 9.2), (52, 0.12, 0.9), M.iron, base=True)
    kit.box("corniche_road", (0, 12.4, 9.0), (52, 4.6, 0.08), M.road, base=True)
    for k in range(5):   # the white apartment blocks
        x = -21 + k * 10.5
        h = rnd.uniform(14, 24)
        b = kit.building_mat(f"beirut_block_{k}", rnd.choice(["#F1EEE6", "#E6DED0", "#EDE7DB"]))
        kit.box("apartments", (x, 21.0, 9.0), (8.4, 8, h), b, base=True)
        for z in range(int(h // 3)):
            kit.box("balcony", (x, 16.9, 9.0 + 2.0 + z * 3.0), (8.0, 0.4, 0.25), M.stone, base=True)
            kit.box("block_windows", (x, 16.97, 9.0 + 2.6 + z * 3.0), (6.6, 0.1, 1.3), M.window_glow, base=True)
    # the two stacks
    big = (-4.0, -6.0)
    crag(kit, big[0] - 6.0, big[1], 0.0, 3.6, 4.2, 14.0, rock, rnd)
    crag(kit, big[0] + 6.0, big[1] + 0.5, 0.0, 3.4, 4.0, 15.5, rock, rnd)
    kit.arch("rock_arch", (big[0], big[1], 7.0), 6.0, 4.4, 7.0, rock, segs=12)
    kit.ico("arch_crown", (big[0], big[1], 13.5), 4.0, rock, squash=0.55)
    kit.ico("scrub_top", (big[0] + 1.5, big[1], 15.6), 2.6, scrub, squash=0.3)
    small = (12.0, -10.0)
    crag(kit, small[0], small[1], 0.0, 2.6, 2.8, 9.0, rock, rnd, lumps=5)
    kit.ico("scrub_top", (small[0], small[1], 9.4), 1.6, scrub, squash=0.3)
    for (x, y) in ((-16, -14), (4, -17), (19, -2)):
        kit.ico("sea_rock", (x, y, 0.1), 1.2, rock_dark, squash=0.5)
    kit.boat(-14, -16, 0.4, 6.0)
    kit.boat(4, -19, 2.8, 5.0, "#E8D44D")
    for x in (-16, 0, 16):   # the Corniche lamps, up on the cliff
        kit.cyl("pole", (x, 8.2, 9.0 + 2.0), 0.1, 4.0, M.pole, 8)
        kit.ico("bulb", (x, 8.2, 13.2), 0.35, M.bulb)
    for x, lane, col in ((-12, 0, "#E7E2D6"), (8, 1, "#2B2D33")):
        kit.vehicle(x, 11.2 if lane == 0 else 13.6, 0 if lane == 0 else math.pi, col, z=9.0)
