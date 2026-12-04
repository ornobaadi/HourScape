"""Kyoto: Kinkaku-ji, the Golden Pavilion, mirrored in the Kyōko-chi pond
with its pine islands; maples on the hill behind.

Proportions from memory of published figures, not verified this session:
a three-storey pavilion ~12.5 m tall; the ground floor plain natural wood
with white panels, the upper two covered in gold leaf; shingle roofs with
deep eaves and a bronze phoenix on top. The pavilion is enlarged
relative to the pond (1 unit = 0.6 m for the building)."""
import math

from cities._common import lamps

CITY = {
    "id": "kyoto",
    "title": "Kinkaku-ji",
    "places": ["kyoto-jp"],
    "lat": 35.0394,
    "lon": 135.7292,
    "tz_hours": 9,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    gold = kit.mat("gold_leaf", "#E3B13A", 0.25, "#FFD27A", 1.0, night=True)
    wood = kit.mat("hinoki", "#8A6A4A", 0.8)
    plaster = kit.mat("white_plaster", "#F2EEE4", 0.8)
    shingle = kit.mat("cypress_bark_roof", "#4A3B30", 0.85)
    maple = [kit.mat("momiji_red", "#C8432A"), kit.mat("momiji_orange", "#E07B39"), kit.mat("momiji_green", "#4E8A47")]
    kit.diorama(52)
    kit.water(-2.0, -7.0, 44, 26)            # Kyōko-chi
    for (ix, iy, r) in [(-12, -9, 3.2), (6, -12, 2.4), (-2, -15, 1.6), (14, -6, 1.8)]:
        kit.lathe("island", [(r, 0), (r * 0.7, 0.8), (0, 1.1)], kit.mat("moss", "#5E8A4A"), 12, (ix, iy, 0))
        kit.cyl("pine_trunk", (ix, iy, 1.8), 0.15, 1.6, M.trunk, 6)
        kit.ico("pine_top", (ix + 0.3, iy, 2.8), r * 0.55, M.leaves[2], squash=0.45)
    for k in range(7):  # rocks in the pond
        kit.ico("rock", (rnd.uniform(-20, 16), rnd.uniform(-18, 2), 0.2), rnd.uniform(0.4, 0.9),
                kit.mat("pond_rock", "#6E6A62"), squash=0.6)
    kit.box("bank", (0, 15.5, 0), (52, 21, 0.3), kit.mat("moss_ground", "#6E9A55"), base=True)
    pavilion(kit, 5.0, 8.0, gold, wood, plaster, shingle)
    # maples and pines on the hill behind
    for _ in range(26):
        x, y = rnd.uniform(-25, 25), rnd.uniform(14, 25)
        kit.cyl("trunk", (x, y, 1.2), 0.2, 2.4, M.trunk, 6)
        kit.ico("maple", (x, y, 3.4), rnd.uniform(1.5, 2.3), rnd.choice(maple), squash=0.8)
    for x in (-22, -18, 20, 23):
        kit.conifer(x, 6, 1.2)
    lamps(kit, ((-14, 6.5), (16, 6.5)), height=3.5)
    kit.floodlight((-4, -16, 0.4), (5, 8, 6), energy=12000, cone_deg=45)
    kit.floodlight((16, -10, 0.4), (5, 8, 6), energy=8000, cone_deg=45)


def roof(kit, e, z, w, d, h, shingle, eave=1.4):
    kit.box("eave", (0, 0, z), (w + 2 * eave, d + 2 * eave, 0.3), shingle, e, base=True)
    kit.prism("roof", [(-w / 2 - eave, -d / 2 - eave), (w / 2 + eave, -d / 2 - eave), (w / 2 + eave, d / 2 + eave),
                       (-w / 2 - eave, d / 2 + eave)], h, shingle, z=z + 0.3, parent=e, top_scale=0.42)


def pavilion(kit, x, y, gold, wood, plaster, shingle):
    e = kit.empty("Kinkakuji", (x, y, 0), (0, 0, math.radians(-12)), scale=1.45)
    kit.box("stone_base", (0, 0, 0), (11.5, 8.5, 0.8), kit.mat("base_stone", "#8E8A80"), e, base=True)
    # first floor (Hōsui-in): natural wood posts, white panels, open veranda
    kit.box("floor1", (0, 0, 0.8), (10.0, 7.5, 3.6), plaster, e, base=True)
    for k in range(7):
        for sy in (-1, 1):
            kit.box("post", (-5.0 + k * (10.0 / 6), sy * 3.75, 0.8), (0.3, 0.3, 3.6), wood, e, base=True)
    kit.box("shutters", (0, -3.76, 1.4), (9.0, 0.08, 1.8), wood, e, base=True)
    kit.box("veranda", (-6.2, 0, 0.8), (2.4, 5.0, 0.25), wood, e, base=True)
    # second floor (Chōon-dō): gold walls with balcony
    kit.box("floor2_deck", (0, 0, 4.4), (11.2, 8.6, 0.3), wood, e, base=True)
    kit.box("floor2", (0, 0, 4.7), (9.6, 7.2, 3.2), gold, e, base=True)
    kit.box("balcony_rail", (0, 0, 4.7), (11.0, 8.4, 0.7), gold, e, base=True)
    roof(kit, e, 7.9, 9.6, 7.2, 1.1, shingle, eave=1.1)
    # third floor (Kukkyō-chō): square, gold, bell-shaped (katomado) windows
    kit.box("floor3", (0, 0, 9.3), (6.0, 6.0, 2.8), gold, e, base=True)
    for k in (-1, 1):
        kit.opening("katomado", (k * 1.5, -3.0 + 0.25, 9.7), 1.0, 1.8, 0.3, kit.M.dark, e)
    roof(kit, e, 12.1, 6.0, 6.0, 2.2, shingle, eave=1.5)
    kit.box("ridge_cap", (0, 0, 14.6), (1.6, 1.6, 0.3), gold, e, base=True)
    # the phoenix (hōō)
    kit.box("phoenix_body", (0, 0, 14.9), (0.4, 1.0, 0.6), gold, e, base=True)
    kit.box("phoenix_wings", (0, 0.1, 15.3), (1.4, 0.15, 0.5), gold, e, base=True, rot=(0, 0, 0))
    kit.beam("phoenix_tail", (0, 0.4, 15.3), (0, 1.2, 16.0), 0.15, gold, e)
