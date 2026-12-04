"""Bengaluru: Vidhana Soudha, the neo-Dravidian granite seat of the
Karnataka legislature: a long arcaded facade, the grand staircase and
twelve-column portico, the central dome and its smaller corner domes.
Rain trees, yellow-and-green autos.

Checked against the Wikipedia photo this session (shape only; it was a
night photo, lit in colours): a very long facade of arched windows in
rows, a projecting central block with a columned portico, a large dome
on a drum crowned by a finial at the centre, smaller domes at the
corners of the central block and at the ends. From memory, not
verified: granite, ~46 m to the top of the dome, finished 1956.
Scale: about 1 unit = 4.4 m, length compressed to fit the tile."""
import math

from cities._common import lamps, three_wheeler, wash

CITY = {
    "id": "bengaluru",
    "title": "Vidhana Soudha",
    "places": ["bengaluru-in", "bangalore-in"],
    "lat": 12.9791,
    "lon": 77.5913,
    "tz_hours": 5.5,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 15),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    granite = kit.mat("vs_granite", "#D2CBBE", 0.85)
    granite_sh = kit.mat("vs_granite_sh", "#B9B1A3", 0.85)
    dome_mat = kit.mat("vs_dome", "#CFC7B7", 0.7)
    kit.set_walls(["#E6DCC9", "#D9CBB0", "#CBD6CC", "#E4D2C2"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("lawn_path", (0, -12.0, 0), (8, 11, 0.06), M.plaza, base=True)

    soudha(kit, 0.0, 3.0, granite, granite_sh, dome_mat)
    wash(kit, (0.0, 3.0, 0.0), 18.0, 20.0, energy=1.0)

    for x, y in [(-22, -13), (-15, -14), (14, -14), (22, -13), (-23, 15), (23, 15)]:
        kit.tree(x, y, rnd.uniform(1.2, 1.45))   # rain trees
    for x in (-8, 8):
        kit.palm(x, -15.0, 0.8)
    lamps(kit, ((-14, -16.5), (0, -16.5), (14, -16.5), (-5, -8), (5, -8)))
    for x, lane in [(-15, 0), (-4, 1), (10, 1)]:
        three_wheeler(kit, x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, "#2E8B45", "#E9C335")
    kit.vehicle(2, -21.2, 0, "#C8322A", "bus")
    kit.vehicle(20, -21.2, 0, "#E8E4DA", "car")


def soudha(kit, x, y, granite, sh, dome_mat):
    e = kit.empty("VidhanaSoudha", (x, y, 0))
    W, D = 44.0, 12.0
    kit.box("terrace", (0, 0, 0), (W + 1.6, D + 2.0, 1.2), sh, e, base=True)
    kit.box("wings", (0, 0, 1.2), (W, D, 8.4), granite, e, base=True)
    kit.box("wing_cornice", (0, 0, 9.6), (W + 0.4, D + 0.4, 0.5), sh, e, base=True)
    kit.box("wing_parapet", (0, 0, 10.1), (W, D, 0.7), granite, e, base=True)
    # three rows of arched windows on the wings
    for row, z0 in enumerate((1.9, 4.6, 7.2)):
        for k in range(15):
            wx = -W / 2 + 1.6 + k * (W - 3.2) / 14
            if abs(wx) < 8.5:
                continue
            kit.opening("win", (wx, -D / 2 + 0.25, z0), 1.0, 2.0 if row < 2 else 1.6, 0.35, kit.M.window_glow, e,
                        pointed=False)
    # the projecting central block with the portico
    C = 15.0
    kit.box("centre", (0, -1.5, 1.2), (C, D + 3.0, 11.0), granite, e, base=True)
    kit.box("centre_cornice", (0, -1.5, 12.2), (C + 0.5, D + 3.5, 0.6), sh, e, base=True)
    front = -D / 2 - 3.0
    # grand staircase
    for k in range(6):
        kit.box("stair", (0, front - 3.6 + k * 0.6, 0), (11.0, 0.6, 0.2 + k * 0.2), sh, e, base=True)
    # twelve columns
    for k in range(12):
        cx = -C / 2 + 1.0 + k * (C - 2.0) / 11
        kit.cyl("column", (cx, front - 0.5, 1.2 + 4.4), 0.38, 8.8, granite, 16, e)
        kit.box("capital", (cx, front - 0.5, 9.9), (0.95, 0.95, 0.4), sh, e, base=True)
    kit.box("entablature", (0, front - 0.5, 10.3), (C, 1.4, 1.2), granite, e, base=True)
    kit.box("inscription", (0, front - 1.22, 10.5), (C * 0.7, 0.05, 0.7), sh, e, base=True)
    kit.box("portico_back", (0, front + 0.9, 1.2), (C - 0.5, 0.2, 9.0), kit.M.window_glow, e, base=True)
    # the central dome on a drum, finial
    kit.box("dome_base", (0, 0, 12.8), (8.4, 8.4, 1.4), granite, e, base=True)
    kit.cyl("drum", (0, 0, 14.2 + 1.2), 3.4, 2.4, granite, 24, e)
    for k in range(12):
        a = 2 * math.pi * (k + 0.5) / 12
        kit.cyl("drum_col", (math.cos(a) * 3.55, math.sin(a) * 3.55, 15.4), 0.16, 2.4, sh, 8, e)
    dome_prof = [(3.7, 16.6), (3.9, 17.4), (3.7, 18.6), (3.1, 19.8), (2.2, 20.7), (1.1, 21.3), (0.3, 21.6), (0, 21.7)]
    kit.lathe("dome", dome_prof, dome_mat, 28, (0, 0, 0), e)
    kit.cyl("lantern", (0, 0, 22.1), 0.5, 0.8, granite, 12, e)
    kit.lathe("kalasha", [(0.35, 22.5), (0.55, 22.9), (0.35, 23.4), (0.12, 24.2), (0, 24.6)], kit.M.gold, 12,
              (0, 0, 0), e)
    # smaller domes: corners of the centre block and the wing ends
    for sx in (-1, 1):
        for cy in (-1, 1):
            px, py = sx * (C / 2 - 1.2), -1.5 + cy * ((D + 3.0) / 2 - 1.2)
            small_dome(kit, e, px, py, 12.8, 1.2, granite, dome_mat)
        small_dome(kit, e, sx * (W / 2 - 1.6), -D / 2 + 1.6, 10.8, 1.1, granite, dome_mat)
        small_dome(kit, e, sx * (W / 2 - 1.6), D / 2 - 1.6, 10.8, 1.1, granite, dome_mat)


def small_dome(kit, parent, x, y, z, r, granite, dome_mat):
    for k in range(4):  # open pavilion of four pillars
        a = math.pi / 4 + k * math.pi / 2
        kit.box("chhatri_col", (x + math.cos(a) * r * 0.8, y + math.sin(a) * r * 0.8, z), (0.22, 0.22, 1.4), granite,
                parent, base=True)
    kit.box("chhatri_slab", (x, y, z + 1.4), (r * 2.2, r * 2.2, 0.25), granite, parent, base=True)
    kit.lathe("chhatri_dome", [(r, z + 1.65), (r * 1.02, z + 2.0), (r * 0.75, z + 2.6), (r * 0.3, z + 3.0), (0, z + 3.2)],
              dome_mat, 16, (0, 0, 0), parent)
    kit.cyl("chhatri_finial", (x, y, z + 3.5), 0.06, 0.6, kit.M.gold, 6, parent)
