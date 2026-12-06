"""Valletta: the dome and spire over Marsamxett Harbour.

Drawn from general knowledge of published photos, shapes and colours
only: the classic view of Valletta from the water: the honey-coloured
limestone city on its ridge above massive bastion walls, packed houses
with closed wooden balconies (gallariji) painted green, red and blue,
the big lead-grey dome of the Carmelite church and, beside it, the tall
slender spire of St Paul's Pro-Cathedral; in the harbour the colourful
luzzu fishing boats with the eye of Osiris on their prows. The national
scene, placed at Birkirkara (the islands' towns run together).
1 unit = 2 m."""
import math

from cities._common import lamps

CITY = {
    "id": "valletta",
    "national_of": "MT",
    "title": "Valletta from the harbour",
    "places": ["birkirkara-mt"],
    "lat": 35.8989, "lon": 14.5146, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 5, 11),
}


def luzzu(kit, x, y, yaw, body, stripe):
    e = kit.empty("luzzu", (x, y, 0.0), (0, 0, yaw))
    kit.prism("luzzu_hull", [(-2.6, -0.8), (2.2, -0.8), (3.0, 0.0), (2.2, 0.8), (-2.6, 0.8), (-3.0, 0.0)], 1.0,
              body, parent=e)
    kit.box("luzzu_stripe", (0, 0, 0.75), (5.6, 1.66, 0.2), stripe, e, base=True)
    kit.beam("luzzu_stem", (2.8, 0, 0.6), (3.1, 0, 1.8), 0.15, stripe, parent=e)
    kit.beam("luzzu_stern", (-2.8, 0, 0.6), (-3.1, 0, 1.6), 0.15, stripe, parent=e)
    for s in (-1, 1):
        kit.box("eye", (2.2, s * 0.82, 0.5), (0.4, 0.04, 0.25), kit.mat("eye_white", "#F4F1EA", 0.6), e, base=True)


