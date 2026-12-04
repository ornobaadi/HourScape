"""San Francisco: the Golden Gate Bridge's south tower over the strait,
Fort Point beneath it, Marin headlands behind.

Proportions (from memory of published figures, not verified this session): towers 227 m above the water,
roadway ~67 m above the water, deck 27 m wide, main span 1,280 m; towers
have four portal struts above the deck with stepped (art deco) legs.
Painted International Orange. Scale: 1 unit = 5.7 m (tower 40 units).
Only the south tower and its side span fit the tile."""
import math

CITY = {
    "id": "san_francisco",
    "title": "Golden Gate Bridge",
    "places": ["san-francisco-us"],
    "lat": 37.8199,
    "lon": -122.4783,
    "tz_hours": -8,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (2.5, 0, 20),
}

S = 1 / 5.7
DECK_HALF = 2.4
LEG_Y = 3.4      # leg centres; inner faces clear the deck
CABLE_Y = 2.7


def build(kit):
    M, rnd = kit.M, kit.rnd
    orange = kit.mat("intl_orange", "#C0392B", 0.6)
    cable_m = kit.mat("cable", "#B23A2E", 0.5)
    hills = kit.mat("headland", "#8C9A5E", 0.95)
    brick = M.brick

    kit.diorama(52)
    kit.water(0, 0, 52, 52)
    # the San Francisco shore (left), Marin headlands (back right)
    kit.box("shore", (-21.5, -6, 0), (9, 40, 1.2), M.plaza, base=True)
    kit.box("shore_grass", (-23, 6, 1.2), (6, 18, 0.3), M.grass, base=True)
    for (hx, hy, r, h) in [(16, 20, 12, 9), (24, 12, 8, 6), (4, 24, 9, 5)]:
        kit.lathe("headland", [(r, 0), (r * 0.75, h * 0.55), (r * 0.35, h * 0.92), (0, h)], hills, 12, (hx, hy, 0))
    for _ in range(6):
        kit.conifer(rnd.uniform(-25, -20), rnd.uniform(0, 14), rnd.uniform(0.8, 1.1))

    # the bridge runs along +Y (south shore at -Y is off the tile) -> along X here
    y0 = -1.0
    deck_z = 67 * S
    tower_x = -6.0
    kit.box("deck", (0, y0, deck_z - 0.9), (54, 2 * DECK_HALF, 0.9), orange, base=True)
    kit.box("roadway", (0, y0, deck_z), (54, 2 * DECK_HALF - 0.5, 0.1), M.road, base=True)
    for side in (-1, 1):  # stiffening truss along both edges
        kit.box("truss", (0, y0 + side * DECK_HALF, deck_z - 2.0), (54, 0.3, 1.2), orange, base=True)
        kit.box("rail", (0, y0 + side * (DECK_HALF - 0.1), deck_z + 0.1), (54, 0.12, 0.45), orange, base=True)
    tower(kit, tower_x, y0, orange)
    kit.box("pier", (tower_x, y0, 0), (7.0, 10.0, 3.0), M.stone, base=True)

    # main cables: catenary sag from the tower top towards mid-span (+X)
    top = 227 * S
    half = CABLE_Y
    def main_z(x):   # main span side
        u = (x - tower_x) / 60.0
        return top - (top - deck_z - 1.5) * (1 - (1 - u) ** 2)
    def side_z(x):   # side span down to the anchorage at the shore
        u = (tower_x - x) / (tower_x + 21.0)
        return top - (top - 4.0) * u ** 1.6
    for side in (-1, 1):
        yy = y0 + side * half
        xs = [tower_x + i * 2.4 for i in range(14)]
        for a, b in zip(xs, xs[1:]):
            kit.beam("cable", (a, yy, main_z(a)), (b, yy, main_z(b)), 0.45, cable_m)
            kit.beam("suspender", (b, yy, deck_z + 0.3), (b, yy, main_z(b)), 0.07, cable_m)
        xs = [tower_x - i * 2.0 for i in range(8)]
        for a, b in zip(xs, xs[1:]):
            kit.beam("cable", (a, yy, side_z(a)), (b, yy, side_z(b)), 0.45, cable_m)
            if side_z(b) > deck_z + 0.5:
                kit.beam("suspender", (b, yy, deck_z + 0.3), (b, yy, side_z(b)), 0.07, cable_m)
    kit.box("anchorage", (-21.0, y0, 1.2), (5, 9, 3.5), M.stone, base=True)

    # Fort Point under the south approach
    kit.box("fort_point", (-19.0, -13.0, 1.2), (9, 7, 4.5), brick, base=True)
    kit.box("fort_roof", (-19.0, -13.0, 5.7), (9.4, 7.4, 0.4), M.stone, base=True)
    for k in range(5):
        kit.opening("casemate", (-22.5 + k * 1.75, -16.55, 2.2), 0.8, 1.6, 0.3, kit.M.window_glow, pointed=False)

    for p in [(-24, -18), (-18, 3), (-24, 12)]:
        kit.lamp(*p)
    kit.floodlight((tower_x + 6, y0 - 10, 0.5), (tower_x, y0, 26), energy=15000, cone_deg=35)
    kit.floodlight((tower_x - 4, y0 - 10, 0.5), (tower_x, y0, 26), energy=9000, cone_deg=35)
    for x, lane in [(-12, 0), (-1, 1), (9, 0), (18, 1)]:
        yy = y0 + (-0.9 if lane == 0 else 0.9)
        kit.vehicle(x, yy, 0 if lane == 0 else math.pi, rnd.choice(["#E8E4DA", "#3B4A5E", "#8A2B2B", "#2F3A33"]),
                    z=deck_z + 0.1)
    kit.boat(10, -16, 0.4, 6.5, "#F4F1E6")
    kit.boat(18, 2, -0.6, 4.0, "#F4F1E6", cabin=False)


def tower(kit, x, y, mat):
    """Two stepped legs joined by four portal struts above the deck."""
    top = 227 * S
    shade = kit.mat("panel_shade", "#9E2F23", 0.6)
    steps = [(3.0, 3.3, 1.9), (14.0, 2.8, 1.8), (23.0, 2.4, 1.7), (31.0, 2.1, 1.6), (36.5, 1.8, 1.5)]
    for side in (-1, 1):
        ly = y + side * LEG_Y
        for i, (z0, dx, dy) in enumerate(steps):
            z1 = steps[i + 1][0] if i + 1 < len(steps) else top - 0.6
            kit.box("leg", (x, ly, z0), (dx, dy, z1 - z0), mat, base=True)
            kit.box("leg_groove", (x + dx / 2 + 0.01, ly, z0 + 0.4), (0.05, dy * 0.35, z1 - z0 - 0.8), shade, base=True)
    for zz, hh in [(67 * S + 2.0, 2.2), (25.0, 1.6), (31.5, 1.5), (37.0, 1.6)]:
        kit.box("strut", (x, y, zz), (1.4, 2 * LEG_Y, hh), mat, base=True)
        kit.box("strut_panel", (x + 0.72, y, zz + 0.3), (0.05, 2 * LEG_Y - 2.4, hh - 0.6), shade, base=True)
    kit.box("cap", (x, y, top - 1.2), (2.0, 2 * LEG_Y + 1.6, 1.2), mat, base=True)
    for side in (-1, 1):
        kit.ico("aviation", (x, y + side * LEG_Y, top + 0.5), 0.25, kit.M.bulb)
