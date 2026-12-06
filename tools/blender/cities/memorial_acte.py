"""Guadeloupe: the Memorial ACTe, Pointe-a-Pitre.

Drawn from general knowledge of published photos, shapes and colours
only: the Caribbean Centre for the Expression and Memory of the Slave
Trade and Slavery (2015) on the old Darboussier sugar works, a long low
building of black granite boxes studded with tiny glinting quartz
lights ("the roots"), wrapped and roofed in a loose silver lattice of
metal ("the silver branches"); a footbridge over the forecourt; the
blue water of the Petit Cul-de-Sac Marin behind, and the mountains of
Basse-Terre with La Soufriere on the skyline. The national scene, placed
at Les Abymes beside Pointe-a-Pitre. 1 unit = 3 m."""
import math

from cities._common import hill, lamps, traffic

CITY = {
    "id": "memorial_acte",
    "national_of": "GP",
    "title": "Memorial ACTe",
    "places": ["les-abymes-gp"],
    "lat": 16.2330, "lon": -61.5370, "tz_hours": -4,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 4, 9),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    granite = kit.mat("acte_granite", "#1F2124", 0.35)
    silver = kit.mat("acte_silver", "#C9CED3", 0.25)
    quartz = kit.mat("acte_quartz", "#DCE3EA", 0.2, "#FFF1D0", 3.0, night=True)
    sea = kit.mat("gp_sea", "#2E8EB8", 0.12)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("forecourt", (0, -10.0, 0), (44.0, 10.0, 0.06), kit.mat("acte_court", "#D9D4CA", 0.9), base=True)
    kit.box("bay", (0, 17.0, 0), (52, 18.0, 0.07), sea, base=True)
    hill(kit, "basse_terre", -10.0, 24.5, 20.0, 2.5, 13.0, kit.mat("gp_far", "#4E7E64", 0.95), rough=0.2, top=0.2)
    hill(kit, "soufriere", 10.0, 24.5, 14.0, 2.5, 17.0, kit.mat("gp_far2", "#5D8A6C", 0.95), rough=0.15, top=0.25)

    # the black granite boxes
    x0, x1 = -20.0, 20.0
    boxes = ((-17.0, 4.0, 5.0), (-11.0, 3.0, 6.5), (-5.0, 4.5, 7.5), (1.5, 4.0, 6.0), (7.5, 3.5, 8.0),
             (13.5, 4.0, 6.5), (18.0, 3.0, 5.0))
    for (x, w, h) in boxes:
        kit.box("acte_box", (x, 2.0, 0.06), (w + 1.6, 9.0, h), granite, base=True)
        for k in range(18):   # the quartz chips glinting in the black
            px = x + rnd.uniform(-w / 2, w / 2)
            pz = rnd.uniform(0.6, h - 0.6)
            kit.box("quartz", (px, 2.0 - 4.53, pz), (0.18, 0.08, 0.18), quartz, base=True)
    # the silver lattice: a web of beams over the roof and down the front
    for k in range(22):
        x = x0 + k * (x1 - x0) / 21
        top = 10.5 + 1.2 * math.sin(k * 0.9)
        kit.beam("lattice", (x, -3.6, 0.3), (x + rnd.uniform(-2.5, 2.5), -2.8, top), 0.25, silver)
        kit.beam("lattice", (x + rnd.uniform(-1, 1), -2.8, top), (x + rnd.uniform(-2, 2), 7.5, top - 1.0), 0.25, silver)
    for k in range(30):
        a = (rnd.uniform(x0, x1), -3.2, rnd.uniform(1.0, 9.5))
        b = (a[0] + rnd.uniform(-4, 4), -3.2 + rnd.uniform(-0.3, 0.3), a[2] + rnd.uniform(-3, 3))
        kit.beam("lattice_web", a, b, 0.18, silver)
    for k in range(14):
        a = (rnd.uniform(x0, x1), rnd.uniform(-2.0, 7.0), 10.6 + rnd.uniform(-0.6, 0.6))
        b = (a[0] + rnd.uniform(-5, 5), a[1] + rnd.uniform(-3, 3), a[2] + rnd.uniform(-0.5, 0.5))
        kit.beam("lattice_roof", a, b, 0.2, silver)
    # the footbridge over the forecourt to the hill garden
    kit.beam("footbridge", (-22.0, -8.5, 0.2), (-14.0, -5.0, 4.0), 1.6, silver, d=0.3)
    kit.box("glass_entry", (5.0, -2.6, 0.06), (6.0, 0.2, 3.6), M.window_glow, base=True)
    # the old sugar works chimney, kept on the site
    kit.cyl("darboussier_chimney", (-23.0, 5.0, 7.0), 1.0, 14.0, M.brick, 12, r2=0.7)
    for (x, y) in ((-22, -13), (-12, -14), (0, -14), (12, -14), (22, -13), (23, 5)):
        kit.palm(x, y, rnd.uniform(0.95, 1.1))
    lamps(kit, ((-16, -16.5), (-4, -16.5), (8, -16.5), (20, -16.5)))
    for ang in (-130, -50):
        a = math.radians(ang)
        kit.floodlight((math.cos(a) * 18, 2 + math.sin(a) * 18, 1.0), (0, 0, 6), energy=2500, cone_deg=55)
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#2B2D33"), (10, 0, "#3E78B8"), (21, 1, "#E8C547", "van")])