def build(kit):
    M, rnd = kit.M, kit.rnd
    lime = kit.mat("globigerina", "#D8B979", 0.85)
    lime2 = kit.mat("globigerina_dark", "#C4A266", 0.9)
    bastion = kit.mat("bastion", "#BFA06A", 0.9)
    lead = kit.mat("carmelite_lead", "#8A9097", 0.45)
    sea = kit.mat("marsamxett", "#1F78A8", 0.12)
    balc = [kit.mat(f"gallarija_{c}", c, 0.6) for c in ("#2E7D4F", "#B3362E", "#2E5E9E", "#D9A43A")]
    kit.diorama(52)
    kit.box("harbour", (0, -18.0, 0), (52, 16.0, 0.07), sea, base=True)
    kit.box("quay", (0, -9.0, 0), (52, 2.0, 0.9), lime2, base=True)

    # the bastion walls: tall, sloping, with a sentry post
    B = 9.0
    kit.prism("bastion_wall", [(-26, -8.0), (26, -8.0), (26, 26.0), (-26, 26.0)], B, bastion, z=0.0,
              top_scale=1.0)
    kit.prism("bastion_batter", [(-26, -8.8), (26, -8.8), (26, -7.6), (-26, -7.6)], B * 0.85, bastion,
              top_scale=0.5)
    kit.box("bastion_coping", (0, -7.7, B), (52, 0.8, 0.5), lime, base=True)
    for x in (-18.0, 14.0):
        kit.cyl("gardjola", (x, -8.0, B + 1.0), 1.0, 2.0, lime, 6)
        kit.cyl("gardjola_cap", (x, -8.0, B + 2.4), 1.1, 0.8, lime, 6, r2=0.4)

    # the packed town on top: houses with closed balconies, rising behind
    for row, (y, h0) in enumerate(((-4.0, 6.0), (2.0, 8.0), (8.5, 9.0), (15.0, 10.0))):
        x = -25.0
        while x < 25.0:
            w = rnd.uniform(3.0, 4.6)
            h = h0 + rnd.uniform(-1.0, 1.5)
            if row in (1, 2) and (-10.5 < x + w / 2 < 2.5 or 5.0 < x + w / 2 < 14.0):
                x += w   # leave room for the dome and the spire's church
                continue
            kit.box("house", (x + w / 2, y, B), (w - 0.15, 5.8, h), rnd.choice([lime, lime2]), base=True)
            kit.box("house_parapet", (x + w / 2, y, B + h), (w - 0.1, 5.9, 0.35), lime, base=True)
            if row < 2:
                kit.box("gallarija", (x + w / 2, y - 3.3, B + h * 0.45), (w * 0.55, 0.8, 1.8), rnd.choice(balc),
                        base=True)
                kit.box("gallarija_glass", (x + w / 2, y - 3.72, B + h * 0.45 + 0.6), (w * 0.45, 0.05, 0.8),
                        M.window_glow, base=True)
            x += w
    # the Carmelite dome on its drum
    dx, dy = -4.0, 2.0
    kit.box("church_body", (dx, dy + 2.0, B), (9.0, 10.0, 10.0), lime, base=True)
    kit.cyl("drum", (dx, dy + 2.0, B + 10.0 + 3.0), 4.2, 6.0, lime, 24)
    for k in range(8):
        a = 2 * math.pi * k / 8 + math.pi / 8
        kit.opening("drum_window", (dx + 4.15 * math.cos(a), dy + 2.0 + 4.15 * math.sin(a), B + 11.6), 1.0, 2.4,
                    0.2, M.window_glow, rot=(0, 0, a + math.pi / 2), pointed=False)
        kit.box("drum_pilaster", (dx + 4.3 * math.cos(a - math.pi / 8), dy + 2.0 + 4.3 * math.sin(a - math.pi / 8),
                                  B + 10.0), (0.5, 0.5, 6.0), lime2, base=True)
    kit.dome("dome", (dx, dy + 2.0, B + 16.0), 4.5, lead, h=6.0, segs=28)
    kit.cyl("lantern", (dx, dy + 2.0, B + 22.0 + 1.2), 1.0, 2.4, lime, 12)
    kit.cyl("lantern_cap", (dx, dy + 2.0, B + 24.4 + 0.6), 1.1, 1.2, lead, 12, r2=0.1)
    kit.cyl("dome_cross", (dx, dy + 2.0, B + 26.2), 0.08, 1.2, M.iron, 6)
    # St Paul's Pro-Cathedral spire
    sx, sy = 9.5, 3.0
    kit.box("stpauls", (sx, sy + 3.0, B), (5.0, 9.0, 8.0), lime, base=True)
    kit.gable("stpauls_roof", (sx, sy + 3.0, B + 8.0), 9.2, 5.4, 2.0, lead, rot=(0, 0, math.pi / 2))
    kit.box("spire_tower", (sx, sy, B), (3.2, 3.2, 14.0), lime, base=True)
    kit.opening("spire_belfry", (sx, sy - 1.55, B + 10.5), 1.0, 2.4, 0.15, M.dark)
    kit.cyl("spire", (sx, sy, B + 14.0 + 7.0), 2.0, 14.0, lime, 8, r2=0.0, rot=(0, 0, math.pi / 8))
    kit.cyl("spire_cross", (sx, sy, B + 28.6), 0.07, 1.2, M.iron, 6)

    stripes = [kit.mat("luzzu_red", "#C9302C", 0.6), kit.mat("luzzu_blue", "#2E5E9E", 0.6),
               kit.mat("luzzu_green", "#2E7D4F", 0.6), kit.mat("luzzu_yellow", "#E8C547", 0.6)]
    body = kit.mat("luzzu_body", "#2E5E9E", 0.6)
    for (x, y, yaw) in ((-16.0, -14.0, 0.2), (-8.0, -16.5, -0.3), (2.0, -13.5, 0.1), (11.0, -17.0, 0.5),
                        (19.0, -14.5, -0.2)):
        luzzu(kit, x, y, yaw, rnd.choice([body, kit.mat("luzzu_yellow_body", "#E8C547", 0.6)]), rnd.choice(stripes))
    kit.boat(-20.0, -21.5, 0.1, 9.0, "#F2F0EA")
    for (x, y) in ((-20, -9.0), (-6, -9.0), (8, -9.0), (20, -9.0)):
        kit.lamp(x, y, height=4.5)
    for ang in (-120, -60):
        a = math.radians(ang)
        kit.floodlight((math.cos(a) * 22, 2 + math.sin(a) * 22, 3.0), (2, 3, B + 14.0), energy=5000, cone_deg=40)
