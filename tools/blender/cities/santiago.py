"""Santiago: Cerro San Cristóbal and the Virgin, the Andes behind.

Checked against Wikipedia (San Cristóbal Hill; Sanctuary of the Immaculate
Conception, Santiago; 5 Dec 2026), shapes and colours only: a hill of dry
green scrub rising 300 m over the city, its summit crowned by a 14 m white
statue of the Virgin Mary, arms open, on a tall pedestal with a small
amphitheatre and chapel; a funicular climbs the face; the snow-capped
Andes stand close behind. Statue enlarged for the tile."""
from cities._common import lamps, traffic

CITY = {
    "id": "santiago",
    "national_of": "CL",
    "title": "Cerro San Cristóbal",
    "places": ["santiago-cl"],
    "lat": -33.4250, "lon": -70.6330, "tz_hours": -4,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 15),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    scrub = kit.mat("cristobal_scrub", "#7E9055", 0.95)
    scrub2 = kit.mat("cristobal_scrub2", "#8FA162", 0.95)
    white = kit.mat("virgen_white", "#F5F3EE", 0.6)
    rock = kit.mat("andes_rock", "#7B7A86", 0.9)
    snow = kit.mat("andes_snow", "#F3F5F8", 0.6)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # the Andes, far back, with snow on top
    for x, r in ((-15, 7.0), (0, 8.0), (15, 7.0)):
        top = -1.0 + r * 1.5
        kit.cyl("andes", (x, 20.0, (top - 1.0) / 2), r, top + 1.0, rock, 7, r2=0.0)
        kit.cyl("andes_snow", (x, 20.0, top - 1.4), r * 0.32, 2.8, snow, 7, r2=0.0)
    # the hill
    for x, y, z, r, sq, mat in [(0, 8, -5, 18, 0.9, scrub), (-5, 6, 4, 10, 0.9, scrub2), (3, 7, 9, 8, 0.85, scrub)]:
        kit.ico("hill", (x, y, z), r, mat, squash=sq)
    kit.cyl("summit", (1.0, 7.0, 15.4), 3.4, 1.0, M.stone, 16)
    # the Virgin on her pedestal
    vx, vy, vz = 1.0, 7.0, 15.9
    kit.box("pedestal", (vx, vy, vz), (2.6, 2.6, 4.2), white, base=True)
    kit.box("pedestal_cap", (vx, vy, vz + 4.2), (3.0, 3.0, 0.4), white, base=True)
    z = vz + 4.6
    kit.cyl("virgin_robe", (vx, vy, z + 2.4), 0.95, 4.8, white, 12, r2=0.45)
    kit.ico("virgin_head", (vx, vy, z + 5.2), 0.48, white)
    for sx in (-1, 1):
        kit.beam("virgin_arm", (vx + sx * 0.4, vy, z + 4.3), (vx + sx * 1.6, vy - 0.3, z + 3.6), 0.32, white)
    kit.ico("virgin_crown", (vx, vy, z + 5.85), 0.22, M.bulb)
    kit.box("chapel", (vx - 3.6, vy + 1.0, 15.9), (2.4, 3.0, 2.2), white, base=True)
    # the funicular
    kit.beam("funicular", (vx + 2.5, vy - 2.5, 15.8), (9.0, -6.0, 0.4), 0.35, M.pole)
    kit.box("funicular_car", (5.8, -0.4, 8.3), (1.4, 1.0, 1.1), kit.mat("funicular_car", "#C8302B", 0.5), base=True)
    # the city at the foot: Providencia towers on the right, low blocks left
    kit.building_row(-25, -8, -10.0, 6, (3, 6))
    kit.building_row(11, 25, -10.0, 6, (8, 16))
    for x in (-22, -16, -2, 6):
        kit.tree(x, -15.5, 0.85)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-18, -16.5), (18, -16.5)))
    traffic(kit, [(-14, 0, "#F2F0EA"), (2, 1, "#B03A2E", "bus"), (15, 0, "#2B2D33")])
