"""Tunis: the Al-Zaytuna Mosque in the medina.

Checked against Wikipedia (Al-Zaytuna Mosque; 5 Dec 2026), shapes and
colours only: a great 9th-century mosque at the heart of the medina;
its square minaret (rebuilt 1894) in golden ochre stone with
pale limestone patterned panels, a gallery and a small green-tiled
pavilion top; a courtyard of white marble ringed by arcades of slender
columns; a ribbed dome over the prayer hall; the white flat-roofed
medina round it with blue doors and shutters. 1 unit = 1.5 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "tunis",
    "national_of": "TN",
    "title": "Al-Zaytuna Mosque",
    "places": ["tunis-tn"],
    "lat": 36.7978, "lon": 10.1714, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.0, 0, 12),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    ochre = kit.mat("zaytuna_ochre", "#D6A866", 0.8)
    lime = kit.mat("zaytuna_lime", "#EFE6D2", 0.75)
    white = kit.mat("medina_white", "#F4F2EC", 0.8)
    blue = kit.mat("medina_blue", "#2F6FA8", 0.5)
    green = kit.mat("zaytuna_green", "#3F7F5F", 0.45)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("medina_lane", (0, -14.0, 0), (52, 6, 0.08), M.plaza, base=True)
    # the mosque enclosure: courtyard with arcades, prayer hall at the back
    kit.box("mosque_wall", (2, 2, 0), (26, 20, 4.0), lime, base=True)
    kit.box("courtyard", (2, -1, 4.0), (22, 12, 0.05), kit.mat("zaytuna_marble", "#F4F1EA", 0.5), base=True)
    for x in range(-6, 13, 2):
        kit.opening("arcade", (x, -8.05, 0.3), 1.2, 3.0, 0.2, M.window_glow, pointed=False)
    kit.box("prayer_hall", (2, 9.0, 0), (26, 8, 6.0), lime, base=True)
    kit.cyl("hall_drum", (2, 9.0, 6.0 + 0.8), 2.4, 1.6, lime, 16)
    kit.dome("hall_dome", (2, 9.0, 7.6), 2.4, lime, h=2.4)
    for k in range(16):   # ribs on the dome
        import math
        a = 2 * math.pi * k / 16
        kit.beam("dome_rib", (2 + 2.4 * math.cos(a), 9 + 2.4 * math.sin(a), 7.6), (2, 9, 10.0), 0.12, ochre)
    # the minaret, at the courtyard's corner
    mx, my = -9.0, -6.4
    kit.box("minaret", (mx, my, 0), (4.0, 4.0, 18.0), ochre, base=True)
    for z in (3.0, 7.5, 12.0):   # the pale patterned panels
        kit.box("minaret_panel", (mx, my - 2.05, z), (2.8, 0.12, 3.2), lime, base=True)
        kit.box("minaret_panel_side", (mx + 2.05, my, z), (0.12, 2.8, 3.2), lime, base=True)
        kit.opening("minaret_window", (mx, my - 2.1, z + 0.9), 0.7, 1.4, 0.15, M.window_glow)
    kit.box("minaret_gallery", (mx, my, 18.0), (4.8, 4.8, 0.6), lime, base=True)
    kit.box("minaret_lantern", (mx, my, 18.6), (2.4, 2.4, 3.0), ochre, base=True)
    kit.prism("lantern_roof", [(-1.6, -1.6), (1.6, -1.6), (1.6, 1.6), (-1.6, 1.6)], 1.6, green,
              loc=(mx, my, 21.6), top_scale=0.05)
    kit.cyl("minaret_finial", (mx, my, 23.6), 0.07, 0.9, M.gold, 6)
    wash(kit, (2, 2, 0), 28.0, 22.0, energy=0.35)
    # the white medina all round
    for x, y in [(-21, -8), (-21, 0), (-21, 8), (-15, 13), (-6, 15), (8, 16), (18, 13), (22, 4), (22, -6),
                 (19, -9)]:
        h = rnd.uniform(3.0, 5.5)
        kit.box("medina_house", (x, y, 0), (6.0, 6.0, h), white, base=True)
        kit.box("medina_door", (x, y - 3.05, 0.1), (1.0, 0.12, 2.0), blue, base=True)
        kit.box("medina_shutter", (x + 1.6, y - 3.05, h * 0.6), (0.9, 0.12, 0.9), blue, base=True)
    lamps(kit, ((-10, -16.5), (10, -16.5), (-4, -11), (12, -11)))
    traffic(kit, [(-14, 0, "#E5B53A", "taxi", {"roof": "#E5B53A"}), (2, 1, "#F2F0EA"), (15, 0, "#C8302B", "bus")])
