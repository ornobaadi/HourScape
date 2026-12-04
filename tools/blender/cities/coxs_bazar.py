"""Cox's Bazar: the sea beach, the longest natural sand beach in the world.

Checked against a Wikipedia photo (4 Dec 2026): flat wide sand, rows of
wooden lounge chairs and beach umbrellas facing the Bay of Bengal, gentle
surf lines, the sun setting over the sea. Details added from common
knowledge: the colourful wooden fishing boats pulled up on the sand, the
green Himchari hills to the south and hotels behind the dunes.
Not to scale. 1 unit = 1.2 m."""
import math

from cities._common import lamps

CITY = {
    "id": "coxs_bazar",
    "title": "Cox's Bazar Sea Beach",
    "places": ["coxs-bazar-bd"],
    "lat": 21.4272, "lon": 91.9734, "tz_hours": 6,
    "north_deg": 0.0,
    "ortho_scale": 92,
    "target": (2.5, 0, 10),
}

UMBRELLAS = ["#E8483A", "#F2C200", "#2E62B5", "#1F9A6A", "#F28C28", "#E8483A"]


def fishing_boat(kit, x, y, yaw, colour):
    """Sampan-style wooden boat: long low hull with a high curved prow."""
    e = kit.empty("fishing_boat", (x, y, 0.1), (0, 0, yaw))
    wood = kit.mat("boat_wood", "#7A4E2E", 0.8)
    paint = kit.mat(f"boat_{colour}", colour, 0.6)
    kit.prism("hull", [(-4.0, -0.9), (2.6, -0.9), (4.2, 0), (2.6, 0.9), (-4.0, 0.9)], 0.9, wood, parent=e)
    kit.prism("band", [(-4.0, -0.92), (2.6, -0.92), (4.22, 0), (2.6, 0.92), (-4.0, 0.92)], 0.25, paint, z=0.9, parent=e)
    kit.beam("prow", (3.6, 0, 0.9), (4.6, 0, 2.6), 0.3, wood, e)
    kit.beam("stern", (-3.8, 0, 0.9), (-4.4, 0, 1.9), 0.3, wood, e)
    kit.box("canopy", (-1.4, 0, 1.15), (2.2, 1.6, 0.9), kit.mat("thatch", "#B48A54", 0.9), e, base=True)
    return e


def build(kit):
    M, rnd = kit.M, kit.rnd
    sand = kit.mat("beach_sand", "#E9D3A6", 0.95)
    wet = kit.mat("wet_sand", "#CDB488", 0.9)
    foam = kit.mat("foam", "#F7F8F5", 0.4)
    kit.set_walls(["#F4F1EA", "#E9E1CE", "#DDE8EE", "#F2DCCB"])
    kit.diorama(52)
    kit.box("sand", (0, 4.0, 0), (52, 44, 0.08), sand, base=True)
    kit.box("wet_sand", (-3, -10.0, 0.0), (46, 4.0, 0.1), wet, base=True)
    kit.water(0, -19.0, 52, 14, z=0.12)  # Bay of Bengal along the front
    for k, (y, w) in enumerate([(-12.3, 40), (-15.5, 46), (-19.0, 50)]):  # surf lines
        kit.box("surf", (rnd.uniform(-2, 2), y, 0.2), (w, 0.35, 0.05), foam, base=True)
    # chairs and umbrellas in rows facing the sea
    for row, y in enumerate((-4.0, 1.0)):
        for k in range(6):
            x = -17 + k * 6.2 + row * 2.0
            col = kit.mat(f"umb_{UMBRELLAS[(k + row) % 6]}", UMBRELLAS[(k + row) % 6], 0.7)
            kit.cyl("umb_pole", (x, y + 0.6, 1.4), 0.07, 2.8, M.pole, 6)
            kit.cyl("umbrella", (x, y + 0.6, 2.9), 2.0, 0.55, col, 12, r2=0.12)
            for sx in (-0.9, 0.9):
                c = kit.empty("chair", (x + sx, y, 0.08))
                kit.box("seat", (0, 0.3, 0.35), (0.8, 1.6, 0.12), kit.mat("chair_wood", "#8E6A44", 0.8), c, base=True)
                kit.box("back", (0, 1.1, 0.45), (0.8, 0.12, 0.9), kit.mat("chair_wood", "#8E6A44", 0.8), c,
                        rot=(math.radians(-25), 0, 0), base=True)
    for (x, y, yaw, c) in [(15, -7.5, 0.3, "#2E62B5"), (20, -3, -0.5, "#E8483A"), (-21, -7, 0.1, "#1F9A6A")]:
        fishing_boat(kit, x, y, yaw, c)
    # Himchari hills to the right/back, hotels and casuarinas behind the dunes
    green = kit.mat("hill_green", "#4E8A44", 0.9)
    for x, y, h, w in [(19, 18, 14, 14), (24, 10, 9, 8)]:
        kit.prism("hill", [(-w / 2, -w / 2), (w / 2, -w / 2), (w / 2, w / 2), (-w / 2, w / 2)], h, green,
                  loc=(x, y, 0), top_scale=0.25)
    kit.building_row(-25.5, 10, 21.0, 7.0, (8, 16))
    for k in range(9):
        kit.conifer(-24 + k * 4.2, 13.5, rnd.uniform(0.9, 1.2))
    lamps(kit, ((-16, 9), (-4, 9), (8, 9)), height=4.0)
