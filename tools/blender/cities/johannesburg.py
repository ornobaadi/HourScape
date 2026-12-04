"""Johannesburg: Ponte City, the hollow 54-storey cylinder of Berea with
its illuminated crown, and the Hillbrow Tower's needle and pod behind it;
jacarandas in bloom and minibus taxis.

Checked against the Wikipedia photos this session (shape and colour
only): Ponte is a tall cylinder of horizontal window bands under a deep
illuminated advertising crown (shown here as a plain blue band, no
lettering); the Hillbrow (Telkom Joburg) Tower is a slender concrete
shaft with a multi-deck pod near the top and a lattice antenna mast.
From memory, not verified: Ponte 173 m (1975), Hillbrow 269 m (1971).
Scale: 1 unit = 5.4 m; the towers' spacing is compressed.
Rights: see PROVENANCE.md."""
import math

from cities._common import lamps

CITY = {
    "id": "johannesburg",
    "title": "Ponte City",
    "places": ["johannesburg-za"],
    "lat": -26.1906,
    "lon": 28.0563,
    "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 104,
    "target": (2.0, 0, 25),
}

S = 1 / 5.4


def build(kit):
    M, rnd = kit.M, kit.rnd
    concrete = kit.mat("ponte_concrete", "#A9A59C", 0.85)
    kit.set_walls(["#C9C2B4", "#B7B9B6", "#D4C7B0", "#A9AFB4", "#CDBBA6"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("berea", (0, 0, 0), (50, 34, 0.06), kit.mat("berea_paving", "#B8B0A2"), base=True)

    ponte(kit, -2.0, 2.0, concrete)
    hillbrow(kit, 13.0, 15.0, concrete)
    for ang in (-120, -60, -15):
        a = math.radians(ang)
        kit.floodlight((-2 + math.cos(a) * 18, 2 + math.sin(a) * 18, 2.0), (-2, 2, 16), energy=24000, cone_deg=40)

    # Hillbrow's slab blocks around them
    for x, y, w, d, h in [(-20, 12, 7, 8, 22), (-20, -3, 6, 9, 15), (19, 0, 7, 8, 18), (21, -12, 6, 6, 12),
                          (5, 20, 6, 6, 16), (-12, 21, 7, 5, 19)]:
        kit.building(x, y, w, d, h, rooftop_tank=0.5, stair_room=0.5)
    jacaranda = [kit.mat("jacaranda", "#8C6FC9"), kit.mat("jacaranda2", "#A486D8")]
    for x, y in [(-14, -14), (-8, -13), (6, -14), (13, -13), (20, -14), (-22, -13)]:
        kit.cyl("trunk", (x, y, 1.3), 0.22, 2.6, M.trunk, 6)
        kit.ico("bloom", (x, y, 3.4), rnd.uniform(1.7, 2.1), rnd.choice(jacaranda), squash=0.8)
    lamps(kit, ((-16, -16.5), (0, -16.5), (16, -16.5)))
    for x, lane in [(-15, 0), (-3, 1), (9, 0)]:  # white minibus taxis
        kit.vehicle(x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, "#EEECE6", "van")
    kit.vehicle(20, -23.8, math.pi, "#C8322A", "car")


def ponte(kit, x, y, concrete):
    e = kit.empty("PonteCity", (x, y, 0))
    R, H = 7.2, 173 * S
    kit.cyl("podium", (0, 0, 1.6), R + 1.6, 3.2, concrete, 32, e)
    floors = 54
    fh = (H - 3.2 - 5.0) / floors
    z = 3.2
    for f in range(floors):  # alternating concrete spandrels and window bands
        kit.cyl("spandrel", (0, 0, z + fh * 0.25), R, fh * 0.5, concrete, 40, e)
        kit.cyl("windows", (0, 0, z + fh * 0.75), R - 0.12, fh * 0.5, kit.M.window_glow, 40, e)
        z += fh
    for k in range(20):  # vertical mullion ribs
        a = 2 * math.pi * k / 20
        kit.box("rib", (math.cos(a) * R, math.sin(a) * R, 3.2), (0.22, 0.3, z - 3.2), concrete, e, rot=(0, 0, a),
                base=True)
    sign = kit.mat("ponte_crown", "#1E6FC0", 0.4, "#5FB0FF", 4.0, night=True)
    kit.cyl("crown", (0, 0, z + 2.5), R + 0.25, 5.0, sign, 40, e)
    kit.cyl("crown_rim", (0, 0, z + 5.1), R + 0.3, 0.25, concrete, 40, e)
    kit.cyl("crown_top", (0, 0, z + 5.3), R - 0.5, 0.3, concrete, 40, e)


def hillbrow(kit, x, y, concrete):
    e = kit.empty("HillbrowTower", (x, y, 0))
    kit.cyl("base", (0, 0, 1.0), 3.0, 2.0, concrete, 16, e)
    kit.cyl("shaft", (0, 0, 2.0 + 18.5), 1.5, 37.0, concrete, 20, e, r2=1.2)
    z = 39.0
    for k, (r, h) in enumerate([(2.6, 1.0), (2.9, 1.2), (2.6, 1.0), (2.3, 1.0)]):  # pod decks
        kit.cyl("deck", (0, 0, z + h / 2), r, h, concrete, 24, e)
        kit.cyl("deck_glass", (0, 0, z + h + 0.3), r - 0.2, 0.6, kit.M.window_glow, 24, e)
        z += h + 0.6
    kit.cyl("upper_shaft", (0, 0, z + 2.0), 1.0, 4.0, concrete, 16, e)
    z += 4.0
    for k in range(3):  # lattice antenna mast, tapering in stages
        r0, r1 = 0.7 - k * 0.2, 0.5 - k * 0.15
        for i in range(4):
            a = math.pi / 4 + i * math.pi / 2
            kit.beam("mast_leg", (math.cos(a) * r0, math.sin(a) * r0, z), (math.cos(a) * r1, math.sin(a) * r1, z + 3.0),
                     0.08, kit.M.iron, e)
        z += 3.0
    kit.cyl("mast_tip", (0, 0, z + 1.0), 0.05, 2.0, kit.M.iron, 6, e)
    kit.ico("beacon", (0, 0, z + 2.1), 0.14, kit.mat("beacon_red", "#D02A2A", 0.4, "#FF4040", 6.0, night=True), e)
