"""Maputo: the CFM railway station (1916).

Checked against Wikipedia (Maputo railway station; 5 Dec 2026), shapes and
colours only: a Beaux-Arts station, its long facade painted pale cream
with ochre-pink trim, wrought-iron balconies, and over the central
entrance a large green metal dome with a lantern; smaller domed corner
pavilions; Praça dos Trabalhadores with its WWI memorial in front.
1 unit = 1.5 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "maputo",
    "national_of": "MZ",
    "title": "CFM Railway Station",
    "places": ["maputo-mz"],
    "lat": -25.9714, "lon": 32.5622, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.0, 0, 11),
}


def build(kit):
    M = kit.M
    cream = kit.mat("cfm_cream", "#F1E6CF", 0.75)
    pink = kit.mat("cfm_pink", "#D79C7E", 0.8)
    green = kit.mat("cfm_green", "#3E7F63", 0.4)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("praca", (0, -8.5, 0), (40, 12, 0.08), M.plaza, base=True)
    kit.cyl("praca_lawn", (0, -9.0, 0.1), 5.0, 0.08, M.grass, 24)
    kit.box("memorial_plinth", (0, -9.0, 0.18), (2.4, 2.4, 3.6), M.stone, base=True)
    kit.cyl("memorial_figure", (0, -9.0, 4.8), 0.5, 2.4, kit.mat("memorial_bronze", "#5A4733", 0.4), 8, r2=0.35)
    # the station's long front
    sy = 6.0
    kit.box("station", (0, sy, 0), (40, 9, 8.0), cream, base=True)
    kit.box("station_cornice", (0, sy, 8.0), (40.6, 9.6, 0.5), pink, base=True)
    kit.box("station_plinth", (0, sy, 0), (40.4, 9.4, 1.0), pink, base=True)
    for x in range(-18, 19, 3):
        if abs(x) < 5:
            continue
        kit.opening("station_window", (x, sy - 4.55, 1.4), 1.4, 2.8, 0.2, M.window_glow, pointed=False)
        kit.box("station_window_up", (x, sy - 4.55, 5.0), (1.3, 0.15, 2.0), M.window_glow, base=True)
        kit.box("balcony", (x, sy - 4.9, 4.6), (1.8, 0.7, 0.12), M.iron, base=True)
        kit.box("pilaster", (x + 1.5, sy - 4.6, 1.0), (0.4, 0.3, 7.0), pink, base=True)
    # the centre: a taller block, arched entrance, the great green dome
    kit.box("centre_block", (0, sy - 0.5, 0), (10, 10.2, 10.5), cream, base=True)
    kit.box("centre_cornice", (0, sy - 0.5, 10.5), (10.6, 10.8, 0.5), pink, base=True)
    kit.opening("entrance", (0, sy - 5.65, 0.4), 5.0, 7.0, 0.2, M.window_glow, pointed=False)
    kit.cyl("dome_drum", (0, sy - 0.5, 11.0 + 1.0), 4.0, 2.0, cream, 24)
    kit.dome("cfm_dome", (0, sy - 0.5, 13.0), 4.2, green, h=5.0)
    kit.cyl("lantern", (0, sy - 0.5, 18.6), 0.9, 1.6, green, 12)
    kit.cyl("lantern_spike", (0, sy - 0.5, 20.0), 0.08, 1.2, M.gold, 6)
    for sx in (-1, 1):   # domed corner pavilions
        kit.box("corner_pavilion", (sx * 18.5, sy - 0.3, 0), (5, 9.8, 9.5), cream, base=True)
        kit.dome("corner_dome", (sx * 18.5, sy - 0.3, 9.6), 2.2, green, h=2.6)
    wash(kit, (0, sy, 0), 42.0, 12.0, energy=0.35)
    for x in (-20, -14, 14, 20):
        kit.palm(x, -12.0, 0.85)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-6, -4), (6, -4)))
    traffic(kit, [(-14, 0, "#F2F0EA", "van"), (2, 1, "#E5B53A"), (15, 0, "#C8302B", "bus")])
