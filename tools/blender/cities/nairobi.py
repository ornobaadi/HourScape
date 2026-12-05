"""Nairobi: the Kenyatta International Convention Centre: the banded
cylindrical tower with its saucer crown, and beside it the plenary hall's
faceted cone roof modelled on a traditional African hut. Acacias and
matatus.

Checked against the Wikipedia photo this session (shape and colour only):
the tower is a cylinder of alternating ochre-brown horizontal bands
(floor slabs with deep sunshades) and dark window strips, topped by a
wider flat crown; the hall roof is a steep faceted cone with ribs in a
brown-copper tone. From the article: 28 storeys (32 by some counts),
~105 m, architect Karl Henrik Nostvik with David Mutiso, opened 1973.
Diameter and roof sizes from the photo's proportions, not measured.
Scale: 1 unit = 2.6 m. Rights: post-1970 architecture, see PROVENANCE.md."""
import math

from cities._common import lamps, wash

CITY = {
    "id": "nairobi",
    "national_of": "KE",
    "title": "Kenyatta International Convention Centre",
    "places": ["nairobi-ke"],
    "lat": -1.2886,
    "lon": 36.8231,
    "tz_hours": 3,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 21),
}

S = 1 / 2.6


def build(kit):
    M, rnd = kit.M, kit.rnd
    ochre = kit.mat("kicc_ochre", "#9A6B47", 0.8)
    ochre_lt = kit.mat("kicc_ochre_lt", "#B98A62", 0.8)
    crown = kit.mat("kicc_crown", "#55504B", 0.55)
    copper = kit.mat("kicc_copper", "#7E5638", 0.6)
    concrete = kit.mat("kicc_concrete", "#CFC6B6", 0.85)
    kit.set_walls(["#D9D3C7", "#C6CBD0", "#E3D6BF", "#BFC4BA"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("courtyard", (0, -3.0, 0), (44, 28, 0.06), kit.mat("kicc_paving", "#C9B99E"), base=True)
    kit.box("podium", (-2.0, 9.0, 0), (36, 12, 2.6), concrete, base=True)

    tower(kit, 7.0, 6.0, ochre, ochre_lt, crown)
    hall(kit, -11.0, 7.5, copper, concrete)
    wash(kit, (7.0, 6.0, 0.0), 42.0, 6.0, energy=0.8)
    wash(kit, (-11.0, 7.5, 0.0), 12.0, 9.0, energy=0.6)

    # Jomo Kenyatta's seated statue on its plinth in the courtyard
    bronze = kit.mat("statue_bronze", "#4A3B2E", 0.5)
    kit.box("statue_plinth", (-4.0, -7.0, 0), (2.2, 2.2, 1.6), concrete, base=True)
    kit.box("statue_seat", (-4.0, -6.8, 1.6), (1.1, 0.9, 0.8), bronze, base=True)
    kit.box("statue_body", (-4.0, -6.9, 2.4), (0.8, 0.55, 1.1), bronze, base=True)
    kit.ico("statue_head", (-4.0, -6.95, 3.75), 0.3, bronze)
    for sx in (-1, 1):  # flags along the courtyard
        for k in range(3):
            x = sx * (14 + k * 2.4)
            kit.cyl("flagpole", (x, -12.0, 3.0), 0.06, 6.0, M.iron, 6)
            kit.box("flag", (x + 0.7, -12.0, 5.2), (1.3, 0.05, 0.8),
                    kit.mat(f"ke_flag{k}", ["#1B1B1B", "#B4232A", "#1F6B3A"][k], 0.6), base=True)
    # acacias: flat umbrella canopies
    for x, y in [(-22, -14), (-19, -4), (21, -14), (22, -4), (-22, 17), (23, 18), (14, -9)]:
        kit.stone_pine(x, y, rnd.uniform(0.75, 0.95))
    lamps(kit, ((-12, -16.5), (4, -16.5), (18, -16.5), (0, -2)))
    matatu = [("#C8322A", "#F2C230"), ("#2E2E36", "#3FB0E0"), ("#F2F0E8", "#2E8B45")]
    for (x, lane), (body, stripe) in zip([(-15, 0), (-2, 1), (13, 0)], matatu):
        v = kit.vehicle(x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, body, "van")
        kit.box("matatu_stripe", (0, 0, 0.75), (4.85, 2.04, 0.3), kit.mat(f"stripe_{stripe}", stripe, 0.5), v,
                base=True)
    kit.vehicle(21, -23.8, math.pi, "#E8E4DA", "car")


def tower(kit, x, y, ochre, ochre_lt, crown):
    e = kit.empty("KICCTower", (x, y, 0))
    R, floors, fh = 5.8, 28, 1.42
    kit.cyl("base", (0, 0, 1.4), R + 0.3, 2.8, ochre_lt, 32, e)
    z = 2.8
    for f in range(floors):
        kit.cyl("glass", (0, 0, z + 0.45), R - 0.35, 0.9, kit.M.window_glow, 32, e)
        kit.cyl("fin", (0, 0, z + 0.9 + 0.26), R, 0.52, ochre if f % 2 else ochre_lt, 32, e)
        z += fh
    # mullion piers between the bands
    for k in range(16):
        a = 2 * math.pi * k / 16
        kit.box("pier", (math.cos(a) * (R - 0.25), math.sin(a) * (R - 0.25), 2.8), (0.35, 0.35, z - 2.8), ochre, e,
                rot=(0, 0, a), base=True)
    # the saucer crown
    kit.lathe("crown", [(R - 0.2, z), (R + 1.3, z + 0.9), (R + 1.5, z + 1.4), (R + 1.2, z + 1.9), (2.0, z + 2.1),
                        (0, z + 2.1)], crown, 40, (0, 0, 0), e)
    glow = kit.mat("crown_glow", "#E8E2D2", 0.4, "#FFE2A8", 3.0, night=True)
    kit.lathe("crown_band", [(R + 1.52, z + 1.3), (R + 1.52, z + 1.5)], glow, 40, (0, 0, 0), e, caps=False)
    kit.cyl("roof_plant", (0, 0, z + 2.6), 1.6, 1.0, crown, 16, e)
    kit.cyl("mast", (0, 0, z + 4.4), 0.08, 2.6, kit.M.iron, 6, e)


def hall(kit, x, y, copper, concrete):
    """The plenary hall: low drum and a steep, faceted, slightly concave
    cone roof with ribs, like a hut."""
    e = kit.empty("KICCHall", (x, y, 0))
    kit.cyl("drum", (0, 0, 2.3), 8.2, 4.6, concrete, 24, e)
    for k in range(24):
        a = 2 * math.pi * (k + 0.5) / 24
        kit.box("drum_window", (math.cos(a) * 8.15, math.sin(a) * 8.15, 3.0), (0.25, 1.3, 2.2), kit.M.window_glow, e,
                rot=(0, 0, a), base=True)
    n = 16
    prof = [(9.4, 4.6), (7.4, 7.0), (5.2, 9.6), (3.0, 12.0), (0.9, 14.4), (0, 15.0)]
    kit.lathe("roof", prof, copper, n, (0, 0, 0), e)
    rib = kit.mat("hall_rib", "#5E3F2A", 0.6)
    for k in range(n):
        a = 2 * math.pi * k / n
        pts = [(math.cos(a) * r, math.sin(a) * r, z) for r, z in prof[:-1]]
        for p0, p1 in zip(pts, pts[1:]):
            kit.beam("rib", p0, p1, 0.22, rib, e)
    kit.cyl("roof_tip", (0, 0, 15.4), 0.14, 1.2, rib, 6, e)
