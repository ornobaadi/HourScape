"""Munich: the Frauenkirche (Cathedral of Our Dear Lady), 1468-1488.

Checked against a Wikipedia photo (5 Dec 2026), shapes and colours only:
a plain red-brick late-Gothic hall church under one enormous, steep roof
of red tiles; two square west towers (published ~ 99 m) whose tops turn
octagonal and carry green copper domes shaped like tall rounded caps
(the "Welsch Hauben"), each with a small lantern; tall narrow windows
along the flanks; the old town's red roofs around it. 1 unit = 3 m."""
import math

from cities._common import lamps, side_blocks, traffic, wash

CITY = {
    "id": "munich",
    "title": "Frauenkirche",
    "places": ["munich-de"],
    "lat": 48.1386, "lon": 11.5736, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (2.5, 0, 16),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    brick = kit.mat("frauen_brick", "#A85A43", 0.9)
    brick_dark = kit.mat("frauen_brick_dark", "#8C4A38", 0.9)
    tiles = kit.mat("frauen_roof", "#B65A3A", 0.8)
    copper = M.verdigris
    kit.set_walls(["#EADFC8", "#E3C99B", "#F1E8D8", "#D8B48C", "#E8D3C2"])
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("frauenplatz", (0, -6, 0), (34, 22, 0.06), kit.mat("munich_paving", "#C9BFAE"), base=True)
    side_blocks(kit, roof="gable", y0=-16.0, y1=20.0, h=(8.0, 10.0), roof_h=3.2, roof_mat=M.terracotta)

    church(kit, 0.0, 3.0, brick, brick_dark, tiles, copper)
    wash(kit, (0.0, 3.0, 0.0), 22.0, 10.0, energy=0.35)
    for x, y in [(-14, -12), (14, -12), (-14, -2), (14, -2)]:
        kit.tree(x, y, 0.85)
    lamps(kit, ((-10, -16.5), (10, -16.5)))
    traffic(kit, [(-15, 0, "#1F5FA8", "tram"), (6, 1, "#E8E4DA"), (16, 0, "#2A2D33")])


def church(kit, x, y, brick, dark, tiles, copper):
    e = kit.empty("Frauenkirche", (x, y, 0))
    W, L, H = 15.0, 22.0, 11.0
    ny = 2.0  # nave starts behind the towers' front
    kit.box("nave", (0, ny + L / 2, 0), (W, L, H), brick, e, base=True)
    kit.gable("roof", (0, ny + L / 2, H), W + 0.8, L + 0.4, 12.5, tiles, e, rot=(0, 0, math.pi / 2))
    for k in range(7):  # tall narrow windows along the visible flank
        kit.opening("flank_window", (W / 2 - 0.25, ny + 2.5 + k * 3.0, 2.5), 1.0, 6.8, 0.32, kit.M.dark, e,
                    rot=(0, 0, math.pi / 2))
        kit.box("buttress", (W / 2 + 0.3, ny + 1.0 + k * 3.0, 0), (0.6, 0.7, H - 1.0), dark, e, base=True)
    # chancel apse at the far end
    kit.cyl("apse", (0, ny + L, H / 2), W / 2 - 0.5, H, brick, 10, e)
    kit.cyl("apse_roof", (0, ny + L, H + 3.5), W / 2, 7.0, tiles, 10, e, r2=0.4)
    # the two west towers
    for sx in (-1, 1):
        tx = sx * 4.6
        kit.box("tower", (tx, 0, 0), (5.6, 5.6, 25.0), brick, e, base=True)
        for z in (14.0, 19.0):
            kit.opening("tower_window", (tx, -2.8 + 0.25, z), 1.0, 3.2, 0.33, kit.M.dark, e)
        kit.box("tower_band", (tx, 0, 22.0), (5.8, 5.8, 0.4), dark, e, base=True)
        kit.cyl("octagon", (tx, 0, 25.0 + 1.6), 2.9, 3.2, brick, 8, e)
        # the copper cap: wide at the base, a rounded tall bulb, a small lantern
        prof = [(2.7, 0), (2.9, 0.8), (2.85, 2.0), (2.5, 3.2), (1.9, 4.2), (1.0, 4.9), (0.5, 5.2)]
        kit.lathe("copper_cap", prof, copper, 16, (tx, 0, 28.2), e)
        kit.cyl("lantern", (tx, 0, 33.4 + 0.6), 0.5, 1.2, copper, 8, e)
        kit.cyl("lantern_spike", (tx, 0, 34.6 + 0.6), 0.25, 1.2, copper, 8, e, r2=0.0)
        kit.ico("ball", (tx, 0, 35.9), 0.22, kit.M.gold, e)
    # the west front between the towers, with the main door
    kit.box("west_front", (0, 0.6, 0), (3.6, 4.4, H + 2.0), brick, e, base=True)
    kit.opening("door", (0, -1.6 + 0.3, 0), 2.0, 4.0, 0.38, kit.M.dark, e)
    kit.opening("west_window", (0, -1.6 + 0.3, 5.0), 1.4, 6.0, 0.38, kit.M.dark, e)
