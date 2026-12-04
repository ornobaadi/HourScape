"""Seattle: the Space Needle at Seattle Center, the monorail, evergreens.

Proportions from memory of published figures, not verified this session:
~184 m; three pairs of legs pinched to a waist then flaring out under the
"halo" top house (~42 m across, at ~158 m) with its observation deck and
roof, then a spire. Scale: 1 unit = 3.5 m. Rights note: the Space Needle's
shape is a registered trademark; see PROVENANCE.md."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "seattle",
    "title": "Space Needle",
    "places": ["seattle-us"],
    "lat": 47.6205,
    "lon": -122.3493,
    "tz_hours": -8,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 22),
}

S = 1 / 3.5


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("needle_white", "#EEEDE8", 0.5)
    orange = kit.mat("galaxy_gold", "#E3962B", 0.5, "#FFB860", 1.2, night=True)
    kit.set_walls(["#C9D3DD", "#B6C5D2", "#D9D4CB", "#A9B8C6"])
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("center_lawn", (0, 2, 0), (44, 34, 0.08), M.grass, base=True)
    kit.lathe("plaza", [(9.0, 0.08), (9.0, 0.14)], M.plaza, 32, (2.0, 4.0, 0))

    needle(kit, 2.0, 4.0, white, orange)
    # monorail on its concrete beam along the left
    for y in range(-16, 24, 4):
        kit.box("monorail_pier", (-17.0, y, 0), (0.8, 0.8, 5.0), M.stone, base=True)
    kit.box("monorail_beam", (-17.0, 4, 5.0), (1.0, 42, 0.8), M.stone, base=True)
    mono = kit.mat("monorail", "#C8322A", 0.4)
    kit.box("monorail_car", (-17.0, -2, 5.8), (1.6, 14, 1.8), mono, base=True)
    kit.box("monorail_win", (-17.0, -2, 6.6), (1.65, 13.4, 0.6), kit.M.window_glow, base=True)
    for x, y in [(-22, -10), (-22, 0), (-22, 12), (21, -12), (22, -2), (21, 10), (14, 20), (-8, 20)]:
        kit.conifer(x, y, 1.3)
    kit.building(20.5, 19, 7, 7, 16, rooftop_tank=0, stair_room=0)
    lamps(kit, ((-12, -16.5), (12, -16.5), (10, 12), (-6, 12)))
    kit.floodlight((10, -6, 0.6), (2, 4, 40), energy=14000, cone_deg=22)
    kit.floodlight((-6, -6, 0.6), (2, 4, 40), energy=10000, cone_deg=22)
    traffic(kit, [(-14, 0, "#E8E4DA"), (-1, 1, "#3B4A5E"), (12, 0, "#2E7D54", "bus")])


def needle(kit, x, y, white, orange):
    e = kit.empty("SpaceNeedle", (x, y, 0))
    top = 158 * S
    waist = 115 * S
    # three pairs of legs: from a wide base in to the waist, out again to the halo
    for k in range(3):
        a = math.radians(90 + 120 * k)
        for off in (-0.28, 0.28):
            b = a + off
            p0 = (math.cos(b) * 7.5, math.sin(b) * 7.5, 0)
            p1 = (math.cos(a + off * 0.35) * 1.5, math.sin(a + off * 0.35) * 1.5, waist)
            p2 = (math.cos(a + off * 0.5) * 3.2, math.sin(a + off * 0.5) * 3.2, top - 1.2)
            kit.beam("leg", p0, p1, 0.55, white, e)
            kit.beam("leg_up", p1, p2, 0.45, white, e)
        kit.beam("leg_tie", (math.cos(a) * 4.6, math.sin(a) * 4.6, 12.0), (math.cos(a + 2.09) * 4.6, math.sin(a + 2.09) * 4.6,
                                                                              12.0), 0.25, white, e)
    kit.cyl("core", (0, 0, top / 2), 0.9, top, white, 12, e)
    kit.cyl("elevator", (0, -1.0, top / 2), 0.45, top, orange, 8, e)
    kit.cyl("skyline_level", (0, 0, 100 * S), 2.3, 1.0, white, 16, e)
    # the halo top house: a flying-saucer of rings, with the glass deck
    z = top - 1.2
    prof = [(1.4, z), (4.8, z + 1.6), (6.0, z + 2.4), (6.0, z + 3.2), (5.2, z + 3.6), (5.4, z + 4.2), (5.0, z + 5.2),
            (2.6, z + 6.0), (1.0, z + 6.3)]
    kit.lathe("halo", prof, white, 32, (0, 0, 0), e)
    kit.lathe("deck_glass", [(6.02, z + 2.5), (6.02, z + 3.1)], kit.M.window_glow, 32, (0, 0, 0), e, caps=False)
    kit.lathe("rotating_glass", [(5.42, z + 4.25), (5.2, z + 5.0)], kit.M.window_glow, 32, (0, 0, 0), e, caps=False)
    kit.lathe("halo_ring", [(6.6, z + 2.0), (6.6, z + 2.3)], orange, 32, (0, 0, 0), e, caps=False)
    kit.cyl("spire", (0, 0, z + 6.3 + 3.0), 0.25, 6.0, white, 8, e, r2=0.06)
    kit.ico("beacon", (0, 0, z + 12.5), 0.22, kit.M.bulb, e)
