"""São Paulo: MASP on Avenida Paulista: Lina Bo Bardi's glass box hung
from two red beams on four red pillars, the free plaza (vão livre)
underneath, Paulista's towers behind.

Checked against the Wikipedia photo this session (shape and colour only):
two bright red portal beams run the full length on top of the box, each
on a red pillar at either end; the box is dark glass between concrete
floor edges; the plaza below is open. From memory, not verified: ~74 m
free span, the box raised ~8 m. Scale: 1 unit = 2.0 m (heights kept).
Rights: Lina Bo Bardi (d. 1992), see PROVENANCE.md."""
import math

from cities._common import lamps, wash

CITY = {
    "id": "sao_paulo",
    "title": "MASP",
    "places": ["sao-paulo-br"],
    "lat": -23.5614,
    "lon": -46.6559,
    "tz_hours": -3,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 17),
}

S = 1 / 2.0


def build(kit):
    M, rnd = kit.M, kit.rnd
    red = kit.mat("masp_red", "#C9232B", 0.5)
    concrete = kit.mat("masp_concrete", "#9C9A94", 0.85)
    glass = kit.mat("masp_glass", "#2E3A42", 0.15, "#FFD7A0", 1.4, night=True)
    kit.set_walls(["#D5D8DC", "#C2C8CF", "#E1DCD2", "#B8C0C8", "#CDD2C6"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)   # Avenida Paulista
    kit.box("footpath", (0, -18.6, 0), (52, 1.8, 0.18), M.stone, base=True)
    kit.box("belvedere", (0, -5.5, 0), (46, 24, 0.08), kit.mat("masp_paving", "#B9B4AA"), base=True)
    kit.box("cycle_lane", (0, -19.9, 0.06), (52, 0.8, 0.02), kit.mat("ciclovia", "#B5453B"), base=True)

    masp(kit, 0.5, -5.0, red, concrete, glass)
    wash(kit, (0.5, -5.0, 0.0), 10.0, 18.0, energy=0.7)

    # Paulista's towers behind and at the sides
    for x0, w, h in [(-23, 7, 34), (-15, 6, 26), (-8, 7, 40), (0, 6, 30), (7, 7, 44), (15, 6, 28), (22, 6, 36)]:
        kit.building(x0 + w / 2 - 1, 17.5 + rnd.uniform(-1, 1), w, 7.0, h, rooftop_tank=0.3, stair_room=0.6)
    for y0 in (-14, -7, 0):
        kit.building(23.5, y0 + 3, 4.5, 6.0, rnd.uniform(16, 30), rooftop_tank=0.3, stair_room=0.4)
    # Trianon park across the avenue edge: dense trees on the left
    for _ in range(9):
        kit.tree(rnd.uniform(-24, -21), rnd.uniform(-15, 10), rnd.uniform(1.0, 1.3))
    lamps(kit, ((-14, -16.8), (2, -16.8), (16, -16.8)))
    for x, lane, col, kind in [(-16, 0, "#F2C230", "taxi"), (-5, 1, "#2B6BB5", "bus"), (8, 0, "#E8E4DA", "car"),
                               (18, 1, "#1E1F22", "car")]:
        kit.vehicle(x, -21.4 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, col, kind)


def masp(kit, x, y, red, concrete, glass):
    e = kit.empty("MASP", (x, y, 0))
    L, W = 74 * S, 28 * S
    free, box_h = 8.2 * S * 1.2, 10.0 * S * 1.15
    z0 = free
    # the hung box: concrete floor edges, dark glass between
    kit.box("box_floor", (0, 0, z0), (L - 2.0, W, 0.7), concrete, e, base=True)
    kit.box("box_glass", (0, 0, z0 + 0.7), (L - 2.2, W - 0.3, box_h - 1.4), glass, e, base=True)
    kit.box("mid_slab", (0, 0, z0 + box_h / 2), (L - 2.0, W + 0.05, 0.35), concrete, e, base=True)
    kit.box("box_roof", (0, 0, z0 + box_h - 0.7), (L - 2.0, W, 0.7), concrete, e, base=True)
    for k in range(int(L / 1.5)):  # mullions
        mx = -L / 2 + 1.6 + k * 1.5
        kit.box("mullion", (mx, -W / 2 + 0.1, z0 + 0.7), (0.08, 0.1, box_h - 1.4), concrete, e, base=True)
    # the two red portals: a beam along each long side, on pillars at both ends
    top = z0 + box_h
    for sy in (-1, 1):
        kit.box("beam", (0, sy * (W / 2 - 0.9), top - 0.2), (L + 1.6, 1.8, 2.2), red, e, base=True)
        for sx in (-1, 1):
            kit.box("pillar", (sx * (L / 2 + 0.1), sy * (W / 2 - 0.9), 0), (1.8, 1.8, top + 2.0), red, e, base=True)
    # the lower floor sunk below the plaza: a glass pavilion entrance and stairs
    kit.box("stair_block", (L / 2 - 4.0, -W / 2 + 1.0, 0), (3.0, 2.0, 1.0), concrete, e, base=True)
    kit.box("entrance", (-L / 2 + 5.0, 0, 0), (4.0, 3.0, 2.6), glass, e, base=True)
