"""Bern: the Zytglogge clock tower on Kramgasse.

Reference: Wikipedia (Zytglogge; 6 Dec 2026) and general knowledge of
published photos, shapes and colours only: a tall square medieval gate
tower of ochre sandstone with a gateway through its foot, a large
gilded clock face high on the front and the astronomical clock below it,
a steep red-tiled spire roof with a small open bell turret on top;
arcaded sandstone houses with red roofs down both sides of the old-town
street, a painted fountain column, a red tram. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "bern",
    "national_of": "CH",
    "title": "Zytglogge",
    "places": ["bern-ch"],
    "lat": 46.948, "lon": 7.4475, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (1.0, 0, 13),
}


def clock(kit, x, y, z, r, face, ring, hands):
    kit.cyl("clock_ring", (x, y, z), r + 0.3, 0.12, ring, 24, rot=(math.pi / 2, 0, 0))
    kit.cyl("clock_face", (x, y - 0.08, z), r, 0.12, face, 24, rot=(math.pi / 2, 0, 0))
    kit.beam("clock_hand", (x, y - 0.2, z), (x + r * 0.45, y - 0.2, z + r * 0.45), 0.18, hands, d=0.06)
    kit.beam("clock_hand", (x, y - 0.22, z), (x, y - 0.22, z + r * 0.8), 0.14, hands, d=0.06)


def build(kit):
    M = kit.M
    sand = kit.mat("bern_sandstone", "#C9B07A", 0.85)
    ochre = kit.mat("tower_ochre", "#D7B56E", 0.8)
    tile = kit.mat("bern_tile", "#A2452F", 0.8)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("kramgasse", (0, -3, 0), (12, 30, 0.06), kit.mat("cobbles", "#9E978C", 0.9), base=True)

    # the tower
    tx, ty = 0.0, 8.0
    kit.box("tower", (tx, ty, 0), (8.0, 8.0, 25.0), ochre, base=True)
    kit.box("tower_quoins", (tx, ty, 0), (8.3, 8.3, 1.2), sand, base=True)
    kit.opening("gateway", (tx, ty - 3.9, 0.0), 4.2, 6.5, 0.16, M.dark, pointed=False)
    kit.opening("gateway_back", (tx, ty + 4.35, 0.0), 4.2, 6.5, 0.4, M.dark, pointed=False)
    clock(kit, tx, ty - 4.0, 17.0, 2.3, kit.mat("clock_blue", "#2D4A86", 0.5), M.gold, M.gold)
    kit.cyl("astro_clock", (tx, ty - 4.05, 10.5), 1.5, 0.12, kit.mat("astro_face", "#1F2E55", 0.5), 24,
            rot=(math.pi / 2, 0, 0))
    kit.cyl("astro_ring", (tx, ty - 4.12, 10.5), 1.1, 0.06, M.gold, 24, rot=(math.pi / 2, 0, 0))
    for z in (13.6, 21.0):
        kit.box("tower_window", (tx, ty - 4.02, z), (1.0, 0.15, 1.6), M.window_glow, base=True)
    kit.box("tower_gallery", (tx, ty, 24.4), (8.8, 8.8, 1.2), sand, base=True)
    kit.cyl("tower_roof", (tx, ty, 25.6 + 4.5), 6.6, 9.0, tile, 4, r2=0.6, rot=(0, 0, math.pi / 4))
    kit.box("bell_turret", (tx, ty, 34.1), (1.6, 1.6, 2.2), kit.mat("turret_wood", "#6E4A2E", 0.8), base=True)
    kit.cyl("turret_cap", (tx, ty, 36.3 + 1.0), 1.4, 2.0, tile, 4, r2=0.0, rot=(0, 0, math.pi / 4))
    kit.ico("turret_ball", (tx, ty, 38.5), 0.35, M.gold)
    wash(kit, (tx, ty, 0), 36.0, 6.0, energy=0.55)

    # arcaded houses down both sides of the street
    for sx in (-1, 1):
        y = -16.0
        for d in (6.0, 5.5, 6.5, 5.0, 6.0, 6.0):
            x = sx * 9.5
            h = kit.rnd.uniform(9.5, 12.0)
            kit.box("house", (x, y + d / 2, 0), (7.0, d - 0.3, h), sand, base=True)
            kit.gable("house_roof", (x, y + d / 2, h), d - 0.1, 7.6, 3.0, tile, rot=(0, 0, math.pi / 2))
            kit.box("arcade_shadow", (x - sx * 3.45, y + d / 2, 0.0), (0.2, d - 1.2, 3.6), M.dark, base=True)
            for z in (5.2, 8.0):
                kit.box("house_window", (x - sx * 3.52, y + d / 2, z), (0.12, d * 0.55, 1.2), M.window_glow, base=True)
            y += d
            if y > 18:
                break
    # the fountain column with its painted figure
    kit.cyl("fountain_basin", (0, -8.0, 0.4), 1.8, 0.8, sand, 8)
    kit.cyl("fountain_column", (0, -8.0, 3.0), 0.35, 4.4, sand, 8)
    kit.cyl("fountain_figure", (0, -8.0, 5.9), 0.45, 1.6, kit.mat("figure_paint", "#B8322A", 0.6), 8, r2=0.3)
    kit.ico("figure_head", (0, -8.0, 6.95), 0.3, M.gold)
    lamps(kit, ((-4.5, -16.5), (4.5, -16.5)))
    traffic(kit, [(-6, 0, "#C8202B", "tram"), (16, 1, "#2B2D33")])
