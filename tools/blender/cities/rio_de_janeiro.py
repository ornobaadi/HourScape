"""Rio de Janeiro: Christ the Redeemer on the Corcovado peak above the
forest, Sugarloaf Mountain across Guanabara Bay, Copacabana's wave
promenade.

Proportions from memory of published figures, not verified this session:
statue 30 m on an 8 m pedestal, arms ~28 m across, soapstone over concrete,
on a ~700 m granite peak. The peak is heavily compressed and the statue
enlarged so it reads. Rights note: the statue's image is claimed by the
Archdiocese of Rio; see PROVENANCE.md."""
import math

from cities._common import lamps

CITY = {
    "id": "rio_de_janeiro",
    "national_of": "BR",
    "title": "Christ the Redeemer",
    "places": ["rio-de-janeiro-br"],
    "lat": -22.9519,
    "lon": -43.2105,
    "tz_hours": -3,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (2.5, 0, 20),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    granite = kit.mat("rio_granite", "#7F7A72", 0.9)
    forest = [kit.mat("mata1", "#2F6B3A"), kit.mat("mata2", "#3D7D43"), kit.mat("mata3", "#25592F")]
    soapstone = kit.mat("soapstone", "#E9E6DE", 0.6, "#FFF4DC", 1.4, night=True)
    sand = kit.mat("copacabana_sand", "#EEDDB4")
    kit.set_walls(["#F1EADB", "#E8D7B8", "#D9E3E8", "#F4E6D0"])

    kit.diorama(52)
    kit.water(0, 0, 52, 52)
    # Copacabana: beach, the black-and-white wave promenade, apartment blocks
    kit.box("beach", (0, -17.5, 0), (52, 6, 0.12), sand, base=True)
    kit.box("promenade", (0, -13.6, 0), (52, 2.0, 0.14), M.marble, base=True)
    for k in range(26):
        kit.box("wave", (-25 + k * 2.0, -13.6 + 0.4 * math.sin(k * 1.2), 0.14), (1.2, 0.35, 0.02),
                kit.mat("wave_black", "#1E1F22"), base=True, rot=(0, 0, 0.5 * math.cos(k * 1.2)))
    x = -25.0
    while x < 25:
        w = rnd.uniform(3.6, 4.8)
        kit.building(x + w / 2, -9.5, w - 0.4, 5.0, rnd.uniform(7, 13), rooftop_tank=0, stair_room=0.3)
        x += w
    for x in range(-24, 25, 4):
        kit.palm(x + 1, -15.6, 0.85)
    for k in range(6):
        kit.cyl("umbrella", (-20 + k * 7, -18.5, 1.6), 0.9, 0.35, kit.mat(f"umb{k % 3}", ["#F2C230", "#2E62B5", "#C83A32"][k % 3]),
                8, r2=0.1)

    # Corcovado: a steep forested peak with the bare granite summit
    cx, cy = 4.0, 9.0
    kit.lathe("corcovado", [(15, 0), (12, 5), (8.5, 11), (5.5, 16), (3.2, 19.5), (1.6, 21.5), (0, 22)], forest[0],
              18, (cx, cy, 0), sx=1.0, sy=0.62)
    kit.lathe("summit", [(3.4, 19.0), (2.2, 21.2), (1.4, 22.2), (0, 22.4)], granite, 12, (cx, cy, 0))
    for _ in range(46):
        a = rnd.uniform(0, 2 * math.pi)
        d = rnd.uniform(2.5, 14)
        h = 22 * max(0.0, 1 - (d / 15.0) ** 1.4)
        kit.ico("canopy", (cx + math.cos(a) * d, cy + math.sin(a) * d * 0.62, h + 0.3), rnd.uniform(1.0, 1.7),
                rnd.choice(forest), squash=0.75)
    redeemer(kit, cx, cy, 22.2, soapstone)

    # Sugarloaf at the back-left, rising from the bay
    kit.lathe("sugarloaf", [(5.0, 0), (4.6, 4), (3.9, 8), (2.8, 11), (1.4, 12.6), (0, 13)], granite, 16,
              (-17.0, 17.0, 0), sx=0.85, sy=1.0)
    kit.lathe("urca", [(4.0, 0), (3.0, 3.5), (1.5, 5.2), (0, 5.6)], forest[1], 12, (-10.5, 19.5, 0))
    kit.beam("cable", (-10.5, 19.5, 5.6), (-17.0, 17.0, 13.0), 0.05, M.iron)
    kit.box("cablecar", (-13.7, 18.2, 8.6), (0.7, 0.6, 0.6), kit.mat("cablecar", "#C83A32"), base=True)
    lamps(kit, ((-18, -12.4), (-6, -12.4), (6, -12.4), (18, -12.4)), height=4.0)
    kit.floodlight((cx + 6, cy - 9, 18.0), (cx, cy, 27), energy=9000, cone_deg=30)
    kit.floodlight((cx - 6, cy - 8, 18.0), (cx, cy, 27), energy=7000, cone_deg=30)
    kit.boat(10, -22, 0.2, 6.0, "#F4F1E6")
    kit.boat(-4, 19, 2.8, 5.0, "#F4F1E6", cabin=False)


def redeemer(kit, x, y, z, stone):
    """Art Deco statue: pedestal, robe widening slightly to the hem, arms
    outstretched, head bowed a little. Enlarged ~2x so it reads at size."""
    e = kit.empty("Redeemer", (x, y, z), (0, 0, math.radians(-10)))
    kit.box("pedestal", (0, 0, 0), (2.0, 2.0, 2.4), stone, e, base=True)
    kit.box("pedestal_cap", (0, 0, 2.4), (2.3, 2.3, 0.25), stone, e, base=True)
    zb = 2.65
    kit.lathe("robe", [(0.95, zb), (0.85, zb + 2.0), (0.78, zb + 4.0), (0.82, zb + 5.6), (0.6, zb + 6.3), (0.3, zb + 6.5)],
              stone, 12, (0, 0, 0), e, sx=1.0, sy=0.7)
    kit.box("fold", (0, -0.55, zb), (0.25, 0.12, 5.4), stone, e, base=True)
    span = 7.0                       # 28 m arms, statue scaled up
    kit.box("arms", (0, 0, zb + 5.5), (span, 0.55, 0.55), stone, e, base=True)
    kit.box("sleeves", (0, 0.05, zb + 5.1), (span * 0.62, 0.62, 0.55), stone, e, base=True)
    for sx in (-1, 1):
        kit.box("hand", (sx * (span / 2 + 0.15), 0, zb + 5.35), (0.3, 0.35, 0.75), stone, e, base=True)
    kit.cyl("neck", (0, 0, zb + 6.55), 0.22, 0.3, stone, 8, e)
    kit.ico("head", (0, -0.08, zb + 7.0), 0.48, stone, e, squash=1.15)
