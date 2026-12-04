"""Athens: the Parthenon on the Acropolis rock, the Erechtheion beside it,
white houses with terracotta roofs and olive trees below.

Proportions from memory of published figures, not verified this session:
stylobate ~69.5 x 30.9 m, 8 x 17 Doric columns ~10.4 m tall and ~1.9 m
across, entablature ~3.3 m, low pediments at the ends; the roof is gone.
Scale: 1 unit = 2.6 m (temple), the rock compressed."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "athens",
    "title": "Parthenon",
    "places": ["athens-gr"],
    "lat": 37.9715,
    "lon": 23.7267,
    "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}

S = 1 / 2.6


def build(kit):
    M, rnd = kit.M, kit.rnd
    marble = kit.mat("pentelic", "#EDE2CC", 0.75)
    weathered = kit.mat("pentelic_weathered", "#D9C9AA", 0.8)
    rock = kit.mat("acropolis_rock", "#B9A07C", 0.95)
    rock2 = kit.mat("acropolis_rock2", "#A68C68", 0.95)
    kit.set_walls(["#F2EEE6", "#EDE6D8", "#F4F0E8", "#E8DCC8"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # the Acropolis: a cliff-sided plateau
    rock_pts = [(-20, -6), (-8, -10), (10, -10), (21, -5), (22, 9), (12, 15), (-12, 15), (-21, 8)]
    kit.prism("acropolis", rock_pts, 4.0, rock, top_scale=0.97)
    kit.prism("acropolis_top", [(x * 0.96, y * 0.96 + 0.4) for x, y in rock_pts], 2.2, rock2, z=4.0, top_scale=0.96)
    for k in range(14):  # crags along the cliff foot
        a = 2 * math.pi * k / 14
        kit.ico("crag", (math.cos(a) * 19, 2.5 + math.sin(a) * 11, 1.0), rnd.uniform(1.6, 2.6), rock2, squash=0.7)
    kit.box("plateau", (0, 2.5, 6.2), (36, 20, 0.08), kit.mat("plateau", "#D8CBB0"), base=True)

    parthenon(kit, 1.5, 4.0, 6.3, marble, weathered)
    erechtheion(kit, -12.5, 7.0, 6.3, marble)
    kit.box("propylaea", (-17.0, -1.0, 6.3), (4, 8, 3.6), weathered, base=True)
    for k in range(5):
        kit.cyl("prop_col", (-15.0, -3.6 + k * 1.3, 6.3 + 1.6), 0.28, 3.2, marble, 10)

    # the city below: white houses, terracotta roofs, olive trees
    for (x0, x1, y) in [(-25.5, 25.5, -14.0)]:
        x = x0
        while x < x1 - 1:
            w = rnd.uniform(3.6, 5.0)
            kit.roofed(x + w / 2, y + rnd.uniform(-0.8, 0.8), w - 0.3, 4.2, rnd.uniform(3.0, 5.0), "hip", roof_h=1.0,
                       roof_mat=M.terracotta)
            x += w
    olive = kit.mat("olive", "#7E8E5A")
    for x, y in [(-23, 18), (-16, 20), (18, 19), (23, 14), (24, -6), (-24, -8)]:
        kit.cyl("trunk", (x, y, 0.9), 0.25, 1.8, M.trunk, segs=6)
        kit.ico("olive", (x, y, 2.4), 1.5, olive, squash=0.7)
    lamps(kit, ((-14, -17.5), (2, -17.5), (16, -17.5)), height=4.0)
    for sx in (-1, 1):
        kit.floodlight((1.5 + sx * 14, -12, 0.6), (1.5, 4, 9), energy=16000, cone_deg=45)
    traffic(kit, [(-15, 0, "#F2C230", "taxi"), (-2, 1, "#E8E4DA"), (12, 0, "#2E62B5", "bus")])


def parthenon(kit, x, y, z, marble, weathered):
    e = kit.empty("Parthenon", (x, y, z))
    L, W = 69.5 * S, 30.9 * S
    for i in range(3):  # the three-step crepidoma
        kit.box("step", (0, 0, i * 0.3), (L + 1.4 - i * 0.5, W + 1.4 - i * 0.5, 0.3), marble, e, base=True)
    z0 = 0.9
    h = 10.4 * S
    r = 1.9 * S / 2
    nx, ny = 17, 8
    for i in range(nx):
        for j in range(ny):
            if 0 < i < nx - 1 and 0 < j < ny - 1:
                continue
            cx = -L / 2 + 0.55 + i * (L - 1.1) / (nx - 1)
            cy = -W / 2 + 0.55 + j * (W - 1.1) / (ny - 1)
            mat = weathered if (i + j) % 5 == 0 else marble
            kit.cyl("column", (cx, cy, z0 + h / 2), r, h, mat, 12, e, r2=r * 0.8)  # entasis/taper
            kit.box("capital", (cx, cy, z0 + h), (r * 2.6, r * 2.6, 0.22), marble, e, base=True)
    # cella walls (ruined: lower at the west end), inner porch columns
    kit.box("cella", (0.6, 0, z0), (L - 7.0, W - 5.2, h * 0.92), weathered, e, base=True)
    kit.box("cella_break", (-L / 2 + 6.0, 0, z0 + h * 0.5), (3.0, W - 5.0, h * 0.5), kit.M.dark, e, base=True)
    ze = z0 + h + 0.22
    kit.box("architrave", (0, 0, ze), (L - 0.2, W - 0.2, 0.55), marble, e, base=True)
    kit.box("frieze", (0, 0, ze + 0.55), (L - 0.2, W - 0.2, 0.5), weathered, e, base=True)
    for k in range(int(L / 0.62)):  # triglyphs along the long sides
        for fy in (-1, 1):
            kit.box("triglyph", (-L / 2 + 0.35 + k * 0.62, fy * (W / 2 - 0.08), ze + 0.58), (0.2, 0.06, 0.44), marble, e,
                    base=True)
    kit.box("cornice", (0, 0, ze + 1.05), (L + 0.2, W + 0.2, 0.25), marble, e, base=True)
    # roof is gone: the long sides are open; pediments stand at both ends
    kit.box("roof_void", (0, 0, ze + 1.0), (L - 1.6, W - 1.6, 0.35), kit.M.dark, e, base=True)
    for fx in (-1, 1):
        kit.gable("pediment", (fx * (L / 2 - 0.4), 0, ze + 1.3), 0.8, W + 0.2, 1.9, marble, e, rot=(0, 0, math.pi / 2))
        kit.gable("pediment_back", (fx * (L / 2 - 0.4), 0, ze + 1.3), 0.6, W - 0.6, 1.6, weathered, e,
                  rot=(0, 0, math.pi / 2))


def erechtheion(kit, x, y, z, marble):
    e = kit.empty("Erechtheion", (x, y, z))
    kit.box("body", (0, 0, 0), (7.5, 4.0, 3.2), marble, e, base=True)
    kit.gable("roof", (0, 0, 3.2), 7.7, 4.2, 0.8, marble, e)
    for k in range(6):  # the east porch columns
        kit.cyl("col", (4.2, -1.7 + k * 0.68, 1.6), 0.18, 3.2, marble, 8, e)
    # the Porch of the Caryatids on the south side
    kit.box("porch_base", (-1.5, -2.9, 0), (3.2, 1.8, 0.9), marble, e, base=True)
    for i in range(4):
        for j in range(2):
            kit.cyl("caryatid", (-2.7 + i * 0.8, -3.4 + j * 0.8, 0.9 + 0.8), 0.17, 1.6, marble, 8, e, r2=0.12)
    kit.box("porch_roof", (-1.5, -2.9, 2.5), (3.4, 2.0, 0.35), marble, e, base=True)
