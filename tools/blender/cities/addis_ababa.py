"""Addis Ababa: the Lion of Judah Monument in front of La Gare.

Checked against Wikipedia (Lion of Judah monument, Addis Ababa; La Gare;
5 Dec 2026), shapes and colours only: a crowned bronze lion striding and
holding a staff with a pennant, on a tall stepped black stone plinth
(1930, for Haile Selassie's coronation) in the roundabout before the old
French railway station, a long pale two-storey building with a central
pavilion. Lion enlarged for the tile. 1 unit = 1 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "addis_ababa",
    "national_of": "ET",
    "title": "Lion of Judah",
    "places": ["addis-ababa-et"],
    "lat": 9.0108, "lon": 38.7539, "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.0, 0, 9),
}


def lion(kit, x, y, z, bronze, gold):
    """A striding lion facing -X, head up, a staff in its raised forepaw."""
    kit.cyl("lion_body", (x, y, z + 3.0), 1.2, 5.0, bronze, 12, rot=(0, 1.5708, 0), r2=1.0)
    kit.ico("lion_mane", (x - 2.4, y, z + 3.9), 1.65, bronze, squash=1.05)
    kit.ico("lion_face", (x - 3.6, y, z + 4.1), 0.85, bronze)
    kit.cyl("lion_crown", (x - 2.8, y, z + 5.9), 0.65, 0.9, gold, 10, r2=0.45)
    kit.ico("lion_rump", (x + 2.2, y, z + 3.1), 1.15, bronze)
    for lx, ly in ((-1.6, -0.6), (2.1, -0.6), (2.1, 0.6)):
        kit.beam("lion_leg", (x + lx, y + ly, z + 2.4), (x + lx, y + ly, z), 0.6, bronze)
    kit.beam("lion_raised", (x - 1.6, y + 0.6, z + 2.6), (x - 2.9, y + 0.6, z + 1.6), 0.55, bronze)
    kit.beam("lion_tail", (x + 3.2, y, z + 3.6), (x + 4.2, y, z + 5.0), 0.3, bronze)
    kit.cyl("lion_staff", (x - 3.0, y + 0.7, z + 4.2), 0.09, 7.0, gold, 6)
    kit.box("lion_pennant", (x - 3.6, y + 0.7, z + 6.6), (1.2, 0.05, 0.9), kit.mat("pennant", "#078930"), base=True)


def build(kit):
    M = kit.M
    bronze = kit.mat("judah_bronze", "#5E4A2E", 0.35)
    black = kit.mat("judah_plinth", "#2E2B2C", 0.45)
    pale = kit.mat("gare_wall", "#EDE3CF", 0.75)
    roof = kit.mat("gare_roof", "#8C4A35", 0.7)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.cyl("roundabout_road", (0, -3.0, 0.04), 13.0, 0.08, M.road, 40)
    kit.cyl("roundabout", (0, -3.0, 0.1), 8.5, 0.16, M.grass, 40)
    kit.box("road_in", (0, -13.0, 0.04), (7.0, 10.0, 0.08), M.road, base=True)

    # the stepped plinth and the lion
    for i, (w, h) in enumerate(((7.0, 0.6), (5.6, 0.6), (4.4, 6.2))):
        z = (0.26, 0.86, 1.46)[i]
        kit.box("plinth", (0, -3.0, z), (w + 2.0, w, h), black, base=True)
    kit.box("plinth_cap", (0, -3.0, 7.66), (6.8, 4.8, 0.5), black, base=True)
    lion(kit, 0.3, -3.0, 8.16, bronze, M.gold)
    wash(kit, (0, -3.0, 0.2), 16.0, 8.0, energy=0.35)

    # La Gare behind
    gy = 13.0
    kit.box("gare_body", (0, gy, 0), (40.0, 6.0, 7.0), pale, base=True)
    kit.box("gare_centre", (0, gy - 0.8, 0), (10.0, 7.6, 10.0), pale, base=True)
    kit.box("gare_roof", (0, gy, 7.0), (40.6, 6.6, 0.6), roof, base=True)
    kit.box("gare_centre_roof", (0, gy - 0.8, 10.0), (10.6, 8.2, 0.7), roof, base=True)
    kit.cyl("gare_clock", (0, gy - 4.65, 8.3), 0.9, 0.12, kit.mat("clock_face", "#F7F3E8", 0.4), 20,
            rot=(1.5708, 0, 0))
    for x in range(-18, 19, 3):
        if abs(x) < 5:
            continue
        for z in (1.0, 4.2):
            kit.box("gare_window", (x, gy - 3.05, z), (1.2, 0.15, 2.0), M.window_glow, base=True)
    for x in (-3, 0, 3):
        kit.opening("gare_door", (x, gy - 4.65, 0.2), 1.8, 4.5, 0.2, M.window_glow, pointed=False)

    for x in (-20, -14, 14, 20):
        kit.tree(x, -12.0, 0.9)
    for x in (-22, 22):
        kit.tree(x, 4.0, 1.0)
    lamps(kit, ((-9, -16.5), (9, -16.5), (-10, 5), (10, 5)))
    traffic(kit, [(-14, 0, "#2F6DB5", "taxi", {"roof": "#F2F0EA"}), (2, 1, "#F2F0EA"), (15, 0, "#C93A2F", "bus")])
