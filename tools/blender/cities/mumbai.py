"""Mumbai: the Gateway of India on the Apollo Bunder waterfront, the Taj
Mahal Palace hotel behind, ferry launches, black-and-yellow taxis.

Proportions (Britannica, TIFR, Wikipedia): yellow basalt arch, 26 m tall,
central dome ~15 m across; the central arch is higher and wider than the
side arches, with an extra storey from which four turrets rise.
Scale: 1 unit = 1.45 m."""
import math

from cities._common import wash

CITY = {
    "id": "mumbai",
    "title": "Gateway of India",
    "places": ["mumbai-in"],
    "lat": 18.9220,
    "lon": 72.8347,
    "tz_hours": 5.5,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}

S = 1 / 1.45


def build(kit):
    M, rnd = kit.M, kit.rnd
    basalt = kit.mat("yellow_basalt", "#D4B47E", 0.85)
    shade = kit.mat("yellow_basalt_shade", "#B8975F", 0.85)
    jali = kit.mat("jali", "#E9D7AE", 0.8)
    kit.set_walls(["#E9DFCF", "#D9C9AE", "#EADCC0", "#CFC3B0"])

    kit.diorama(52)
    # the harbour in front, promenade and sea wall
    kit.water(0, -19.5, 52, 13)
    kit.box("sea_wall", (0, -12.7, -0.2), (52, 0.8, 0.9), M.stone, base=True)
    kit.box("promenade", (0, -3.5, 0), (52, 17.5, 0.08), M.plaza, base=True)
    kit.road(8.6, 5.0, 52)

    gateway(kit, 0, -3.5, basalt, shade, jali)
    wash(kit, (0.0, -3.5, 0.0), 21.0, 16.0, energy=0.8)
    taj_hotel(kit, -3.0, 16.5)

    # Colaba blocks on the right
    y = 11.5
    kit.building(21.5, 16.5, 8, 9, 9.5, rooftop_tank=0.5, stair_room=0.3)

    for x in (-21, -16.5, 16.5, 21):
        kit.palm(x, -9.5, 0.9 + rnd.uniform(0, 0.15))
    for p in [(-12, -10.8), (12, -10.8), (-19, 4.5), (19, 4.5)]:
        kit.lamp(*p)
    for sx in (-1, 1):
        kit.floodlight((sx * 9, -11.5, 0.6), (0, -3.5, 10), energy=11000, cone_deg=55)

    for x, col in [(-14, "#F4F1E6"), (5, "#E9F0F6"), (17, "#F4F1E6")]:
        kit.boat(x, -18 - rnd.uniform(0, 5), rnd.uniform(-0.4, 0.4) + math.pi / 2 * 0, 7.0, col)
    kit.boat(-3, -23.5, 0.3, 5.0, "#2E6FD0", cabin=False)
    for x, lane in [(-15, 0), (-2, 1), (11, 0), (20, 1)]:
        kit.vehicle(x, 7.4 if lane == 0 else 9.8, 0 if lane == 0 else math.pi, "#1B1B1D", "taxi", roof="#F2C230")


