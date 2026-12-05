"""Singapore: Marina Bay Sands across the bay, palms on the promenade,
bumboats.

Proportions (from memory of published figures, not verified this session): three 55-storey hotel towers
(~194 m), each two legs (one straight, one curving) leaning together like
playing cards; the boat-shaped SkyPark (~340 m long) spans all three and
cantilevers ~67 m past the north tower. Scale: 1 unit = 6.5 m.
Rights note: the building's image is a registered trademark; see
tools/blender/PROVENANCE.md."""
import math

CITY = {
    "id": "singapore",
    "national_of": "SG",
    "title": "Marina Bay Sands",
    "places": ["singapore-sg"],
    "lat": 1.2834,
    "lon": 103.8607,
    "tz_hours": 8,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}

S = 1 / 6.5


def build(kit):
    M, rnd = kit.M, kit.rnd
    facade = kit.building_mat("mbs_glass", "#BFCAD3", pitch=0.8, floor=1.0)
    deck = kit.mat("skypark", "#D9DEE3", 0.4, "#E8F0FF", 1.2, night=True)
    kit.set_walls(["#D6DDE3", "#C2CDD6", "#E5E2DA"])

    kit.diorama(52)
    kit.water(0, -14.5, 52, 23)  # Marina Bay
    kit.box("promenade", (0, -2.6, 0), (52, 1.0, 0.6), M.stone, base=True)
    kit.box("ground", (0, 12, 0), (52, 28, 0.06), M.plaza, base=True)

    xs = [-11.0, 0.0, 11.0]
    for x in xs:
        hotel_tower(kit, x, 8.0, facade)
    skypark(kit, 8.0, 194 * S, deck)
    kit.box("podium", (0, 1.8, 0), (38, 5, 3.0), M.buildings[1], base=True)
    kit.box("podium_glass", (0, -0.7, 0.4), (38, 0.1, 2.2), kit.M.window_glow, base=True)

    for x in range(-23, 24, 4):
        kit.palm(x + rnd.uniform(-0.6, 0.6), -1.4, rnd.uniform(0.7, 0.85))
    for p in [(-20, -2.1), (-6, -2.1), (8, -2.1), (21, -2.1)]:
        kit.lamp(*p, height=4.0)
    kit.floodlight((0, -6, 0.6), (0, 8, 20), energy=14000, cone_deg=60)
    for x, yy, yaw, col in [(-14, -10, 0.2, "#C9473A"), (2, -15, -0.1, "#D99A2B"), (15, -9, 2.8, "#3E7FB5"),
                            (-4, -20, 0.4, "#F4F1E6")]:
        kit.boat(x, yy, yaw, 6.0, col)


def side_extrude(kit, name, yz, x0, x1, mat):
    """Extrude a polygon drawn in the YZ plane along X (for the curved legs)."""
    n = len(yz)
    verts = [(x0, y, z) for y, z in yz] + [(x1, y, z) for y, z in yz]
    faces = [list(range(n)), list(range(2 * n - 1, n - 1, -1))]
    faces += [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
    return kit.mesh(name, verts, faces, mat)


def hotel_tower(kit, x, y, mat):
    H = 194 * S
    t = 37 * S / 2           # half thickness along the row
    # straight (west) leg at the back
    side_extrude(kit, "leg_straight", [(y + 0.4, 0), (y + 4.6, 0), (y + 4.6, H), (y + 0.4, H)], x - t, x + t, mat)
    # curving (east) leg in front: wide splay at the base, leaning onto the other
    front, back = [], []
    for i in range(9):
        u = i / 8
        z = H * u
        front.append((y - 9.0 + 8.0 * u ** 0.75, z))
        back.append((y - 4.6 + 4.6 * u ** 0.9, z))
    yz = front + list(reversed(back))
    side_extrude(kit, "leg_curved", yz, x - t, x + t, mat)
    kit.box("atrium_glass", (x, y - 1.8, 0), (2 * t - 0.6, 3.0, 8.0), kit.M.window_glow, base=True)


def skypark(kit, y, z, deck):
    """Boat-shaped deck over the three towers, cantilevered past the north one."""
    x0, x1 = -16.5, 23.5
    pts = [(x0, y - 1.2), (x0 + 3, y - 2.6), (x1 - 4, y - 2.6), (x1, y - 0.6), (x1, y + 0.6), (x1 - 4, y + 3.0),
           (x0 + 3, y + 3.0), (x0, y + 1.6)]
    kit.prism("skypark", pts, 1.6, deck, z=z)
    kit.prism("skypark_hull", pts, 0.8, deck, z=z - 0.8, top_scale=1.0)
    # infinity pool on the bay side, trees along the deck
    kit.box("pool", (2.5, y - 1.7, z + 1.6), (30, 1.2, 0.12), kit.M.water, base=True)
    for k in range(14):
        kit.ico("deck_tree", (x0 + 4 + k * 2.6, y + 1.6, z + 2.2), 0.7, kit.M.leaves[k % 4], squash=0.9)
