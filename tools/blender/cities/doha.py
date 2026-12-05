"""Doha: the Museum of Islamic Art on its own island off the Corniche:
pale limestone volumes stepping up to a central tower, a palm-lined
causeway, wooden dhows, and West Bay's towers across the water.

Checked against the Wikipedia photo this session (shape and colour
only): I. M. Pei (2008); cream limestone volumes stepping back and
turning as they rise to a central tower with small arched windows near
the top ("eyes"); a large arched entrance on the axis of a palm-lined
approach. Sizes not measured; the bay-side curtain wall is from memory. West Bay is shown generically, with a cylindrical tower with a
lattice skin and domed crown and a hyperboloid tower.
Rights: see PROVENANCE.md."""
import math

from cities._common import lamps, wash

CITY = {
    "id": "doha",
    "national_of": "QA",
    "title": "Museum of Islamic Art",
    "places": ["doha-qa"],
    "lat": 25.2948,
    "lon": 51.5393,
    "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 17),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    stone = kit.mat("mia_limestone", "#E8DDC6", 0.8)
    stone_sh = kit.mat("mia_limestone_sh", "#D6C8AC", 0.85)
    kit.set_walls(["#E5DAC4", "#D4D9DE", "#C9D2DA", "#E9E2D2"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)   # the Corniche
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    gulf = kit.mat("doha_bay", "#3F8FA8", 0.12)
    kit.box("bay", (0, 5.0, 0.07), (52, 42, 0.06), gulf, base=True)
    kit.box("corniche_walk", (0, -16.5, 0), (52, 3.0, 0.4), M.plaza, base=True)
    kit.box("island", (-1.0, 2.0, 0), (24, 22, 0.9), kit.mat("mia_paving", "#D9CFBC"), base=True)
    kit.box("causeway", (-1.0, -12.0, 0), (5.0, 7.0, 0.7), M.plaza, base=True)
    for y in (-14.5, -12.0, -9.5):
        for sx in (-1, 1):
            kit.palm(-1.0 + sx * 2.0, y, 0.8, lean=0.05)
    kit.box("fountain_pool", (-1.0, -6.4, 0.9), (8.0, 2.4, 0.08), M.water, base=True)

    museum(kit, -1.0, 4.0, stone, stone_sh)
    wash(kit, (-1.0, 4.0, 0.9), 16.0, 10.0, energy=0.8)

    # West Bay across the water
    glass = kit.mat("westbay_glass", "#7FA2BC", 0.2)
    kit.box("westbay_shore", (14.0, 22.0, 0), (24, 8, 0.9), M.plaza, base=True)
    doha_tower(kit, 13.0, 21.5)
    kit.lathe("tornado", [(2.4, 0.9), (1.7, 14.0), (2.6, 28.0)], glass, 24, (19.0, 22.5, 0))
    for x, w, h in [(7.0, 3.5, 20), (23.0, 3.5, 24), (9.0, 3.0, 14), (24.5, 2.5, 16)]:
        kit.box("westbay", (x, 24.0, 0.9), (w, 3.5, h), glass, base=True)
    # dhows on the bay
    for x, y, yaw in [(-17, -5, 0.3), (-20, 8, -0.4), (12, 0, 2.8), (17, 10, 3.3)]:
        dhow(kit, x, y, yaw)
    lamps(kit, ((-16, -16.5), (-6, -16.5), (6, -16.5), (16, -16.5)))
    for x, lane, col, kind in [(-15, 0, "#F2F0EA", "van"), (-3, 1, "#7A1F3D", "bus"), (10, 0, "#F2F0EA", "car"),
                               (20, 1, "#1E1F22", "car")]:
        kit.vehicle(x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, col, kind)


def chamfer(w, c):
    h = w / 2
    return [(-h + c, -h), (h - c, -h), (h, -h + c), (h, h - c), (h - c, h), (-h + c, h), (-h, h - c), (-h, -h + c)]


def museum(kit, x, y, stone, sh):
    e = kit.empty("MIA", (x, y, 0.9))
    kit.box("base", (0, 0, 0), (17, 15, 4.4), stone, e, base=True)
    kit.box("base_shadow_line", (0, 0, 4.4), (17.3, 15.3, 0.25), sh, e, base=True)
    kit.prism("tier2", chamfer(12.4, 2.6), 3.6, stone, z=4.65, parent=e)
    kit.prism("tier3", chamfer(9.0, 2.6), 3.0, stone, z=8.25, parent=e, rot=(0, 0, math.pi / 4))
    kit.box("tier4", (0, 0, 11.25), (6.2, 6.2, 2.6), stone, e, rot=(0, 0, 0), base=True)
    kit.prism("tier5", chamfer(4.6, 1.2), 2.2, stone, z=13.85, parent=e, rot=(0, 0, math.pi / 4))
    kit.dome("crown", (0, 0, 16.05), 1.7, stone, h=1.3, segs=24, parent=e)
    # the high window and the "eyes" of the central tower
    kit.opening("tower_window", (0, -3.0, 11.6), 1.0, 1.9, 0.15, kit.M.window_glow, e, pointed=False)
    for sx in (-1, 1):
        kit.opening("eye", (sx * 0.8, -2.35, 14.4), 0.45, 0.9, 0.15, kit.M.window_glow, e, pointed=True,
                    rot=(0, 0, 0))
    # entrance arch on the front, glass curtain wall on the bay side (+X)
    kit.opening("entrance", (0, -7.55, 0), 3.2, 3.8, 0.3, kit.M.dark, e, pointed=False)
    kit.box("curtain_wall", (8.55, 0, 0.3), (0.12, 9.0, 3.8), kit.M.window_glow, e, base=True)
    for k in range(7):
        kit.box("mullion", (8.62, -4.5 + k * 1.5, 0.3), (0.1, 0.12, 3.8), sh, e, base=True)


def doha_tower(kit, x, y):
    """Cylindrical tower with a lattice skin and a domed crown."""
    e = kit.empty("DohaTower", (x, y, 0.9))
    skin = kit.mat("dt_skin", "#9AA3AC", 0.35)
    kit.cyl("core", (0, 0, 15.0), 2.6, 30.0, kit.mat("dt_glass", "#56707F", 0.2), 24, e)
    for k in range(12):  # diagonal lattice suggestion
        a = 2 * math.pi * k / 12
        for j in range(5):
            z0, z1 = j * 6.0, j * 6.0 + 6.0
            a1 = a + (0.26 if j % 2 == 0 else -0.26)
            kit.beam("lattice", (math.cos(a) * 2.7, math.sin(a) * 2.7, z0), (math.cos(a1) * 2.7, math.sin(a1) * 2.7, z1),
                     0.14, skin, e)
    kit.dome("dt_dome", (0, 0, 30.0), 2.6, kit.mat("dt_dome", "#C9CED3", 0.3), h=2.2, segs=24, parent=e)
    kit.cyl("dt_spire", (0, 0, 33.4), 0.08, 2.4, kit.M.steel, 6, e)


def dhow(kit, x, y, yaw):
    wood = "#7A5534"
    b = kit.boat(x, y, yaw, 6.0, wood, cabin=False)
    kit.box("dhow_deckhouse", (-1.6, 0, 0.7), (1.6, 1.4, 0.8), kit.mat("dhow_house", "#E9E1CC", 0.7), b, base=True)
    kit.beam("dhow_mast", (0.4, 0, 0.7), (0.6, 0, 5.4), 0.12, kit.M.trunk, b)
    kit.beam("dhow_yard", (-1.6, 0, 3.2), (2.6, 0, 5.8), 0.08, kit.M.trunk, b)
