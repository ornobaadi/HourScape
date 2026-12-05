"""Belgrade: the Church of Saint Sava on the Vracar plateau.

Reference: Wikipedia (Church of Saint Sava; 6 Dec 2026) and general
knowledge of published photos, shapes and colours only: a huge white
marble cross-domed church in the manner of Hagia Sophia, a great
green-grey central dome on a ring of arched windows with a gilded cross,
lower half-domes on the four arms and four small domed bell towers at
the corners; a wide paved plateau with lawns and a park in front.
Scaled down for the tile. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "belgrade",
    "national_of": "RS",
    "title": "Church of Saint Sava",
    "places": ["belgrade-rs"],
    "lat": 44.7981, "lon": 20.4688, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (1.0, 0, 13),
}


def cross(kit, x, y, z, s, gold):
    kit.cyl("cross_post", (x, y, z + 1.2 * s), 0.14 * s, 2.4 * s, gold, 6)
    kit.box("cross_bar", (x, y, z + 1.7 * s), (1.2 * s, 0.18 * s, 0.18 * s), gold)


def build(kit):
    M = kit.M
    marble = kit.mat("sava_marble", "#F1EFEA", 0.55)
    band = kit.mat("sava_band", "#D6D0C4", 0.7)
    dome = kit.mat("sava_dome", "#5E8A7C", 0.45)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plateau", (0, -1, 0), (50, 34, 0.06), kit.mat("plateau_paving", "#CFC9BD", 0.9), base=True)
    for sx in (-1, 1):
        kit.box("lawn", (sx * 15, -11, 0.06), (16, 9, 0.1), M.grass, base=True)

    cx, cy = 1.0, 6.0
    kit.box("church_base", (cx, cy, 0.06), (30, 30, 1.0), band, base=True)
    kit.box("church_core", (cx, cy, 1.0), (18, 18, 14.0), marble, base=True)
    for k in range(4):   # the four arms with half-domes on them
        a = k * math.pi / 2
        ax, ay = cx + math.sin(a) * 9.6, cy - math.cos(a) * 9.6
        kit.cyl("arm_apse", (ax, ay, 1.0 + 5.5), 6.4, 11.0, marble, 24)
        kit.cyl("arm_cornice", (ax, ay, 12.2), 6.7, 0.4, band, 24)
        kit.dome("arm_dome", (ax, ay, 12.4), 6.4, dome, h=4.2)
        for j in range(5):   # arched windows round the apse
            b = a - math.pi / 2 + math.pi * (j + 0.5) / 5
            wx, wy = ax + math.sin(b) * 6.35, ay - math.cos(b) * 6.35
            kit.box("apse_window", (wx, wy, 6.5), (0.9, 0.3, 3.4), M.window_glow, rot=(0, 0, b), base=True)
    for sx in (-1, 1):   # corner bell towers
        for sy in (-1, 1):
            tx, ty = cx + sx * 10.5, cy + sy * 10.5
            kit.box("corner_tower", (tx, ty, 1.0), (4.4, 4.4, 15.5), marble, base=True)
            kit.cyl("tower_drum", (tx, ty, 16.5 + 1.0), 1.9, 2.0, marble, 12)
            kit.dome("tower_dome", (tx, ty, 18.5), 2.0, dome, h=2.2)
            cross(kit, tx, ty, 20.6, 0.7, M.gold)
    # the great drum and dome
    kit.box("crossing", (cx, cy, 15.0), (16, 16, 3.0), marble, base=True)
    kit.cyl("main_drum", (cx, cy, 18.0 + 2.6), 8.2, 5.2, marble, 32)
    for i in range(20):
        a = 2 * math.pi * (i + 0.5) / 20
        kit.box("drum_window", (cx + math.cos(a) * 8.15, cy + math.sin(a) * 8.15, 18.8), (0.9, 0.3, 3.0),
                M.window_glow, rot=(0, 0, a + math.pi / 2), base=True)
    kit.cyl("drum_cornice", (cx, cy, 23.35), 8.6, 0.5, band, 32)
    kit.dome("main_dome", (cx, cy, 23.5), 8.4, dome, h=7.0, segs=32)
    cross(kit, cx, cy, 30.4, 1.4, M.gold)
    wash(kit, (cx, cy, 0), 34.0, 16.0, energy=1.1)

    for x, y in ((-20, -2), (-20, 10), (22, -2), (22, 10), (-21, 20), (22, 20), (-12, -15), (13, -15)):
        kit.tree(x, y, 1.0)
    lamps(kit, ((-6, -16.5), (8, -16.5), (-16, -6), (18, -6)))
    traffic(kit, [(-15, 0, "#2E3A55"), (-2, 1, "#E7E2D6", "bus"), (16, 0, "#B8322A")])
