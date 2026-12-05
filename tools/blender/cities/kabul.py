"""Kabul: Darul Aman Palace (1920s, for King Amanullah Khan; restored
2019).

Checked against Wikipedia (Darul Aman Palace; 5 Dec 2026), shapes and
colours only: a long neoclassical palace in cream stone on a low hill,
three storeys; a projecting central block under a large ribbed grey dome
on a drum, four corner pavilions with smaller domes, rows of tall arched
windows; broad stairs up the hill, bare brown mountains behind.
1 unit = 3 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "kabul",
    "national_of": "AF",
    "title": "Darul Aman Palace",
    "places": ["kabul-af"],
    "lat": 34.4648, "lon": 69.1205, "tz_hours": 4.5,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 11),
}


def windows(kit, x0, x1, y, z0, rows, step=2.2, w=0.9, h=1.8, row_h=3.0, depth=0.2):
    x = x0
    while x <= x1 + 1e-6:
        for r in range(rows):
            kit.box("palace_window", (x, y, z0 + r * row_h), (w, depth, h), kit.M.window_glow, base=True)
        x += step


def build(kit):
    M, rnd = kit.M, kit.rnd
    cream = kit.mat("darulaman_cream", "#E8DCC2", 0.75)
    trim = kit.mat("darulaman_trim", "#D2C3A4", 0.8)
    dome = kit.mat("darulaman_dome", "#8E969E", 0.45)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # the hill: two terraces and the stairs
    kit.box("hill_low", (0, 2.0, 0), (46, 26, 1.4), kit.mat("hill_earth", "#B79B72"), base=True)
    kit.box("hill_high", (0, 4.0, 1.4), (40, 18, 1.4), kit.mat("hill_earth2", "#C2A77D"), base=True)
    for i in range(6):
        kit.box("stairs", (0, -10.6 + i * 0.45, i * 0.47), (10.0 - i * 0.3, 0.5, 0.47), M.stone, base=True)
    kit.box("forecourt", (0, -7.0, 2.8), (30, 4.0, 0.08), M.plaza, base=True)

    z = 2.8
    # the long body and its two wings
    kit.box("palace_body", (0, 4.0, z), (32, 10, 9.0), cream, base=True)
    kit.box("palace_cornice", (0, 4.0, z + 9.0), (32.6, 10.6, 0.6), trim, base=True)
    kit.box("palace_plinth", (0, 4.0, z), (32.6, 10.6, 1.0), trim, base=True)
    windows(kit, -14.0, -5.0, -1.05, z + 1.6, 3)
    windows(kit, 5.0, 14.0, -1.05, z + 1.6, 3)
    # the central block, a storey higher, and its great dome
    kit.box("centre_block", (0, 3.0, z), (9.0, 13.0, 11.5), cream, base=True)
    kit.box("centre_cornice", (0, 3.0, z + 11.5), (9.6, 13.6, 0.6), trim, base=True)
    for x in (-2.6, 0.0, 2.6):
        kit.opening("centre_arch", (x, -3.45, z + 1.2), 1.6, 4.2, 0.3, M.window_glow, pointed=False)
        kit.box("centre_window", (x, -3.55, z + 6.6), (1.1, 0.2, 2.4), M.window_glow, base=True)
    for sx in (-1, 1):
        kit.box("centre_pilaster", (sx * 4.2, -3.6, z), (0.6, 0.4, 11.5), trim, base=True)
    kit.cyl("dome_drum", (0, 3.0, z + 12.1 + 1.4), 3.4, 2.8, cream, 24)
    kit.dome("great_dome", (0, 3.0, z + 14.9), 3.5, dome, h=4.2)
    kit.cyl("lantern", (0, 3.0, z + 19.4), 0.6, 1.4, trim, 12)
    kit.cyl("finial", (0, 3.0, z + 20.6), 0.12, 1.2, M.gold, 6)
    # the four corner pavilions
    for sx in (-1, 1):
        for sy, yy in ((-1, 0.0), (1, 8.0)):
            px = sx * 15.0
            kit.box("corner_pavilion", (px, yy, z), (5.0, 5.0, 10.5), cream, base=True)
            kit.box("corner_cornice", (px, yy, z + 10.5), (5.5, 5.5, 0.5), trim, base=True)
            kit.cyl("corner_drum", (px, yy, z + 11.0 + 0.7), 1.7, 1.4, cream, 16)
            kit.dome("corner_dome", (px, yy, z + 12.4), 1.8, dome, h=2.2)
            if sy < 0:
                kit.box("corner_window", (px, yy - 2.55, z + 1.6), (1.2, 0.2, 2.0), M.window_glow, base=True)
                kit.box("corner_window", (px, yy - 2.55, z + 5.0), (1.2, 0.2, 2.0), M.window_glow, base=True)
    wash(kit, (0, 3.0, z), 22.0, 14.0, energy=0.35)

    # bare mountains behind
    rock = kit.mat("kabul_mountain", "#9C8466", 0.95)
    for x, y, r in [(-16, 19.5, 6.5), (0, 20.5, 7.5), (16, 19.5, 6.5)]:
        kit.ico("mountain", (x, y, -1.5), r, rock, squash=0.9)
    for x in (-21, -19, 19, 21):
        for y in (-12, -6):
            kit.conifer(x, y, 0.9)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-14, -9.5), (14, -9.5)))
    traffic(kit, [(-14, 0, "#F2F0EA"), (2, 1, "#E5B53A", "taxi", {"roof": "#F2F0EA"}), (15, 0, "#3D5A80", "van")])
