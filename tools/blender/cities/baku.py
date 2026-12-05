"""Baku: the Maiden Tower, the Flame Towers behind.

Checked against Wikipedia (Maiden Tower (Baku), Flame Towers; 5 Dec
2026), shapes and colours only: a 29 m 12th-century tower of grey-beige
limestone, round with a long buttress-like spur on one side, in the walled
Old City (Icherisheher) by the Caspian shore; above the city the three
Flame Towers (2012), tall glass towers shaped like flames, the middle
one the highest. 1 unit = 1.5 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "baku",
    "national_of": "AZ",
    "title": "Maiden Tower",
    "places": ["baku-az"],
    "lat": 40.3661, "lon": 49.8372, "tz_hours": 4,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 15),
}


def flame(kit, name, x, y, h, w, glass):
    """A flame-shaped tower: a swelling, curving glass lathe closing to a point."""
    kit.lathe(name, [(w * 0.75, 0.0), (w, h * 0.3), (w * 0.95, h * 0.55), (w * 0.65, h * 0.78), (w * 0.3, h * 0.93),
                     (0.0, h)], glass, 16, loc=(x, y, 2.0), sy=0.62)


def build(kit):
    M = kit.M
    lime = kit.mat("maiden_limestone", "#CDBB97", 0.9)
    lime2 = kit.mat("icheri_limestone", "#D8C9A8", 0.9)
    glass = kit.mat("flame_glass", "#5C86A8", 0.15)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("boulevard", (0, -14.0, 0), (52, 6, 0.08), M.plaza, base=True)
    # the hill with the Flame Towers, back
    kit.box("upland", (0, 16.0, 0), (52, 16, 2.0), kit.mat("baku_upland", "#B9A27E", 0.95), base=True)
    flame(kit, "flame_tower", -9.0, 17.0, 26.0, 4.4, glass)
    flame(kit, "flame_tower", 0.0, 18.5, 33.0, 5.0, glass)
    flame(kit, "flame_tower", 9.0, 17.0, 26.0, 4.4, glass)
    # the Old City walls and houses
    kit.box("old_city_wall", (0, -9.5, 0), (40, 1.6, 4.0), lime2, base=True)
    for x in range(-18, 19, 6):
        kit.cyl("wall_tower", (x, -9.5, 2.5), 1.4, 5.0, lime2, 12)
    for x, y in [(-16, -3), (-9, 1), (10, 0), (16, -4), (-15, 5), (14, 6)]:
        kit.box("old_house", (x, y, 0), (5.0, 4.6, 3.6), lime2, base=True)
        kit.box("house_window", (x, y - 2.36, 1.6), (1.0, 0.12, 1.2), M.window_glow, base=True)
    # the Maiden Tower and its spur
    mx, my = 0.0, -1.0
    kit.cyl("maiden_tower", (mx, my, 9.5), 4.6, 19.0, lime, 24, r2=4.2)
    kit.box("maiden_spur", (mx + 4.6, my, 0), (4.0, 3.0, 18.0), lime, base=True)
    for z in (4.0, 9.0, 14.0):
        kit.box("maiden_slit", (mx, my - 4.5, z), (0.4, 0.3, 1.4), M.window_glow, base=True)
    kit.cyl("maiden_parapet", (mx, my, 19.3), 4.4, 0.6, lime2, 24)
    kit.cyl("maiden_flag", (mx, my, 21.0), 0.06, 3.0, M.pole, 6)
    for i, col in enumerate(["#00B5E2", "#EF3340", "#509E2F"]):
        kit.box("az_flag", (mx + 0.75, my, 22.2 - i * 0.35), (1.4, 0.05, 0.35), kit.mat(f"az_flag{i}", col), base=True)
    wash(kit, (mx, my, 0), 22.0, 10.0, energy=0.4)
    for x in (-22, -12, 12, 22):
        kit.tree(x, -16.5, 0.8)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-4, -6), (4, -6)))
    traffic(kit, [(-14, 0, "#7D2E8C", "taxi", {"roof": "#7D2E8C"}), (2, 1, "#F2F0EA"), (15, 0, "#2B2D33")])
