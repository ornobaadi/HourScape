"""Sana'a: the Old City and Bab al-Yemen.

Checked against Wikipedia (Old City of Sana'a, Bab al-Yemen; 5 Dec 2026),
shapes and colours only: tall tower houses of brown rammed earth and
burnt brick, five to nine storeys, their facades banded and framed in
white gypsum, arched windows topped with white tracery and coloured
glass (qamariya) fanlights; Bab al-Yemen, the great gate of the old
city wall, flanked by round towers; minarets rising among the houses;
bare mountains around the city. 1 unit = 1.5 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "sanaa",
    "national_of": "YE",
    "title": "Old City of Sana'a",
    "places": ["sanaa-ye"],
    "lat": 15.3497, "lon": 44.2140, "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.0, 0, 11),
}


def tower_house(kit, x, y, w, d, floors, brick, gypsum, glass):
    fh = 2.4
    h = floors * fh
    kit.box("tower_house", (x, y, 0), (w, d, h), brick, base=True)
    kit.box("house_parapet", (x, y, h), (w + 0.2, d + 0.2, 0.7), gypsum, base=True)
    for f in range(1, floors):
        kit.box("gypsum_band", (x, y - d / 2 - 0.06, f * fh - 0.2), (w, 0.12, 0.25), gypsum, base=True)
        for dx in (-w / 4, w / 4):
            kit.box("window_frame", (x + dx, y - d / 2 - 0.07, f * fh + 0.4), (1.1, 0.12, 1.4), gypsum, base=True)
            kit.box("window", (x + dx, y - d / 2 - 0.1, f * fh + 0.55), (0.7, 0.1, 1.0), glass, base=True)
            kit.box("qamariya", (x + dx, y - d / 2 - 0.1, f * fh + 1.65), (0.7, 0.1, 0.3),
                    kit.mat("qamariya", "#E7A23C", 0.4), base=True)


def build(kit):
    M, rnd = kit.M, kit.rnd
    brick = kit.mat("sanaa_brick", "#8A5A3C", 0.9)
    brick2 = kit.mat("sanaa_brick2", "#9C6A48", 0.9)
    gypsum = kit.mat("sanaa_gypsum", "#F4F1EA", 0.8)
    wall = kit.mat("sanaa_wall", "#A47D5A", 0.9)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("square", (0, -12.0, 0), (40, 8, 0.08), M.plaza, base=True)
    for x, r in ((-16, 9), (2, 10), (19, 8)):
        kit.ico("mountain", (x, 22.0, -2.0), r, kit.mat("sanaa_mountain", "#A08468", 0.95), squash=0.85)
    # the city wall and Bab al-Yemen
    for sx in (-1, 1):
        kit.box("city_wall", (sx * 14.0, -7.0, 0), (20, 2.0, 5.0), wall, base=True)
        kit.cyl("gate_tower", (sx * 3.6, -7.0, 4.0), 2.0, 8.0, wall, 16)
        kit.box("tower_crenel", (sx * 3.6, -7.0, 8.0), (3.2, 3.2, 0.7), gypsum, base=True)
    kit.box("gate", (0, -7.0, 0), (5.2, 3.0, 8.0), wall, base=True)
    kit.opening("bab_al_yemen", (0, -8.55, 0.1), 2.6, 4.6, 0.2, M.window_glow, pointed=False)
    kit.box("gate_band", (0, -8.56, 5.4), (5.0, 0.12, 0.5), gypsum, base=True)
    # the tower houses behind the wall
    glass = M.window_glow
    for x, y, w, d, f in [(-18, 2, 6, 6, 5), (-11, 4, 5, 6, 7), (-4, 2, 5, 5, 6), (3, 5, 6, 6, 8), (10, 2, 5, 5, 6),
                          (17, 4, 6, 6, 7), (-15, 12, 6, 6, 6), (-6, 12, 5, 6, 5), (8, 12, 6, 5, 6),
                          (17, 13, 5, 5, 5)]:
        tower_house(kit, x, y, w, d, f, brick if (x + y) % 2 else brick2, gypsum, glass)
    # a minaret among them
    kit.cyl("minaret", (0, 12.0, 9.0), 1.0, 18.0, gypsum, 12, r2=0.75)
    kit.cyl("minaret_gallery", (0, 12.0, 15.0), 1.4, 0.4, gypsum, 12)
    kit.dome("minaret_cap", (0, 12.0, 18.0), 0.8, gypsum, h=1.2)
    wash(kit, (0, 4.0, 0), 40.0, 20.0, energy=0.3)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-4, -10), (4, -10)))
    traffic(kit, [(-14, 0, "#F2F0EA"), (2, 1, "#E5B53A", "van"), (15, 0, "#2B5D8C", "taxi", {"roof": "#F2F0EA"})])
