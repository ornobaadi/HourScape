"""Warsaw: the Palace of Culture and Science (1955).

Checked against Wikipedia (Palace of Culture and Science; 5 Dec 2026),
shapes and colours only: a 237 m tower in pale buff stone, stepping in
from a broad base through set-backs crowned with pinnacles and attics, a
clock on all four faces near the top, a tall spire; long low wings
either side, Parade Square in front. 1 unit = 5 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "warsaw",
    "national_of": "PL",
    "title": "Palace of Culture and Science",
    "places": ["warsaw-pl"],
    "lat": 52.2318, "lon": 21.0060, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 104,
    "target": (2.5, 0, 20),
}


def pinnacles(kit, x, y, z, w, mat):
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.cyl("pinnacle", (x + sx * w / 2, y + sy * w / 2, z + 1.0), 0.35, 2.0, mat, 6, r2=0.05)


def build(kit):
    M = kit.M
    buff = kit.mat("pkin_buff", "#D9CBB0", 0.8)
    trim = kit.mat("pkin_trim", "#C2B293", 0.8)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("parade_square", (0, -9.0, 0), (46, 14, 0.08), M.plaza, base=True)
    x, y = 0.0, 5.0
    # the wings and the podium
    kit.box("wings", (x, y + 1.0, 0), (44, 10, 4.5), buff, base=True)
    kit.box("wings_attic", (x, y + 1.0, 4.5), (44.4, 10.4, 0.6), trim, base=True)
    for wx in range(-20, 21, 2):
        if abs(wx) < 8:
            continue
        kit.box("wing_window", (wx, y - 4.05, 1.2), (0.8, 0.15, 2.4), M.window_glow, base=True)
    # the tower, set-back by set-back
    z = 0.0
    for w, h in ((16.0, 10.0), (12.5, 6.0), (10.0, 10.0), (8.0, 6.0), (6.4, 5.0)):
        kit.box("tower_tier", (x, y, z), (w, w, h), buff, base=True)
        kit.box("tier_attic", (x, y, z + h), (w + 0.4, w + 0.4, 0.6), trim, base=True)
        pinnacles(kit, x, y, z + h + 0.6, w - 0.4, trim)
        for k in range(int(w // 1.6)):   # vertical window bands
            wx = x - w / 2 + 0.8 + k * 1.6
            kit.box("tower_window", (wx, y - w / 2 - 0.05, z + 0.8), (0.45, 0.12, h - 1.6), M.window_glow, base=True)
        z += h + 0.6
    # the clock storey and the spire
    kit.box("clock_storey", (x, y, z), (4.8, 4.8, 3.2), buff, base=True)
    face = kit.mat("clock_face", "#F2EDE0", 0.4)
    kit.cyl("clock", (x, y - 2.45, z + 1.6), 1.2, 0.1, face, 20, rot=(1.5708, 0, 0))
    kit.cyl("clock_side", (x + 2.45, y, z + 1.6), 1.2, 0.1, face, 20, rot=(0, 1.5708, 0))
    z += 3.2
    kit.box("lantern", (x, y, z), (3.4, 3.4, 2.2), trim, base=True)
    z += 2.2
    kit.cyl("spire", (x, y, z + 5.0), 1.2, 10.0, kit.mat("spire_metal", "#B9BCC0", 0.35), 8, r2=0.06)
    wash(kit, (x, y, 0), 44.0, 12.0, energy=0.35)

    kit.building_row(-25, -15, 15.5, 6, (14, 22))
    kit.building_row(16, 25, 15.5, 6, (16, 26))
    for tx in (-22, -18, 18, 22):
        kit.tree(tx, -12.0, 0.9)
    lamps(kit, ((-10, -16.5), (10, -16.5), (-14, -4), (14, -4)))
    traffic(kit, [(-14, 0, "#F2F0EA"), (2, 1, "#E5B53A", "bus"), (15, 0, "#B03A2E")])
