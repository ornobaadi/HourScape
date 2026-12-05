"""Luxembourg: the Adolphe Bridge over the Petrusse valley.

Checked against Wikipedia (Adolphe Bridge; 6 Dec 2026), shapes and
colours only: a pale grey sandstone road bridge whose one great round
arch leaps the green Petrusse valley between the old town and the Bourbon
plateau, small open arches over each haunch, a balustrade along the deck;
the old town on the cliff behind with the three slim black spires of the
Notre-Dame cathedral and the turreted State Savings Bank by the bridge
head. The valley is narrowed to fit the tile. 1 unit = 1.5 m."""
import math

CITY = {
    "id": "luxembourg",
    "national_of": "LU",
    "title": "Adolphe Bridge",
    "places": ["luxembourg-lu"],
    "lat": 49.6081, "lon": 6.1275, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 0, 9),
}

TOP = 13.1     # plateau height; the deck runs level with it
SPRING = 0.5   # the great arch springs just above the valley floor
V = 11.0       # half-width of the valley


def raised_lamp(kit, x, y, z):
    kit.cyl("pole", (x, y, z + 2.0), 0.1, 4.0, kit.M.pole, 8)
    kit.ico("bulb", (x, y, z + 4.2), 0.35, kit.M.bulb)


def raised_tree(kit, x, y, z, s=0.85):
    kit.cyl("trunk", (x, y, z + 1.0 * s), 0.22 * s, 2.0 * s, kit.M.trunk, 6)
    kit.ico("leaves", (x, y, z + 3.2 * s), kit.rnd.uniform(1.6, 2.0) * s, kit.rnd.choice(kit.M.leaves), squash=1.1)


