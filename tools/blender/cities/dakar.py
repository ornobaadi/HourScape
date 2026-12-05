"""Dakar: the African Renaissance Monument (2010).

Checked against Wikipedia (African Renaissance Monument; 5 Dec 2026),
shapes and colours only: a 49 m bronze group on top of one of the twin
Collines des Mamelles above the Atlantic: a man holding a child aloft on
his left arm, the child pointing out to sea, a woman behind him with her
arm raised; the statue stands on a pedestal at the top of a long broad
staircase; the Mamelles lighthouse on the other hill. Figures simplified.
1 unit = 2 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "dakar",
    "national_of": "SN",
    "title": "African Renaissance Monument",
    "places": ["dakar-sn"],
    "lat": 14.7220, "lon": -17.4950, "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 104,
    "target": (2.5, 0, 17),
}


def figure(kit, x, y, z, h, r, bronze, name):
    """A standing figure: legs, body, shoulders and head."""
    kit.cyl(name + "_legs", (x, y, z + h * 0.22), r * 0.8, h * 0.44, bronze, 8, r2=r * 0.9)
    kit.cyl(name + "_body", (x, y, z + h * 0.62), r, h * 0.36, bronze, 8, r2=r * 1.15)
    kit.ico(name + "_head", (x, y, z + h * 0.9), r * 0.6, bronze)


def build(kit):
    M = kit.M
    bronze = kit.mat("renaissance_bronze", "#5A4733", 0.3)
    hill = kit.mat("mamelles_hill", "#A88E62", 0.95)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("atlantic", (0, 19.0, 0.05), (52, 14, 0.06), kit.mat("atlantic", "#2F7FAF", 0.12), base=True)
    # the hill and the staircase up it
    kit.lathe("mamelle", [(15.0, 0.0), (13.0, 3.0), (9.0, 7.0), (5.5, 9.0), (0.0, 9.6)], hill, 16, loc=(-2.0, 4.0, 0))
    for i in range(12):
        kit.box("staircase", (-2.0, -11.0 + i * 0.9, i * 0.78), (6.0, 1.0, 0.78), M.stone, base=True)
    kit.box("summit_terrace", (-2.0, 4.0, 9.0), (10, 10, 0.6), M.plaza, base=True)
    kit.box("pedestal", (-2.0, 4.0, 9.6), (6.0, 6.0, 3.0), kit.mat("pedestal", "#8E7C68", 0.6), base=True)
    # the group: the woman behind, the man in front holding the child aloft
    z = 12.6
    figure(kit, -3.6, 5.2, z, 14.0, 1.6, bronze, "woman")
    kit.beam("woman_arm", (-4.6, 5.2, z + 10.0), (-6.4, 5.6, z + 13.0), 0.7, bronze)
    figure(kit, -1.0, 3.0, z, 18.0, 2.0, bronze, "man")
    kit.beam("man_arm", (0.6, 3.0, z + 13.5), (2.4, 2.6, z + 18.0), 0.9, bronze)
    kit.cyl("child", (2.6, 2.6, z + 19.8), 0.8, 3.2, bronze, 8, r2=0.6)
    kit.ico("child_head", (2.7, 2.6, z + 22.0), 0.55, bronze)
    kit.beam("child_arm", (3.0, 2.4, z + 20.8), (5.4, 1.4, z + 22.4), 0.35, bronze)
    kit.beam("man_cloak", (-2.0, 3.6, z + 14.0), (-3.0, 4.8, z + 6.0), 1.4, bronze)
    wash(kit, (-2.0, 4.0, 9.6), 34.0, 8.0, energy=0.4)
    # the lighthouse on the second hill
    kit.lathe("mamelle_two", [(9.0, 0.0), (7.0, 2.5), (3.5, 5.0), (0.0, 5.6)], hill, 14, loc=(17.0, 8.0, 0))
    kit.cyl("phare", (17.0, 8.0, 5.6 + 2.0), 1.4, 4.0, kit.mat("phare_white", "#F2F0EA", 0.6), 12)
    kit.cyl("phare_lantern", (17.0, 8.0, 10.2), 0.9, 1.2, M.landmark_glow, 10)
    kit.building_row(-25, -16, -9.0, 5, (3, 6))
    kit.building_row(12, 25, -9.0, 5, (3, 6))
    for x in (-22, -14, 10, 22):
        kit.palm(x, -15.5, 0.85)
    lamps(kit, ((-6, -16.5), (2, -16.5), (-14, -16.5), (14, -16.5)))
    traffic(kit, [(-14, 0, "#E5B53A", "taxi", {"roof": "#2B2D33"}), (2, 1, "#3A8D5C", "bus"), (15, 0, "#F2F0EA")])
