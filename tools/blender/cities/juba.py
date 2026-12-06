"""Juba, South Sudan: a cattle camp on the White Nile.

Drawn from general knowledge of published photos, shapes and colours
only: the cattle camps of the Mundari and other herding peoples along
the White Nile near Juba: herds of tall pale Ankole-type cattle with
huge lyre-shaped horns, tethered to pegs among smoking dung fires at
dusk; round tukul huts of mud walls under steep conical grass
thatch; the broad brown Nile with papyrus and a dugout canoe; acacia
and tall borassus palms on the flat savanna; Jebel Kujur, the rocky
hill above Juba, on the skyline. 1 unit = 1 m."""
import math

from cities._common import hill

CITY = {
    "id": "juba",
    "national_of": "SS",
    "title": "Cattle camp on the Nile",
    "places": ["juba-ss"],
    "lat": 4.8594, "lon": 31.5713, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 88,
    "target": (0.0, 2, 6),
}


def tukul(kit, x, y, r, mud, thatch):
    kit.cyl("tukul_wall", (x, y, 1.0), r, 2.0, mud, 14)
    kit.cyl("tukul_roof", (x, y, 2.0 + r * 1.0), r * 1.35, r * 2.0, thatch, 14, r2=0.0)
    kit.cyl("tukul_tip", (x, y, 2.0 + r * 2.0 + 0.3), 0.08, 0.6, kit.M.trunk, 6)
    kit.opening("tukul_door", (x, y - r + 0.05, 0.05), 0.8, 1.4, 0.15, kit.M.dark, pointed=False)


def cow(kit, x, y, yaw, coat, horn):
    e = kit.empty("cow", (x, y, 0.05), (0, 0, yaw))
    kit.box("cow_body", (0, 0, 0.9), (2.0, 0.8, 0.9), coat, e, base=True)
    kit.box("cow_hump", (0.6, 0, 1.7), (0.5, 0.6, 0.3), coat, e, base=True)
    kit.box("cow_head", (1.25, 0, 1.3), (0.6, 0.45, 0.5), coat, e, base=True)
    for s in (-1, 1):
        kit.beam("horn", (1.35, s * 0.2, 1.8), (1.2, s * 0.8, 2.7), 0.14, horn, parent=e)
        kit.beam("horn_tip", (1.2, s * 0.8, 2.7), (1.35, s * 0.6, 3.4), 0.1, horn, parent=e)
        for lx in (-0.7, 0.7):
            kit.box("cow_leg", (lx, s * 0.25, 0.0), (0.16, 0.16, 0.9), coat, e, base=True)


def build(kit):
    M, rnd = kit.M, kit.rnd
    mud = kit.mat("tukul_mud", "#9C7A58", 0.95)
    thatch = kit.mat("tukul_thatch", "#B89458", 0.95)
    nile = kit.mat("white_nile", "#6F8C8A", 0.15)
    earth = kit.mat("camp_earth", "#B5967A", 0.95)
    papyrus = kit.mat("papyrus", "#6FA04A", 0.85)
    kit.diorama(52)
    kit.box("savanna", (0, 0, 0), (52, 52, 0.04), kit.mat("savanna", "#A9A867", 0.95), base=True)
    kit.box("camp_ground", (0, -4.0, 0), (40.0, 24.0, 0.06), earth, base=True)
    kit.box("nile", (0, 19.0, 0), (52, 14.0, 0.07), nile, base=True)
    hill(kit, "jebel_kujur", 12.0, 25.0, 12.0, 2.0, 10.0, kit.mat("kujur_rock", "#8A7A68", 0.95), rough=0.2,
         top=0.3)
    for k in range(26):   # papyrus along the bank
        x = -25 + k * 2.0 + rnd.uniform(-0.5, 0.5)
        kit.cyl("papyrus", (x, 12.4 + rnd.uniform(-0.4, 0.4), 1.0), 0.6, 2.0, papyrus, 8, r2=0.9)
    kit.prism("canoe", [(-3.0, -0.35), (3.0, -0.35), (3.4, 0), (3.0, 0.35), (-3.0, 0.35), (-3.4, 0)], 0.4,
              kit.mat("dugout", "#5A3D28", 0.8), loc=(-8.0, 18.0, 0.02))

    # the huts at the back of the camp
    for (x, y, r) in ((-17.0, 6.0, 2.2), (-11.0, 8.0, 1.8), (13.0, 7.0, 2.4), (19.0, 4.0, 1.9)):
        tukul(kit, x, y, r, mud, thatch)
    # the herd round the dung fires
    coats = [kit.mat("coat_white", "#ECE6DA", 0.9), kit.mat("coat_cream", "#D9C4A4", 0.9),
             kit.mat("coat_brown", "#8A5A3C", 0.9), kit.mat("coat_pied", "#B9AFA2", 0.9)]
    horn = kit.mat("horn", "#E6DCC6", 0.6)
    fires = ((-6.0, -6.0), (5.0, -3.0), (-1.0, -12.0), (10.0, -10.0))
    taken = list(fires)
    for k in range(16):
        for _ in range(40):
            x, y = rnd.uniform(-16, 15), rnd.uniform(-13, 2)
            if all(math.hypot(x - px, y - py) > 2.6 for px, py in taken):
                break
        taken.append((x, y))
        cow(kit, x, y, rnd.uniform(0, 2 * math.pi), rnd.choice(coats), horn)
        kit.cyl("peg", (x - 2.0, y, 0.3), 0.06, 0.6, M.trunk, 4)
    ember = kit.mat("dung_fire", "#5A4A40", 0.9, "#FF8A3A", 3.0, night=True)
    smoke = kit.mat("smoke", "#D9D4CC", 0.95)
    for (x, y) in fires:
        kit.cyl("fire", (x, y, 0.15), 0.7, 0.3, ember, 10)
        kit.ico("smoke", (x + 0.3, y, 2.0), 1.0, smoke, squash=1.4)
        kit.ico("smoke", (x + 0.9, y + 0.3, 4.0), 1.4, smoke, squash=1.2)
    # trees on the savanna
    for (x, y) in ((-22, -14), (22, -15), (-23, 9), (23, 11)):
        kit.cyl("acacia_trunk", (x, y, 1.5), 0.2, 3.0, M.trunk, 6)
        kit.cyl("acacia_crown", (x, y, 3.3), 2.8, 0.8, M.leaves[1], 12, r2=2.2)
    for (x, y) in ((-20, 0), (21, -6), (-4, 10), (6, 10)):
        kit.palm(x, y, rnd.uniform(1.2, 1.4), lean=0.03)
    kit.box("track", (0, -21.5, 0), (52, 4.0, 0.07), kit.mat("murram", "#A86B45", 0.95), base=True)
    kit.vehicle(-12.0, -21.5, 0, "#F2F0EA", "van")
    kit.vehicle(10.0, -21.5, math.pi, "#3E78B8")
