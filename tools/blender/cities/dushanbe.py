"""Dushanbe: the Ismoil Somoni monument on Dousti Square (1999).

Drawn from general knowledge of published photos, shapes and colours
only: a bronze statue of Ismoil Somoni holding up a sceptre, standing
before a tall arch of pale stone topped with a large gilded crown with
seven stars; a red granite base, fountains and flower beds in front and
the wide avenue and plane trees around. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "dushanbe",
    "national_of": "TJ",
    "title": "Ismoil Somoni Monument",
    "places": ["dushanbe-tj"],
    "lat": 38.5762, "lon": 68.7791, "tz_hours": 5,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (1.0, 0, 11),
}


def build(kit):
    M = kit.M
    pale = kit.mat("arch_stone", "#ECE4D2", 0.7)
    granite = kit.mat("red_granite", "#8C4A3E", 0.5)
    gold = kit.mat("crown_gold", "#D9AD3F", 0.3)
    bronze = kit.mat("somoni_bronze", "#6B5232", 0.4)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("square", (0, -1, 0), (52, 34, 0.06), M.plaza, base=True)
    for sx in (-1, 1):
        kit.box("flower_lawn", (sx * 15, -8, 0.06), (14, 14, 0.1), M.grass, base=True)
    kit.box("fountain_pool", (0, -9.0, 0.06), (14, 7, 0.6), granite, base=True)
    kit.box("fountain_water", (0, -9.0, 0.3), (13, 6, 0.4), M.water, base=True)
    for x in (-4.5, -1.5, 1.5, 4.5):
        kit.cyl("fountain_jet", (x, -9.0, 1.7), 0.25, 2.2, kit.mat("spray", "#E6F0F6", 0.2), 8, r2=0.08)

    cx, cy = 0.0, 6.0
    for i in range(4):   # stepped red granite base
        kit.box("monument_step", (cx, cy, 0.06 + i * 0.6), (16 - i * 1.6, 10 - i * 1.2, 0.6), granite, base=True)
    z0 = 2.46
    # the arch: two piers and a semicircular head
    for sx in (-1, 1):
        kit.box("arch_pier", (cx + sx * 4.2, cy + 1.5, z0), (2.6, 2.4, 11.0), pale, base=True)
    kit.arch("arch_head", (cx, cy + 1.5, z0 + 11.0), 5.8, 2.6, 2.4, pale, segs=14)
    kit.box("arch_attic", (cx, cy + 1.5, z0 + 13.6), (11.0, 2.4, 3.2), pale, base=True)
    kit.box("arch_attic_trim", (cx, cy + 1.5, z0 + 13.6), (11.4, 2.6, 0.4), gold, base=True)
    # the crown with its seven stars
    cz = z0 + 16.8
    kit.cyl("crown_band", (cx, cy + 1.5, cz + 0.9), 3.2, 1.8, gold, 24)
    kit.dome("crown_dome", (cx, cy + 1.5, cz + 1.7), 3.0, gold, h=2.6)
    for i in range(7):
        a = math.pi * (0.1 + 0.8 * i / 6)
        x, z = cx - math.cos(a) * 4.2, cz + 3.0 + math.sin(a) * 2.6
        kit.ico("crown_star", (x, cy + 1.5, z), 0.5, gold)
    kit.ico("crown_top", (cx, cy + 1.5, cz + 4.6), 0.5, gold)
    # Ismoil Somoni before the arch, sceptre raised
    sx_, sy_ = cx, cy - 1.0
    kit.box("statue_plinth", (sx_, sy_, z0), (2.6, 2.6, 1.6), granite, base=True)
    kit.cyl("statue_robe", (sx_, sy_, z0 + 1.6 + 2.0), 1.0, 4.0, bronze, 10, r2=0.55)
    kit.ico("statue_head", (sx_, sy_, z0 + 6.0), 0.5, bronze)
    kit.beam("statue_arm", (sx_ + 0.5, sy_, z0 + 5.0), (sx_ + 1.1, sy_ - 0.3, z0 + 7.0), 0.28, bronze)
    kit.beam("sceptre", (sx_ + 1.15, sy_ - 0.3, z0 + 6.4), (sx_ + 1.3, sy_ - 0.35, z0 + 9.0), 0.14, gold)
    kit.ico("sceptre_head", (sx_ + 1.3, sy_ - 0.35, z0 + 9.2), 0.3, gold)
    wash(kit, (cx, cy, 0), 24.0, 8.0, energy=1.0)

    for x in (-21, -15, 15, 21):
        for y in (4, 14):
            kit.tree(x, y, 1.05)
    lamps(kit, ((-9, -16.5), (9, -16.5), (-9, -4), (9, -4)))
    traffic(kit, [(-14, 0, "#E7E2D6"), (3, 1, "#2B2D33"), (17, 0, "#E2B44C", "bus")])
