"""Buenos Aires: the Obelisco in Plaza de la República on Avenida 9 de
Julio, jacarandas and colectivos.

Proportions from memory of published figures, not verified this session:
67.5 m, ~6.8 m square at the base, a single window near the top, a
pyramidal point; standing in a roundabout in the middle of the very wide
avenue. Scale: 1 unit = 1.75 m.
Rights note: architect Alberto Prebisch (d. 1970); see PROVENANCE.md."""
import math

from cities._common import lamps

CITY = {
    "id": "buenos_aires",
    "national_of": "AR",
    "title": "Obelisco",
    "places": ["buenos-aires-ar"],
    "lat": -34.6037,
    "lon": -58.3816,
    "tz_hours": -3,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (2.5, 0, 20),
}

S = 1 / 1.75


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("obelisco_white", "#EEEBE3", 0.65)
    kit.set_walls(["#E8D9C0", "#D9C9AE", "#C9D3DD", "#F0E4D0", "#B9A68C"])
    kit.diorama(52)
    kit.box("avenida", (0, -2, 0), (52, 40, 0.07), M.road, base=True)
    for y in (-14, -6, 2, 10):
        for k in range(12):
            kit.box("lane", (-24 + k * 4.4, y, 0.07), (2.0, 0.2, 0.02), M.line, base=True)
    kit.lathe("plaza", [(9.0, 0.07), (9.0, 0.3)], M.plaza, 32, (0, -2, 0))
    kit.lathe("lawn", [(7.0, 0.3), (7.0, 0.38)], M.grass, 32, (0, -2, 0))
    # the obelisk
    h = 67.5 * S
    b = 6.8 * S / 2
    kit.box("obelisco_base", (0, -2, 0.38), (2 * b + 0.6, 2 * b + 0.6, 0.4), white, base=True)
    kit.prism("obelisco", [(-b, -2 - b), (b, -2 - b), (b, -2 + b), (-b, -2 + b)], h - 4.0, white, z=0.78, top_scale=0.6)
    kit.prism("obelisco_tip", [(-b * 0.6, -2 - b * 0.6), (b * 0.6, -2 - b * 0.6), (b * 0.6, -2 + b * 0.6),
                               (-b * 0.6, -2 + b * 0.6)], 4.0 * S * 2.2, white, z=h - 3.2, top_scale=0.02)
    kit.box("window", (0, -2 - b * 0.62 - 0.02, h - 7.5), (0.6, 0.08, 1.0), kit.M.window_glow, base=True)
    # city blocks on both sides of the avenue
    for yy in (19.5, -19.5):
        x = -25.5
        while x < 25:
            w = rnd.uniform(5, 7)
            kit.building(x + w / 2, yy, w - 0.4, 8 if yy > 0 else 5, rnd.uniform(9, 20) if yy > 0 else rnd.uniform(5, 8),
                         rooftop_tank=0.2, stair_room=0.3)
            x += w
    jac = [kit.mat("jacaranda", "#9A7FCB"), kit.mat("jacaranda2", "#8C6FC0")]
    for x in range(-22, 23, 5):
        for y in (-15.5, 13.5):
            if abs(x) > 5:
                kit.cyl("trunk", (x, y, 1.1), 0.22, 2.2, M.trunk, segs=6)
                kit.ico("jacaranda", (x, y, 3.3), rnd.uniform(1.6, 2.0), rnd.choice(jac), squash=0.8)
    lamps(kit, ((-14, -15), (14, -15), (-14, 12), (14, 12)))
    for k in range(4):
        a = math.radians(45 + 90 * k)
        kit.floodlight((math.cos(a) * 7, -2 + math.sin(a) * 7, 0.5), (0, -2, 25), energy=7000, cone_deg=25)
    for x, y, yaw, col in [(-16, -10, 0, "#E0782F"), (-4, 6, math.pi, "#F2C230"), (14, -10, 0, "#2E62B5"),
                           (18, 6, math.pi, "#1E1F22")]:
        kit.vehicle(x, y, yaw, col, "bus" if col in ("#E0782F", "#2E62B5") else "taxi",
                    roof="#F2C230" if col == "#1E1F22" else None)