def gateway(kit, x, y, stone, shade, jali):
    e = kit.empty("GatewayOfIndia", (x, y, 0))
    kit.box("plinth", (0, 0, 0), (32, 14, 0.8), shade, e, base=True)
    z0 = 0.8
    # central block with the great pointed arch
    cw, cd, ch = 14.0, 12.0, 13.0
    kit.box("centre", (0, 0, z0), (cw, cd, ch), stone, e, base=True)
    for fy in (-1, 1):
        rot = (0, 0, 0 if fy < 0 else math.pi)
        f = kit.empty("face", (0, fy * (cd / 2 + 0.02), z0), rot, e)
        kit.opening("arch", (0, 0.45, 0), 6.4, 10.2, 0.5, kit.M.dark, f)
        kit.arch("arch_trim", (0, -0.1, 10.2 - 6.4 * math.sin(math.pi / 3)), 6.4, 0.45, 0.35, shade, f, pointed=True)
        for sx in (-1, 1):  # jali screens and niches on the piers
            kit.box("jali", (sx * 5.2, -0.05, 2.0), (2.2, 0.12, 3.2), jali, f, base=True)
            kit.opening("niche", (sx * 5.2, 0.3, 6.4), 1.6, 3.2, 0.35, shade, f)
        kit.box("band", (0, -0.08, 11.1), (cw, 0.2, 0.35), shade, f, base=True)
    kit.box("cornice", (0, 0, z0 + ch), (cw + 0.7, cd + 0.7, 0.5), shade, e, base=True)
    # the extra storey with small arched windows
    a = z0 + ch + 0.5
    kit.box("attic", (0, 0, a), (cw - 1.4, cd - 1.4, 2.6), stone, e, base=True)
    for fy in (-1, 1):
        f = kit.empty("attic_face", (0, fy * ((cd - 1.4) / 2 + 0.02), a), (0, 0, 0 if fy < 0 else math.pi), e)
        for k in (-2, -1, 0, 1, 2):
            kit.opening("attic_win", (k * 2.0, 0.25, 0.4), 0.9, 1.7, 0.3, kit.M.dark, f)
    for k in range(int((cw - 1.4) / 0.8)):  # crenellated parapet
        kit.box("merlon", (-(cw - 1.4) / 2 + 0.4 + k * 0.8, -(cd - 1.4) / 2, a + 2.6), (0.4, 0.3, 0.5), shade, e, base=True)
    kit.dome("central_dome", (0, 0, a + 2.6), 4.0, stone, h=1.8, parent=e)
    # four octagonal turrets at the corners of the central block
    for sx in (-1, 1):
        for sy in (-1, 1):
            tx, ty = sx * (cw / 2 - 0.9), sy * (cd / 2 - 0.9)
            kit.cyl("turret", (tx, ty, z0 + 8.6), 1.25, 17.2 - 0.8, stone, 8, e)
            kit.cyl("turret_band", (tx, ty, z0 + 13.3), 1.45, 0.4, shade, 8, e)
            kit.cyl("turret_cap", (tx, ty, z0 + 16.7), 1.5, 0.35, shade, 8, e)
            kit.onion("turret_dome", (tx, ty, z0 + 16.9), 1.25, 2.4, stone, 12, e)
            kit.cyl("finial", (tx, ty, z0 + 19.6), 0.08, 0.7, shade, 6, e)
    # side wings with smaller arches and corner chhatris
    for sx in (-1, 1):
        wx = sx * 11.0
        kit.box("wing", (wx, 0, z0), (8.0, 9.0, 9.2), stone, e, base=True)
        kit.box("wing_cornice", (wx, 0, z0 + 9.2), (8.4, 9.4, 0.4), shade, e, base=True)
        for fy in (-1, 1):
            f = kit.empty("wing_face", (wx, fy * 4.52, z0), (0, 0, 0 if fy < 0 else math.pi), e)
            kit.opening("wing_arch", (0, 0.4, 0), 3.4, 7.0, 0.45, kit.M.dark, f)
            kit.arch("wing_trim", (0, -0.08, 7.0 - 3.4 * math.sin(math.pi / 3)), 3.4, 0.3, 0.25, shade, f, pointed=True)
        for k in range(10):
            kit.box("merlon", (wx - 3.8 + k * 0.84, -4.6, z0 + 9.6), (0.42, 0.3, 0.5), shade, e, base=True)
        cx = wx + sx * 3.4
        for cy in (-3.9, 3.9):
            for px in (-0.55, 0.55):
                for py in (-0.55, 0.55):
                    kit.box("chhatri_post", (cx + px, cy + py, z0 + 9.6), (0.18, 0.18, 1.3), stone, e, base=True)
            kit.box("chhatri_slab", (cx, cy, z0 + 10.9), (1.6, 1.6, 0.2), shade, e, base=True)
            kit.dome("chhatri_dome", (cx, cy, z0 + 11.1), 0.75, stone, h=0.9, segs=10, parent=e)


def taj_hotel(kit, x, y):
    """Taj Mahal Palace: grey-beige stone, red-tiled roofs, the central red dome."""
    stone = kit.mat("taj_stone", "#E4D8C6", 0.85)
    red = kit.mat("taj_red", "#B9472F", 0.7)
    trim = kit.mat("taj_trim", "#C9B8A0", 0.85)
    w, d, h = 30.0, 8.0, 12.0
    kit.box("taj", (x, y, 0), (w, d, h), stone, base=True)
    kit.gable("taj_roof_l", (x - 8, y, h), 12, d + 0.4, 2.2, red)
    kit.gable("taj_roof_r", (x + 8, y, h), 12, d + 0.4, 2.2, red)
    for row in range(3):
        for k in range(13):
            wx = x - w / 2 + 1.4 + k * (w - 2.8) / 12
            kit.opening("taj_win", (wx, y - d / 2 + 0.2, 1.2 + row * 3.4), 0.9, 2.0, 0.3, kit.M.window_glow)
    for k in range(int(w / 1.5)):
        kit.box("balcony", (x - w / 2 + 0.75 + k * 1.5, y - d / 2 - 0.25, 4.3), (1.1, 0.5, 0.15), trim, base=True)
    kit.cyl("drum", (x, y, h + 1.2), 3.4, 2.4, stone, 16)
    kit.onion("taj_dome", (x, y, h + 2.4), 3.6, 7.0, red, 16)
    kit.cyl("taj_finial", (x, y, h + 9.8), 0.12, 1.4, kit.M.gold, 6)
    for tx in (x - w / 2 + 2.0, x + w / 2 - 2.0):
        kit.box("tower", (tx, y - 0.5, 0), (4.2, 4.2, h + 3.5), stone, base=True)
        kit.cyl("tower_drum", (tx, y - 0.5, h + 4.0), 1.8, 1.0, trim, 8)
        kit.onion("tower_dome", (tx, y - 0.5, h + 4.5), 1.9, 3.6, red, 12)
