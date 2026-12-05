"""Guatemala City: the National Palace of Culture (1943).

Checked against Wikipedia (National Palace (Guatemala); 5 Dec 2026),
shapes and colours only: a large palace faced in pale green-grey stone
(nicknamed "El Guacamolón"), two storeys of arcaded windows, a central
block with a tall arched entrance and balcony, square corner towers with
cupolas; it fronts the Plaza de la Constitución with the Metropolitan
Cathedral beside it; volcanoes on the skyline. 1 unit = 2 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "guatemala_city",
    "national_of": "GT",
    "title": "National Palace",
    "places": ["guatemala-city-gt"],
    "lat": 14.6425, "lon": -90.5134, "tz_hours": -6,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 11),
}


def build(kit):
    M = kit.M
    green = kit.mat("guacamolon", "#A9BAA0", 0.8)
    trim = kit.mat("guacamolon_trim", "#C8D2BF", 0.8)
    roof = kit.mat("palace_roof", "#8E7A64", 0.7)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plaza", (0, -8.0, 0), (44, 12, 0.08), M.plaza, base=True)
    kit.cyl("plaza_fountain", (0, -9.0, 0.3), 2.4, 0.5, kit.mat("fountain", "#5FA8C8", 0.1), 16)
    # volcanoes far back
    for x, r, h in ((-14, 8, 12), (4, 9, 15), (19, 7, 11)):
        kit.cyl("volcano", (x, 21.0, h / 2), r, h, kit.mat("volcano", "#6C7F6A", 0.95), 10, r2=1.2)
    y = 4.0
    kit.box("palace", (0, y, 0), (40, 12, 9.0), green, base=True)
    kit.box("palace_cornice", (0, y, 9.0), (40.6, 12.6, 0.5), trim, base=True)
    kit.box("palace_roof", (0, y, 9.5), (39, 11, 0.6), roof, base=True)
    for x in range(-17, 18, 3):
        if abs(x) < 5:
            continue
        kit.opening("arcade_low", (x, y - 6.05, 0.5), 1.6, 3.4, 0.2, M.window_glow, pointed=False)
        kit.opening("arcade_up", (x, y - 6.05, 5.0), 1.4, 3.0, 0.2, M.window_glow, pointed=False)
    # the central block and its entrance arch
    kit.box("centre_block", (0, y - 0.8, 0), (9, 13.8, 12.0), green, base=True)
    kit.box("centre_cornice", (0, y - 0.8, 12.0), (9.6, 14.4, 0.6), trim, base=True)
    kit.opening("main_arch", (0, y - 7.75, 0.4), 3.6, 6.4, 0.2, M.window_glow, pointed=False)
    kit.box("main_balcony", (0, y - 8.2, 7.4), (5.0, 1.0, 0.3), trim, base=True)
    kit.box("centre_attic", (0, y - 0.8, 12.6), (6.0, 6.0, 1.8), green, base=True)
    kit.cyl("flagpole", (0, y - 0.8, 14.4 + 2.0), 0.08, 4.0, M.pole, 6)
    for i, col in enumerate(["#4997D0", "#F2F2F2", "#4997D0"]):
        kit.box("gt_flag", (0.3 + i * 0.5, y - 0.8, 17.4), (0.5, 0.05, 1.0), kit.mat(f"gt_flag{i}", col), base=True)
    for sx in (-1, 1):   # corner towers with cupolas
        cx = sx * 18.5
        kit.box("corner_tower", (cx, y - 0.4, 0), (5, 13, 12.0), green, base=True)
        kit.box("tower_cornice", (cx, y - 0.4, 12.0), (5.6, 13.6, 0.5), trim, base=True)
        kit.cyl("cupola_drum", (cx, y - 3.0, 12.5 + 0.7), 1.6, 1.4, green, 12)
        kit.dome("cupola", (cx, y - 3.0, 13.9), 1.7, kit.mat("cupola_tile", "#C9A04E", 0.5), h=2.0)
    wash(kit, (0, y, 0), 42.0, 14.0, energy=0.35)
    for x in (-21, -15, 15, 21):
        kit.tree(x, -14.0, 0.9)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-14, -4), (14, -4)))
    traffic(kit, [(-14, 0, "#E5B53A", "taxi", {"roof": "#E5B53A"}), (2, 1, "#C8302B", "bus"), (15, 0, "#F2F0EA")])
