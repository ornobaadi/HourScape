"""Madrid: the Puerta de Alcalá on Plaza de la Independencia, Retiro park
behind, a red city bus.

Proportions (from memory of published figures, not verified this session): Sabatini's neoclassical
gate (1778) in granite and white limestone, ~19.5 m to the top of the
central crest; five openings (three round-arched in the middle, two
rectangular outside), Ionic columns on the east face, a raised central
attic with a triangular pediment and sculpted trophies.
Scale: 1 unit = 1.3 m."""
import math

CITY = {
    "id": "madrid",
    "national_of": "ES",
    "title": "Puerta de Alcalá",
    "places": ["madrid-es"],
    "lat": 40.4200,
    "lon": -3.6887,
    "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    granite = kit.mat("madrid_granite", "#B9B5AC", 0.85)
    lime = kit.mat("colmenar_stone", "#EEE8DA", 0.8)
    kit.set_walls(["#E9D3B0", "#F0E2C8", "#D9B48C", "#EADCC6", "#C98F6A"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("plaza_road", (0, -2, 0), (52, 24, 0.07), M.road, base=True)
    kit.lathe("roundabout", [(14.0, 0), (14.0, 0.25)], M.plaza, 40, (0, -2, 0))
    kit.lathe("garden", [(12.6, 0.25), (12.6, 0.35)], M.grass, 40, (0, -2, 0))
    for k in range(10):  # flower beds
        a = 2 * math.pi * k / 10
        kit.box("flowers", (math.cos(a) * 11, -2 + math.sin(a) * 11, 0.35), (2.2, 1.0, 0.25),
                kit.mat("flowers_red", "#C8322A", 0.8), base=True, rot=(0, 0, a + math.pi / 2))

    gate(kit, 0, -2.0, granite, lime)

    # Retiro trees behind, Salamanca blocks on the sides
    for _ in range(14):
        kit.tree(rnd.uniform(-20, 20), rnd.uniform(14.5, 23), rnd.uniform(0.95, 1.25))
    for sx in (-1, 1):
        y = -16.0
        while y < 12:
            d = min(rnd.uniform(5.5, 7.0), 12.5 - y)
            kit.roofed(sx * 22.8, y + d / 2, 5.4, d - 0.4, rnd.uniform(7, 9.5), "mansard", roof_h=1.8)
            y += d
    for p in [(-12, -16), (12, -16), (-12, 12), (12, 12)]:
        kit.lamp(*p)
    for sx in (-1, 1):
        kit.floodlight((sx * 9, -12, 0.5), (0, -2, 8), energy=12000, cone_deg=60)
    kit.vehicle(-12, -21.2, 0, "#C8322A", "bus")
    kit.vehicle(8, -23.8, math.pi, "#F4F1EA", "taxi", top="#C8322A")
    kit.vehicle(14, 8, math.pi, "#3B4A5E", "car")


def gate(kit, x, y, granite, lime):
    e = kit.empty("PuertaDeAlcala", (x, y, 0))
    W, D, H = 31.0, 6.0, 9.6
    kit.box("plinth", (0, 0, 0), (W + 0.8, D + 0.8, 0.6), granite, e, base=True)
    kit.box("body", (0, 0, 0.6), (W, D, H), granite, e, base=True)
    for fy in (-1, 1):
        f = kit.empty("face", (0, fy * (D / 2 + 0.02), 0.6), (0, 0, 0 if fy < 0 else math.pi), e)
        for k in (-1, 0, 1):  # three round arches in the middle
            kit.opening("arch", (k * 6.2, 0.4, 0), 3.8, 7.6, 0.5, kit.M.dark, f, pointed=False)
            kit.arch("voussoir", (k * 6.2, -0.1, 7.6 - 1.9), 3.8, 0.45, 0.3, lime, f, segs=10)
            kit.box("keystone", (k * 6.2, -0.15, 7.45), (0.6, 0.3, 0.7), lime, f, base=True)
        for sx in (-1, 1):  # rectangular outer openings
            kit.box("side_door", (sx * 12.6, 0.15, 0), (2.8, 0.5, 5.0), kit.M.dark, f, base=True)
            kit.box("lintel", (sx * 12.6, -0.12, 5.0), (3.4, 0.3, 0.6), lime, f, base=True)
        # columns (Ionic on the east face; pilasters on the west read the same at this size)
        for cx in (-15.0, -9.3, -3.1, 3.1, 9.3, 15.0):
            kit.cyl("column", (cx, -0.5, H / 2), 0.45, H - 1.0, lime, 12, f)
            kit.box("capital", (cx, -0.5, H - 0.5), (1.3, 1.0, 0.45), lime, f, base=True)
            kit.box("column_base", (cx, -0.5, 0), (1.1, 1.1, 0.5), granite, f, base=True)
    z = 0.6 + H
    kit.box("entablature", (0, 0, z), (W + 0.6, D + 0.6, 1.2), lime, e, base=True)
    kit.box("cornice", (0, 0, z + 1.2), (W + 1.0, D + 1.0, 0.4), granite, e, base=True)
    # raised central attic with pediment, trophies and the crest
    kit.box("attic", (0, 0, z + 1.6), (13.0, D - 0.6, 3.2), granite, e, base=True)
    kit.box("inscription", (0, -(D - 0.6) / 2 - 0.05, z + 2.2), (8.0, 0.1, 1.4), lime, e, base=True)
    kit.gable("pediment", (0, 0, z + 4.8), 14.0, D - 0.2, 2.2, lime, e)
    kit.box("crest", (0, -0.3, z + 6.6), (2.6, 1.2, 2.0), lime, e, base=True)
    kit.ico("crest_top", (0, -0.3, z + 8.8), 0.6, lime, e)
    for sx in (-1, 1):
        kit.box("trophy", (sx * 10.5, 0, z + 1.6), (2.0, 1.4, 2.2), lime, e, base=True)
        kit.ico("trophy_shield", (sx * 10.5, -0.8, z + 3.0), 0.9, lime, e, squash=1.2)
        for px in (sx * 13.5, sx * 7.4):
            kit.box("urn", (px, 0, z + 1.6), (0.9, 0.9, 1.1), lime, e, base=True)
            kit.ico("urn_top", (px, 0, z + 2.9), 0.5, lime, e, squash=1.1)
