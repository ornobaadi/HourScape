"""Pisa: the Leaning Tower on the lawn of the Piazza dei Miracoli, the
Duomo beside it.

Proportions from memory of published figures, not verified this session:
~56 m tall, ~15.5 m across at the base, leaning ~4 degrees (to the south);
a ground storey with blind arcades, six open arcaded galleries, and a
narrower belfry on top; white and grey marble.
Scale: 1 unit = 1.7 m (tower 33 units)."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "pisa",
    "title": "Leaning Tower of Pisa",
    "places": ["pisa-it"],
    "lat": 43.7230,
    "lon": 10.3966,
    "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 19),
}

S = 1 / 1.7


def build(kit):
    M, rnd = kit.M, kit.rnd
    marble = kit.mat("pisa_marble", "#F1EDE4", 0.6)
    grey = kit.mat("pisa_grey", "#C9C3B6", 0.7)
    kit.set_walls(["#E9D9B8", "#F0E2C8", "#E2C6A0", "#D9B48C"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("lawn", (0, 0, 0), (52, 34, 0.08), kit.mat("miracoli_lawn", "#76B35C"), base=True)
    kit.box("path", (0, -11.5, 0.08), (40, 2.5, 0.04), M.plaza, base=True)

    tower(kit, 7.0, 2.0, marble, grey)
    duomo(kit, -11.0, 8.0, marble, grey)
    # the old wall along the back
    kit.box("city_wall", (0, 23.5, 0), (52, 1.6, 4.5), kit.mat("wall_stone", "#C9A57E"), base=True)
    for k in range(26):
        kit.box("merlon", (-25 + k * 2.0, 23.5, 4.5), (0.9, 1.6, 0.7), kit.mat("wall_stone", "#C9A57E"), base=True)
    for x in (-24, -21, 21, 24):
        for y in (-14, -8, -2):
            kit.tree(x, y, 0.75)
    lamps(kit, ((-14, -16.8), (2, -16.8), (16, -16.8)), height=4.0)
    kit.floodlight((15, -10, 0.5), (7, 2, 18), energy=14000, cone_deg=40)
    kit.floodlight((-2, -10, 0.5), (7, 2, 18), energy=9000, cone_deg=40)
    kit.floodlight((-6, -6, 0.5), (-11, 8, 6), energy=9000, cone_deg=60)
    traffic(kit, [(-14, 0, "#E8E4DA"), (-2, 1, "#C83A32", "bus"), (13, 0, "#3B4A5E")])


def tower(kit, x, y, marble, grey):
    # lean ~4 degrees towards the south (-Y), pivoting at the base
    e = kit.empty("LeaningTower", (x, y, 0), (math.radians(4.0), 0, 0))  # Rx(+4°): top moves to -Y (south)
    r = 15.5 * S / 2
    core = r * 0.78
    kit.cyl("base_step", (0, 0, 0.3), r + 0.5, 0.6, grey, 32, e)
    z = 0.6
    # ground storey: solid drum with tall blind arcades
    h0 = 11 * S
    kit.cyl("ground", (0, 0, z + h0 / 2), r, h0, marble, 32, e)
    n = 15
    for k in range(n):
        a = 2 * math.pi * k / n
        kit.cyl("pilaster", (math.cos(a) * r, math.sin(a) * r, z + h0 / 2), 0.25, h0, grey, 8, e)
        kit.arch("blind_arch", (math.cos(a + math.pi / n) * (r + 0.02), math.sin(a + math.pi / n) * (r + 0.02), z + h0 - 1.6),
                 2 * math.pi * r / n * 0.72, 0.18, 0.15, grey, e, rot=(0, 0, a + math.pi / n + math.pi / 2), segs=8)
    z += h0
    # six open galleries: inner core, a ring of 30 columns with arches, a floor band
    gh = 6.7 * S
    for g in range(6):
        kit.cyl("gallery_floor", (0, 0, z + 0.15), r + 0.25, 0.3, grey, 32, e)
        kit.cyl("gallery_core", (0, 0, z + gh / 2), core, gh, marble, 24, e)
        m = 30
        for k in range(m):
            a = 2 * math.pi * k / m
            kit.cyl("col", (math.cos(a) * (r - 0.15), math.sin(a) * (r - 0.15), z + 0.3 + (gh - 0.9) / 2), 0.11, gh - 0.9,
                    marble, 6, e)
        kit.lathe("arcade_band", [(r - 0.05, z + gh - 0.6), (r + 0.02, z + gh)], marble, 32, (0, 0, 0), e, caps=False)
        z += gh
    kit.cyl("top_floor", (0, 0, z + 0.15), r + 0.25, 0.3, grey, 32, e)
    z += 0.3
    # belfry: narrower, with its own arcade and the bell openings
    br = r * 0.62
    bh = 6.0 * S
    kit.cyl("belfry", (0, 0, z + bh / 2), br, bh, marble, 24, e)
    for k in range(6):
        a = 2 * math.pi * k / 6
        kit.box("bell_opening", (math.cos(a) * br, math.sin(a) * br, z + 0.8), (1.0, 0.25, bh - 1.4), kit.M.dark, e,
                base=True, rot=(0, 0, a + math.pi / 2))
    kit.cyl("belfry_cap", (0, 0, z + bh + 0.15), br + 0.25, 0.3, grey, 24, e)


def duomo(kit, x, y, marble, grey):
    """Romanesque cathedral: banded marble, arcaded facade, elliptical dome."""
    e = kit.empty("Duomo", (x, y, 0), (0, 0, math.radians(90)))
    kit.box("nave", (0, 0, 0), (26, 8, 9.5), marble, e, base=True)
    kit.gable("nave_roof", (0, 0, 9.5), 26, 8.4, 2.2, grey, e)
    kit.box("aisles", (0, 0, 0), (26, 13, 6.0), marble, e, base=True)
    kit.box("transept", (2.0, 0, 0), (7, 22, 8.0), marble, e, base=True)
    kit.gable("transept_roof", (2.0, 0, 8.0), 22, 7.4, 1.8, grey, e, rot=(0, 0, math.pi / 2))
    for z in range(1, 9, 2):  # grey banding
        kit.box("band", (0, 0, z), (26.1, 13.1, 0.25), grey, e, base=True)
    kit.cyl("drum", (2.0, 0, 11.0), 3.0, 2.2, marble, 16, e)
    kit.dome("dome", (2.0, 0, 12.1), 3.1, kit.mat("lead_dome", "#8A8F96", 0.5), h=3.4, segs=20, parent=e)
    # west facade (towards -X in the rotated frame) with tiers of small arcades
    f = kit.empty("facade", (-13.05, 0, 0), (0, 0, math.pi / 2), e)
    for tier in range(4):
        n = 9 - tier * 2
        w = 12 - tier * 2.6
        for k in range(n):
            kit.cyl("fcol", (-w / 2 + k * w / (n - 1), -0.2, 6.0 + tier * 1.4 + 0.6), 0.08, 1.2, marble, 6, f)
        kit.box("gallery", (0, 0, 6.0 + tier * 1.4), (w + 0.4, 0.3, 0.2), grey, f, base=True)
    for k in (-1, 0, 1):
        kit.opening("portal", (k * 3.6, 0.3, 0), 1.6 if k else 2.0, 3.6 if k else 4.2, 0.4, kit.M.dark, f, pointed=False)
