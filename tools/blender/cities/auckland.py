"""Auckland: the Sky Tower over the CBD, the Waitematā Harbour with
sailboats ("City of Sails"), pōhutukawa trees.

Proportions from memory of published figures, not verified this session:
328 m; a slender concrete shaft on eight splayed legs, a multi-level pod
(observation decks and revolving restaurant) at ~186-220 m, the SkyDeck
above it, then a long antenna mast. Scale: 1 unit = 5.2 m.
Rights note: the tower's image is a trademark of its operator."""
import math

from cities._common import lamps

CITY = {
    "id": "auckland",
    "national_of": "NZ",
    "title": "Sky Tower",
    "places": ["auckland-nz"],
    "lat": -36.8485,
    "lon": 174.7622,
    "tz_hours": 12,
    "north_deg": 0.0,
    "ortho_scale": 102,
    "target": (2.0, 0, 23),
}

S = 1 / 5.2


def build(kit):
    M, rnd = kit.M, kit.rnd
    concrete = kit.mat("skytower_concrete", "#D9D7D0", 0.75)
    kit.set_walls(["#C9D3DD", "#B6C5D2", "#D9D4CB", "#A9B8C6", "#E2DED6"])
    kit.diorama(52)
    kit.water(0, -17.0, 52, 18)
    kit.box("wharf", (0, -7.6, 0), (52, 1.2, 0.7), M.stone, base=True)
    kit.box("cbd", (0, 9, 0), (52, 32, 0.06), M.plaza, base=True)
    tower(kit, 1.0, 7.0, concrete)
    for x, y, w, h in [(-20, 4, 6, 18), (-13, 14, 6, 24), (-21, 18, 5.5, 14), (12, 3, 6, 20), (19, 12, 6, 26), (12, 20, 5, 15),
                       (-6, 21, 5, 12)]:
        kit.building(x, y, w, w, h, rooftop_tank=0, stair_room=0.2)
    pohutukawa = kit.mat("pohutukawa_red", "#C8322A")
    for x in (-22, -14, -6, 10, 18):
        kit.cyl("trunk", (x, -5.5, 1.0), 0.25, 2.0, M.trunk, 6)
        kit.ico("pohutukawa", (x, -5.5, 2.8), 1.8, rnd.choice([pohutukawa, M.leaves[2]]), squash=0.75)
    for x, y, yaw in [(-14, -14, 0.3), (-4, -19, -0.2), (8, -13, 2.9), (17, -20, 0.1), (22, -12, 0.5)]:
        sailboat(kit, x, y, yaw)
    lamps(kit, ((-18, -7.0), (-6, -7.0), (6, -7.0), (18, -7.0)), height=4.0)
    kit.floodlight((8, -4, 0.6), (1, 7, 40), energy=14000, cone_deg=20)
    kit.floodlight((-6, -4, 0.6), (1, 7, 40), energy=10000, cone_deg=20)


def tower(kit, x, y, concrete):
    e = kit.empty("SkyTower", (x, y, 0))
    for k in range(8):  # eight splayed legs
        a = 2 * math.pi * k / 8
        kit.beam("leg", (math.cos(a) * 4.2, math.sin(a) * 4.2, 0), (math.cos(a) * 1.5, math.sin(a) * 1.5, 9.0), 0.7,
                 concrete, e)
    kit.cyl("shaft", (0, 0, 186 * S / 2), 1.6, 186 * S, concrete, 16, e, r2=1.35)
    z = 186 * S
    prof = [(1.4, z), (3.2, z + 1.0), (4.0, z + 2.0), (4.0, z + 3.4), (3.6, z + 4.0), (3.9, z + 4.4), (3.9, z + 5.6),
            (3.2, z + 6.4), (1.6, z + 7.0)]
    kit.lathe("pod", prof, concrete, 24, (0, 0, 0), e)
    kit.lathe("pod_glass", [(4.03, z + 2.2), (4.03, z + 3.2)], kit.M.window_glow, 24, (0, 0, 0), e, caps=False)
    kit.lathe("pod_glass2", [(3.93, z + 4.6), (3.93, z + 5.4)], kit.M.window_glow, 24, (0, 0, 0), e, caps=False)
    kit.cyl("skydeck_shaft", (0, 0, z + 7.0 + 2.5), 1.2, 5.0, concrete, 12, e)
    kit.cyl("skydeck", (0, 0, z + 12.4), 2.1, 1.4, concrete, 16, e)
    kit.lathe("skydeck_glass", [(2.12, z + 12.0), (2.12, z + 12.8)], kit.M.window_glow, 16, (0, 0, 0), e, caps=False)
    top = 328 * S
    kit.cyl("mast", (0, 0, (z + 13.1 + top) / 2), 0.6, top - z - 13.1, concrete, 8, e, r2=0.18)
    kit.ico("beacon", (0, 0, top + 0.2), 0.22, kit.M.bulb, e)


def sailboat(kit, x, y, yaw):
    e = kit.empty("sailboat", (x, y, 0.02), (0, 0, yaw))
    hull = kit.mat("hull_white", "#F4F1EA", 0.4)
    kit.prism("hull", [(-2.6, -0.7), (1.6, -0.7), (2.8, 0), (1.6, 0.7), (-2.6, 0.7)], 0.6, hull, parent=e)
    kit.cyl("mast", (0, 0, 0.6 + 3.0), 0.06, 6.0, kit.M.steel, 6, e)
    sail = kit.mat("sail", "#F7F6F2", 0.6)
    kit.mesh("mainsail", [(0.1, 0, 0.9), (-2.2, 0, 0.9), (0.1, 0, 6.4)], [[0, 1, 2]], sail, e)
    kit.mesh("jib", [(0.2, 0, 0.9), (2.4, 0, 0.8), (0.2, 0, 5.6)], [[0, 1, 2]], sail, e)