def build(kit):
    M, rnd = kit.M, kit.rnd
    stone = kit.mat("adolphe_stone", "#CFC8B8", 0.85)
    stone_dk = kit.mat("adolphe_stone_dk", "#B5AD9C", 0.9)
    cliff = kit.mat("petrusse_cliff", "#9E9585", 0.95)
    slate = kit.mat("lux_slate", "#3B4048", 0.6)
    wall = kit.mat("cathedral_wall", "#D4C9B2", 0.8)
    bank = kit.mat("bank_stone", "#D9CDB4", 0.8)
    kit.diorama(52)

    # the two plateaus with cliff faces, the green valley between them
    for sx in (-1, 1):
        kit.box("plateau", (sx * (V + 7.5), 0, 0), (15.0, 52, TOP), cliff, base=True)
        kit.box("plateau_top", (sx * (V + 7.5), 0, TOP), (15.0, 52, 0.12), M.grass, base=True)
        kit.box("boulevard", (sx * (V + 7.5), 0, TOP + 0.12), (15.0, 6.4, 0.06), M.road, base=True)
    kit.box("stream", (2.5, 0, 0), (2.4, 52, 0.08), M.water, base=True)
    kit.box("valley_path", (-6.5, 0, 0), (1.4, 52, 0.06), M.plaza, base=True)
    for x, y in ((-8.5, -19), (7.0, -12), (-8.5, 10), (7.0, 16), (-8.0, 22)):
        kit.tree(x, y, rnd.uniform(0.75, 0.9))

    # the great arch (radius 10, ring 1.8), the open spandrels over its haunches,
    # the deck and balustrade; spandrel bottoms sit inside the arch ring
    kit.arch("great_arch", (0, 0, SPRING), 2 * (V - 1.0), 1.8, 6.4, stone)
    for sx in (-1, 1):
        kit.box("abutment", (sx * (V - 0.3), 0, 0), (1.4, 6.4, TOP), stone_dk, base=True)
        kit.box("spandrel_a", (sx * 5.75, 0, 9.6), (2.5, 6.0, 12.3 - 9.6), stone, base=True)
        kit.box("spandrel_b", (sx * 7.8, 0, 7.8), (1.6, 6.0, 12.3 - 7.8), stone, base=True)
        kit.box("spandrel_c", (sx * 9.3, 0, 6.0), (1.4, 6.0, 12.3 - 6.0), stone, base=True)
        kit.opening("spandrel_arch", (sx * 7.8, 3.1, 8.6), 1.1, 2.6, 6.2, M.dark, pointed=False)
        kit.opening("spandrel_arch", (sx * 9.3, 3.1, 7.0), 1.0, 2.4, 6.2, M.dark, pointed=False)
    kit.box("crown_infill", (0, 0, 10.8), (9.0, 6.0, 12.3 - 10.8), stone, base=True)
    kit.box("deck", (0, 0, 12.3), (2 * V + 2.0, 7.2, 0.86), stone_dk, base=True)
    kit.box("deck_road", (0, 0, 13.16), (2 * V + 2.0, 4.6, 0.06), M.road, base=True)
    for sy in (-1, 1):
        kit.box("balustrade", (0, sy * 3.3, 13.16), (2 * V + 1.0, 0.5, 1.0), stone, base=True)
    for sx in (-1, 1):   # the stone pylons at the bridge heads
        for sy in (-1, 1):
            kit.box("bridge_pylon", (sx * (V + 0.6), sy * 3.4, 13.16), (1.3, 1.1, 2.6), stone_dk, base=True)
        raised_lamp(kit, sx * (V + 3.5), -4.2, TOP + 0.12)
    kit.vehicle(-4.0, -1.0, 0, "#E7E2D6", z=13.22)
    kit.vehicle(5.0, 1.0, math.pi, "#2B2D33", z=13.22)
    kit.vehicle(-19.0, -1.4, 0, "#C9302C", "bus", z=TOP + 0.18)

    # the State Savings Bank by the left bridge head: towered, slate-roofed
    bx, by = -18.5, 11.0
    kit.box("savings_bank", (bx, by, TOP), (9.0, 6.0, 7.0), bank, base=True)
    kit.prism("bank_roof", [(-4.5, -3), (4.5, -3), (4.5, 3), (-4.5, 3)], 2.6, slate, loc=(bx, by, TOP + 7.0),
              top_scale=0.5)
    kit.box("bank_tower", (bx + 3.2, by - 2.2, TOP), (2.6, 2.6, 13.0), bank, base=True)
    kit.cyl("bank_spire", (bx + 3.2, by - 2.2, TOP + 15.2), 1.9, 4.4, slate, 4, r2=0.0, rot=(0, 0, math.pi / 4))
    for r in range(2):
        kit.box("bank_windows", (bx - 0.8, by - 3.05, TOP + 1.6 + r * 2.6), (6.0, 0.12, 1.2), M.window_glow,
                base=True)

    # the old town on the right cliff: the cathedral and its three black spires
    cx, cy = 18.5, 15.0
    kit.box("cathedral", (cx, cy, TOP), (6.0, 12.0, 8.0), wall, base=True)
    kit.gable("cathedral_roof", (cx, cy, TOP + 8.0), 12.4, 6.4, 3.0, slate, rot=(0, 0, math.pi / 2))
    for (sx, sy, h) in ((0, -7.0, 15.0), (-2.0, 7.0, 11.0), (2.0, 7.0, 11.0)):
        kit.box("spire_tower", (cx + sx, cy + sy, TOP), (2.2, 2.2, h * 0.55), wall, base=True)
        kit.cyl("spire", (cx + sx, cy + sy, TOP + h * 0.55 + (h * 0.45 + 1.2) / 2 - 0.1), 0.9, h * 0.45 + 1.2,
                slate, 8, r2=0.0)
    for r in range(2):
        kit.box("cathedral_windows", (cx - 3.05, cy, TOP + 2.0 + r * 3.0), (0.12, 8.0, 1.4), M.window_glow,
                base=True)

    # houses along the cliff tops toward the front
    for sx in (-1, 1):
        for k, y in enumerate((-20.5, -13.5, -7.0)):
            x = sx * (18.5 + (k % 2) * 1.0)
            h = rnd.uniform(5.5, 7.5)
            kit.box("house", (x, y, TOP), (7.0, 5.2, h), rnd.choice(M.buildings), base=True)
            kit.prism("house_roof", [(-3.5, -2.6), (3.5, -2.6), (3.5, 2.6), (-3.5, 2.6)], 1.8, slate,
                      loc=(x, y, TOP + h), top_scale=0.7)
    for x, y in ((-12.8, 20.0), (-12.8, -16.0), (12.8, -16.0), (12.8, 6.0), (23.5, 23.0)):
        raised_tree(kit, x, y, TOP + 0.12)

    kit.lamp(-5.0, -15.0, height=4.5)
    kit.lamp(-5.0, 14.0, height=4.5)
