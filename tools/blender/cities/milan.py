"""Milan: the Duomo (Milan Cathedral), 1386-1965, on Piazza del Duomo.

Checked against a Wikipedia photo (5 Dec 2026), shapes and colours only:
pinkish-white Candoglia marble; a broad, stepped gabled west front divided
by six tall buttresses that end in spired pinnacles, five doorways, tall
windows; a forest of pinnacles along the nave roof; the slender crossing
spire carrying the gilded Madonnina (published 108.5 m). Facade published
~ 61 m wide. 1 unit = 2.4 m; nave shortened."""
import math

from cities._common import lamps, side_blocks, traffic, wash

CITY = {
    "id": "milan",
    "title": "Milan Cathedral",
    "places": ["milan-it"],
    "lat": 45.4642, "lon": 9.1916, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 16),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    marble = kit.mat("candoglia_marble", "#EFE6DD", 0.6)
    shade = kit.mat("duomo_shade", "#CFC4B8", 0.7)
    kit.set_walls(["#E3C79A", "#D9A77C", "#E8D7B8", "#C98E6A", "#EAE1CF"])
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("piazza", (0, -8, 0), (40, 20, 0.06), kit.mat("piazza_grey", "#BDB6AA"), base=True)
    side_blocks(kit, roof="hip", y0=-16.0, y1=20.0, h=(9.0, 11.0), roof_h=1.6, roof_mat=M.terracotta)

    duomo(kit, 0.0, 3.0, marble, shade)
    wash(kit, (0.0, 3.0, 0.0), 16.0, 5.0, energy=0.35)   # floods inside the side blocks, not behind them
    kit.box("statue_plinth", (0, -11, 0), (2.4, 4.0, 2.2), shade, base=True)  # Vittorio Emanuele II
    kit.box("statue", (0, -11, 2.2), (0.9, 2.4, 2.0), kit.mat("bronze", "#4D5A4E", 0.5), base=True)
    lamps(kit, ((-14, -16.5), (14, -16.5), (-14, -2), (14, -2)))
    traffic(kit, [(-14, 0, "#F2C230", "tram"), (8, 1, "#E8E4DA"), (16, 0, "#2A2D33")])


def spire(kit, x, y, z, h, r, mat, parent=None):
    """A pinnacle: a slim shaft, then a needle, a statue-dot at the tip."""
    kit.cyl("pinnacle_shaft", (x, y, z + h * 0.3), r, h * 0.6, mat, 8, parent)
    kit.cyl("pinnacle_needle", (x, y, z + h * 0.6 + h * 0.2), r * 0.9, h * 0.4, mat, 8, parent, r2=0.0)


def duomo(kit, x, y, marble, shade):
    e = kit.empty("Duomo", (x, y, 0))
    W, L = 22.0, 24.0
    # nave and aisles behind the facade, low pitched roofs
    kit.box("nave", (0, L / 2, 0), (W, L, 10.0), marble, e, base=True)
    kit.box("clerestory", (0, L / 2, 10.0), (9.0, L, 3.0), marble, e, base=True)
    kit.gable("nave_roof", (0, L / 2, 13.0), L, 9.4, 1.6, shade, e, rot=(0, 0, math.pi / 2))
    for k in range(9):  # tall windows on the visible flank
        kit.opening("flank_window", (W / 2 - 0.25, 2.5 + k * 2.4, 2.5), 1.1, 6.0, 0.32, kit.M.dark, e,
                    rot=(0, 0, math.pi / 2))
    for k in range(10):  # the forest of pinnacles along both roof edges
        py = 1.5 + k * 2.4
        for sx in (-1, 1):
            spire(kit, sx * (W / 2 - 0.4), py, 10.0, 4.5, 0.28, marble, e)
            spire(kit, sx * 4.7, py, 13.0, 3.2, 0.22, marble, e)
    # the stepped gabled west front, as one slab
    front = [(-W / 2, 0), (W / 2, 0), (W / 2, 10.5), (6.0, 12.5), (6.0, 13.5), (0.0, 17.0), (-6.0, 13.5),
             (-6.0, 12.5), (-W / 2, 10.5)]
    holder = kit.empty("facade", (0, 0.6, 0), parent=e)
    kit.prism("facade", front, 1.4, marble, parent=holder, rot=(math.pi / 2, 0, 0))
    # six buttresses rising into spires
    for bx, top in [(-10.6, 10.5), (-6.3, 13.5), (-2.1, 15.5), (2.1, 15.5), (6.3, 13.5), (10.6, 10.5)]:
        kit.box("buttress", (bx, -0.95, 0), (1.0, 0.9, top + 1.0), marble, e, base=True)
        spire(kit, bx, -0.95, top + 1.0, 5.0, 0.38, marble, e)
    # doors and windows
    for dx, w, h in [(0, 2.8, 6.0), (-4.2, 1.8, 4.6), (4.2, 1.8, 4.6), (-8.4, 1.6, 4.0), (8.4, 1.6, 4.0)]:
        kit.opening("door", (dx, -0.8 + 0.3, 0), w, h, 0.38, kit.M.dark, e, pointed=False)
    for dx in (-4.2, 4.2, -8.4, 8.4):
        kit.opening("window", (dx, -0.8 + 0.3, 6.4), 1.2, 3.0, 0.38, kit.M.dark, e)
    kit.opening("rose", (0, -0.8 + 0.3, 8.0), 2.2, 4.6, 0.38, kit.M.dark, e)
    # crossing: octagonal lantern and the main spire with the Madonnina
    cy = L * 0.72
    kit.cyl("tiburio", (0, cy, 13.0 + 2.5), 3.0, 5.0, marble, 8, e, r2=2.6)
    for k in range(8):
        a = 2 * math.pi * k / 8
        spire(kit, math.cos(a) * 2.9, cy + math.sin(a) * 2.9, 15.0, 4.0, 0.22, marble, e)
    kit.cyl("main_spire", (0, cy, 18.0 + 5.5), 0.9, 11.0, marble, 8, e, r2=0.35)
    kit.cyl("main_needle", (0, cy, 29.0 + 2.0), 0.35, 4.0, marble, 8, e, r2=0.08)
    kit.cyl("madonnina", (0, cy, 33.4), 0.22, 1.2, kit.M.gold, 8, e, r2=0.1)
    kit.ico("madonnina_head", (0, cy, 34.1), 0.16, kit.M.gold, e)
