"""Amman: the Citadel and the Temple of Hercules.

Checked against Wikipedia (Amman Citadel, Temple of Hercules (Amman);
5 Dec 2026), shapes and colours only: on the citadel hill the standing
columns of the Roman Temple of Hercules (2nd century), tall pale
limestone columns with Corinthian capitals on a podium, fallen drums and
the giant stone hand beside them; the Umayyad palace's domed entrance
hall nearby; below, the white stone houses of the city on its hills.
1 unit = 1 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "amman",
    "national_of": "JO",
    "title": "Temple of Hercules",
    "places": ["amman-jo"],
    "lat": 31.9543, "lon": 35.9343, "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.0, 0, 11),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    lime = kit.mat("hercules_limestone", "#E3D3B4", 0.85)
    old = kit.mat("hercules_old", "#CDBB96", 0.9)
    white = kit.mat("amman_white", "#F0EBE0", 0.85)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # the citadel hill
    kit.prism("citadel_hill", [(-24, -12), (24, -12), (24, 20), (-24, 20)], 4.0, kit.mat("citadel_earth", "#C2A985"),
              top_scale=0.86)
    for i in range(6):
        kit.box("citadel_steps", (-12, -13.2 + i * 0.6, i * 0.6), (6, 0.65, 0.6), M.stone, base=True)
    # the temple podium and its columns
    tx, ty, tz = -2.0, 2.0, 4.0
    kit.box("temple_podium", (tx, ty, tz), (18, 12, 2.0), old, base=True)
    for x, y in [(-6.0, -4.0), (-2.0, -4.0), (2.0, -4.0), (6.0, -4.0), (-6.0, 0.0), (6.0, 0.0)]:
        h = 16.0 if y < 0 else 12.0
        kit.box("column_base", (tx + x, ty + y, tz + 2.0), (1.8, 1.8, 0.6), lime, base=True)
        kit.cyl("column", (tx + x, ty + y, tz + 2.6 + h / 2), 0.7, h, lime, 16, r2=0.62)
        kit.cyl("capital", (tx + x, ty + y, tz + 2.6 + h + 0.6), 0.95, 1.2, lime, 12, r2=1.2)
        if y < 0:
            kit.box("abacus", (tx + x, ty + y, tz + 2.6 + h + 1.2), (2.2, 2.2, 0.4), lime, base=True)
    kit.box("architrave", (tx - 4.0, ty - 4.0, tz + 20.2), (6.2, 2.0, 1.2), lime, base=True)
    for x, y in [(4.0, 5.0), (7.0, 3.0), (-8.0, 5.0)]:   # fallen drums
        kit.cyl("fallen_drum", (tx + x, ty + y, tz + 2.7), 0.7, 1.4, old, 14, rot=(0, 1.5708, 0.3))
    # the hand of Hercules
    hx, hy = tx + 10.5, ty - 4.0
    kit.box("hand_palm", (hx, hy, tz + 0.1), (2.4, 1.2, 1.4), old, base=True)
    for k in range(3):
        kit.box("hand_finger", (hx - 0.8 + k * 0.8, hy, tz + 1.5), (0.6, 0.9, 0.9), old, base=True)
    # the Umayyad entrance hall with its dome
    kit.box("umayyad_hall", (14.0, 12.0, tz), (8, 8, 6.0), old, base=True)
    kit.dome("umayyad_dome", (14.0, 12.0, tz + 6.0), 3.6, kit.mat("umayyad_dome", "#B7A381", 0.8), h=3.0)
    wash(kit, (tx, ty, tz), 26.0, 14.0, energy=0.4)
    # white Amman below
    for x, y in [(-22, -16), (-17, -15), (-8, -16), (6, -16), (14, -15), (21, -16)]:
        h = rnd.uniform(2.5, 4.0)
        kit.box("amman_house", (x, y, 0), (4.2, 3.0, h), white, base=True)
        kit.box("house_window", (x, y - 1.56, h * 0.55), (0.9, 0.12, 0.9), M.window_glow, base=True)
    for x, y in [(-18, 6), (-16, 12), (18, -2), (20, 4)]:
        kit.conifer(x, y, 0.8)
    lamps(kit, ((-4, -17.6), (10, -17.6), (-14, -17.6)))
    traffic(kit, [(-14, 0, "#E5B53A", "taxi", {"roof": "#E5B53A"}), (2, 1, "#F2F0EA"), (15, 0, "#3A6EA5", "bus")])
