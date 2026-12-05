"""Antananarivo: the Rova, the Queen's Palace on its hill.

Checked against Wikipedia (Rova of Antananarivo, Manjakamiadana; 5 Dec
2026), shapes and colours only: the Queen's Palace (Manjakamiadana) on
the highest hill of the city: a tall rectangular stone palace of grey-
brown stone (1867–1873, over the earlier wooden palace), round-arched
windows on three storeys, a square tower at each corner, a pitched roof
(restored after the 1995 fire); the city's red-brick houses stepping
down the hill to Lake Anosy with its jacarandas. 1 unit = 2 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "antananarivo",
    "national_of": "MG",
    "title": "Rova of Antananarivo",
    "places": ["antananarivo-mg"],
    "lat": -18.9237, "lon": 47.5320, "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 13),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    stone = kit.mat("rova_stone", "#9F8F7E", 0.85)
    trim = kit.mat("rova_trim", "#BFB2A2", 0.85)
    roof = kit.mat("rova_roof", "#4C4F55", 0.6)
    brick = kit.mat("tana_brick", "#B4614A", 0.85)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("lake_anosy", (-14.0, -11.5, 0.06), (20, 9, 0.06), kit.mat("anosy", "#4F87A8", 0.12), base=True)
    for x in (-20, -15, -10):   # jacarandas round the lake
        kit.ico("jacaranda", (x, -16.0, 2.4), 1.6, kit.mat("jacaranda", "#8C6BC8", 0.8))
        kit.cyl("jacaranda_trunk", (x, -16.0, 0.9), 0.15, 1.8, M.trunk, 6)
    # the hill, terraced, the houses stepping down it
    kit.lathe("analamanga", [(22.0, 0.0), (18.0, 3.0), (12.0, 6.0), (8.0, 7.6), (0.0, 8.0)], M.grass, 20,
              loc=(4.0, 8.0, 0))
    for x, y in [(-6, -2), (-10, 3), (14, -1), (18, 4), (-12, 9), (16, 11), (-2, -6), (10, -6)]:
        z = max(0.0, 8.0 - 0.3 * ((x - 4) ** 2 + (y - 8) ** 2) ** 0.5) - 0.6
        kit.box("hill_house", (x, y, max(0.0, z)), (3.6, 3.4, 3.0), brick, base=True)
        kit.prism("hill_roof", [(-2.0, -1.9), (2.0, -1.9), (2.0, 1.9), (-2.0, 1.9)], 1.2, kit.M.roof,
                  loc=(x, y, max(0.0, z) + 3.0), top_scale=0.2)
    # the palace on the top
    px, py, pz = 4.0, 9.0, 7.9
    kit.box("palace", (px, py, pz), (14, 10, 11.0), stone, base=True)
    for z in (pz + 1.0, pz + 4.6, pz + 8.0):
        for x in range(-5, 6, 2):
            kit.opening("palace_window", (px + x, py - 5.06, z), 1.0, 2.4, 0.16, M.window_glow, pointed=False)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.box("corner_tower", (px + sx * 7.4, py + sy * 5.4, pz), (3.0, 3.0, 13.0), stone, base=True)
            kit.box("tower_cap", (px + sx * 7.4, py + sy * 5.4, pz + 13.0), (3.4, 3.4, 0.5), trim, base=True)
            kit.prism("tower_roof", [(-1.6, -1.6), (1.6, -1.6), (1.6, 1.6), (-1.6, 1.6)], 2.0, roof,
                      loc=(px + sx * 7.4, py + sy * 5.4, pz + 13.5), top_scale=0.05)
    kit.box("palace_cornice", (px, py, pz + 11.0), (14.6, 10.6, 0.5), trim, base=True)
    kit.prism("palace_roof", [(-7.0, -5.0), (7.0, -5.0), (7.0, 5.0), (-7.0, 5.0)], 4.2, roof,
              loc=(px, py, pz + 11.5), top_scale=0.3)
    wash(kit, (px, py, pz), 24.0, 14.0, energy=0.4)
    lamps(kit, ((-6, -16.5), (6, -16.5), (14, -16.5), (-2, -9)))
    traffic(kit, [(-14, 0, "#F2F0EA", "taxi", {"roof": "#E8D9B0"}), (2, 1, "#E5B53A", "van"), (15, 0, "#3A6EA5")])
