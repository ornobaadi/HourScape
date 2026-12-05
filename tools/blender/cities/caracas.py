"""Caracas: El Ávila and the Hotel Humboldt above the city.

Checked against Wikipedia (El Ávila National Park, Hotel Humboldt; 5 Dec
2026), shapes and colours only: the green wall of El Ávila mountain
rising straight behind the city; on its summit the Hotel Humboldt
(1956), a slender round white tower of fourteen storeys with ribbon
windows, its foot in a low wing; the Teleférico cable car climbs to it;
at the foot the city's towers, among them the twin Parque Central
towers. Mountain compressed for the tile."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "caracas",
    "national_of": "VE",
    "title": "El Ávila and Hotel Humboldt",
    "places": ["caracas-ve"],
    "lat": 10.5420, "lon": -66.8780, "tz_hours": -4,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 16),
}


def build(kit):
    M = kit.M
    green = kit.mat("avila_green", "#3F7A47", 0.95)
    green2 = kit.mat("avila_green2", "#52894F", 0.95)
    white = kit.mat("humboldt_white", "#F2F2EE", 0.55)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # El Ávila: a long ridge across the back
    kit.prism("avila_ridge", [(-26, 2), (26, 2), (26, 24), (-26, 24)], 6.0, green, top_scale=0.7)
    for x, y, z, r, sq, mat in [(-12, 14, 4, 10, 0.9, green2), (2, 15, 6, 11, 0.95, green),
                                (16, 14, 4, 9, 0.9, green2)]:
        kit.ico("avila_peak", (x, y, z), r, mat, squash=sq)
    # the Hotel Humboldt on the summit
    hx, hy, hz = 2.0, 15.0, 16.2
    kit.box("summit", (hx, hy, hz - 0.6), (8, 6, 1.0), M.stone, base=True)
    kit.box("humboldt_wing", (hx + 2.0, hy + 0.5, hz), (6.0, 3.6, 2.0), white, base=True)
    kit.cyl("humboldt_tower", (hx, hy, hz + 7.0), 1.9, 14.0, white, 20)
    for k in range(13):
        kit.cyl("humboldt_ribbon", (hx, hy, hz + 1.2 + k * 1.0), 1.93, 0.4, M.window_glow, 20)
    kit.cyl("humboldt_roof", (hx, hy, hz + 14.3), 2.1, 0.6, white, 20)
    # the Teleférico
    kit.beam("teleferico", (hx + 4.0, hy - 2.0, hz + 1.0), (15.0, -6.0, 3.5), 0.08, M.pole)
    kit.box("cable_car", (9.6, 4.4, 9.8), (1.2, 0.9, 1.0), kit.mat("cable_car", "#D23A2E", 0.5), base=True)
    kit.box("teleferico_station", (15.0, -7.0, 0), (4.0, 3.0, 3.0), white, base=True)
    wash(kit, (hx, hy, hz), 18.0, 8.0, energy=0.5)
    # the city at the foot: Parque Central's twin towers and others
    tower = kit.mat("parque_central", "#D8D2C6", 0.7)
    for x in (-9.0, -4.0):
        kit.box("parque_central", (x, -6.0, 0), (3.6, 3.6, 24.0), tower, base=True)
        for z in range(2, 24, 2):
            kit.box("tower_band", (x, -7.85, z), (3.2, 0.12, 0.7), M.window_glow, base=True)
    kit.building_row(-25, -13, -7.0, 6, (6, 14))
    kit.building_row(2, 12, -9.0, 5, (6, 12))
    kit.building_row(19, 25, -9.0, 5, (4, 9))
    for x in (-22, -16, 0, 18, 22):
        kit.palm(x, -15.5, 0.85)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-18, -16.5), (18, -16.5)))
    traffic(kit, [(-14, 0, "#E5B53A", "taxi", {"roof": "#E5B53A"}), (2, 1, "#2F6DB5", "bus"), (15, 0, "#F2F0EA")])
