"""Damascus: the Umayyad Mosque (715).

Checked against Wikipedia (Umayyad Mosque; 5 Dec 2026), shapes and
colours only: a great rectangular enclosure of pale limestone; a vast
marble-paved courtyard ringed by arcades of round arches, the prayer hall
along its far side under a lead-grey dome (the Dome of the Eagle) on an
octagonal drum; three minarets: the square Minaret of the Bride on the
north wall, the square Minaret of Jesus with a pointed top at the
south-east corner, the octagonal Qaitbay minaret at the south-west; the
small octagonal Dome of the Treasury raised on columns in the courtyard.
1 unit = 3 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "damascus",
    "national_of": "SY",
    "title": "Umayyad Mosque",
    "places": ["damascus-sy"],
    "lat": 33.5115, "lon": 36.3066, "tz_hours": 3,
    "north_deg": 180.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 11),
}


def minaret_square(kit, x, y, h, mat, cap, pointed):
    kit.box("minaret", (x, y, 0), (2.4, 2.4, h), mat, base=True)
    kit.box("minaret_gallery", (x, y, h), (3.0, 3.0, 0.4), mat, base=True)
    kit.box("minaret_top", (x, y, h + 0.4), (1.8, 1.8, 2.6), mat, base=True)
    if pointed:
        kit.cyl("minaret_spire", (x, y, h + 3.0 + 2.0), 1.3, 4.0, cap, 4, r2=0.0, rot=(0, 0, 0.785))
    else:
        kit.dome("minaret_cap", (x, y, h + 3.0), 0.9, cap, h=1.4)
    kit.cyl("minaret_finial", (x, y, h + 7.3 if pointed else h + 4.8), 0.07, 0.8, kit.M.gold, 6)


def build(kit):
    M = kit.M
    lime = kit.mat("umayyad_limestone", "#E3D6BC", 0.8)
    lead = kit.mat("umayyad_lead", "#7D858C", 0.45)
    marble = kit.mat("umayyad_marble", "#EEE9DF", 0.5)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # the courtyard (front) and its arcades
    kit.box("courtyard", (0, -6.0, 0), (36, 14, 0.12), marble, base=True)
    for side in (-1, 1):
        kit.box("side_arcade", (side * 17.0, -6.0, 0), (2.0, 14, 5.0), lime, base=True)
        for y in range(-12, 1, 2):
            kit.opening("arcade_arch", (side * 15.95, y, 0.3), 1.2, 3.2, 0.2, M.window_glow, pointed=False,
                        rot=(0, 0, side * 1.5708))
    kit.box("front_wall", (0, -13.6, 0), (36, 1.2, 5.0), lime, base=True)
    kit.box("front_arcade", (0, -12.3, 0), (32, 1.6, 4.4), lime, base=True)
    for x in range(-14, 15, 2):
        kit.opening("front_arch", (x, -13.15, 0.3), 1.2, 3.0, 0.2, M.window_glow, pointed=False)
    # the Dome of the Treasury on its columns
    for k in range(8):
        a = 2 * math.pi * k / 8
        kit.cyl("treasury_column", (-9 + 1.1 * math.cos(a), -6 + 1.1 * math.sin(a), 1.3), 0.15, 2.6, marble, 6)
    kit.cyl("treasury", (-9, -6, 3.3), 1.5, 1.6, kit.mat("treasury_mosaic", "#3F7F6A", 0.5), 8)
    kit.dome("treasury_dome", (-9, -6, 4.1), 1.5, lead, h=1.2)
    # the prayer hall across the back, its gable and the Dome of the Eagle
    kit.box("prayer_hall", (0, 5.0, 0), (36, 8, 8.0), lime, base=True)
    kit.prism("hall_roof", [(-4.2, 0), (4.2, 0), (0, 2.0)], 36.0, lead, loc=(-18.0, 5.0, 8.0),
              rot=(1.5708, 0, 1.5708))
    for x in range(-15, 16, 3):
        if abs(x) < 3:
            continue
        kit.opening("hall_arch", (x, 0.95, 0.4), 1.4, 5.2, 0.2, M.window_glow, pointed=False)
    kit.box("transept_front", (0, 1.2, 0), (6.0, 1.0, 12.0), lime, base=True)
    kit.opening("transept_arch", (0, 0.65, 1.0), 3.0, 8.0, 0.2, kit.mat("transept_mosaic", "#C69C3A", 0.4),
                pointed=False)
    kit.cyl("eagle_drum", (0, 5.0, 8.0 + 2.0), 3.6, 4.0, lime, 8)
    kit.dome("dome_of_the_eagle", (0, 5.0, 12.0), 3.8, lead, h=4.8)
    kit.cyl("eagle_finial", (0, 5.0, 17.4), 0.1, 1.2, M.gold, 6)
    # the three minarets
    minaret_square(kit, 0.0, -13.6, 14.0, lime, lead, False)        # the Bride, mid north wall
    minaret_square(kit, 16.0, 8.5, 18.0, lime, lead, True)          # Jesus, east corner
    kit.cyl("qaitbay", (-16.0, 8.5, 9.0), 1.3, 18.0, lime, 8)       # Qaitbay, octagonal
    kit.cyl("qaitbay_gallery", (-16.0, 8.5, 18.2), 1.7, 0.4, lime, 8)
    kit.cyl("qaitbay_top", (-16.0, 8.5, 19.6), 0.9, 2.4, lime, 8)
    kit.dome("qaitbay_cap", (-16.0, 8.5, 20.8), 0.9, lead, h=1.5)
    wash(kit, (0, 0, 0), 38.0, 26.0, energy=0.35)
    # the old city's flat roofs round it
    kit.building_row(-25, -19, 15.0, 6, (3, 5))
    kit.building_row(19, 25, 15.0, 6, (3, 5))
    lamps(kit, ((-10, -16.5), (10, -16.5), (-20, -16.5), (20, -16.5)))
    traffic(kit, [(-14, 0, "#E5B53A", "taxi", {"roof": "#E5B53A"}), (2, 1, "#F2F0EA"), (15, 0, "#4A5568", "van")])
