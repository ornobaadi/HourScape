"""Eswatini: Sibebe Rock near Mbabane.

Drawn from general knowledge of published photos, shapes and colours
only: Sibebe, the huge bare granite dome just north of Mbabane, said to
be the second-largest rock in the world after Uluru: a vast smooth
grey-pink whaleback streaked dark by rain, with a few trees in its
cracks and loose boulders round its foot; the green grassy hills of
the highveld; in front a traditional Swazi homestead of beehive huts
(indlu) thatched with grass over a frame, inside a reed fence, and a
cattle byre. 1 unit = 6 m for the rock."""
import math

from cities._common import hill, loft

CITY = {
    "id": "sibebe",
    "national_of": "SZ",
    "title": "Sibebe Rock",
    "places": ["mbabane-sz"],
    "lat": -26.2470, "lon": 31.1640, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (0.0, 4, 10),
}


def beehive(kit, x, y, r, thatch):
    kit.lathe("indlu", [(r, 0.0), (r * 1.02, r * 0.4), (r * 0.9, r * 0.85), (r * 0.65, r * 1.25),
                        (r * 0.3, r * 1.5), (0.0, r * 1.58)], thatch, 16, loc=(x, y, 0.04))
    kit.opening("indlu_door", (x, y - r + 0.1, 0.04), 0.7, 0.8, 0.25, kit.M.dark, pointed=False)
    kit.lathe("rope", [(r * 0.93, r * 0.8), (r * 0.95, r * 0.86)], kit.M.trunk, 16, loc=(x, y, 0.04))


def build(kit):
    M, rnd = kit.M, kit.rnd
    granite = kit.mat("sibebe_granite", "#A39A93", 0.85)
    streak = kit.mat("sibebe_streak", "#6F6863", 0.9)
    grass = kit.mat("highveld", "#7FA65A", 0.95)
    thatch = kit.mat("swazi_thatch", "#C3A061", 0.95)
    reed = kit.mat("reed_fence", "#9C7E4C", 0.95)
    kit.diorama(52)
    kit.box("veld", (0, 0, 0), (52, 52, 0.04), grass, base=True)
    hill(kit, "highveld", -18.0, 23.0, 14.0, 4.0, 9.0, kit.mat("veld_hill", "#6A9450", 0.95), rough=0.15, top=0.3)
    hill(kit, "highveld", 20.0, 23.0, 12.0, 4.0, 8.0, kit.mat("veld_hill2", "#5E8A48", 0.95), rough=0.15, top=0.3)

    # the dome: an elongated whaleback, a loft of smooth ellipses
    cx, cy = 2.0, 12.0
    n = 20
    levels = []
    for z, rx, ry in ((0.0, 22.0, 9.0), (6.0, 20.5, 8.4), (12.0, 17.5, 7.2), (16.0, 13.5, 5.6), (18.5, 9.0, 3.8),
                      (19.6, 4.0, 1.8)):
        ring = [(cx + rx * math.cos(2 * math.pi * k / n) + 1.2 * math.sin(3 * k),
                 cy + ry * math.sin(2 * math.pi * k / n)) for k in range(n)]
        levels.append((z, ring))
    loft(kit, "sibebe", levels, granite)
    for k in range(9):   # rain streaks down the front face
        x = cx - 14 + k * 3.4 + rnd.uniform(-0.6, 0.6)
        t = 1 - abs(x - cx) / 22
        kit.beam("streak", (x, cy - 8.6 * t - 0.3, 0.4), (x * 0.9 + cx * 0.1, cy - 5.0 * t, 15.0 * t), 0.7, streak,
                 d=0.2)
    for (x, y, z) in ((-8.0, 4.4, 6.5), (7.0, 4.8, 8.0), (-2.0, 7.0, 14.0)):
        kit.ico("crack_tree", (x, y, z), 1.2, M.leaves[2], squash=0.8)
    for (x, y, r) in ((-18.0, 4.0, 1.6), (-14.0, 2.5, 1.1), (19.0, 4.5, 1.8), (22.0, 6.0, 1.2), (14.0, 3.0, 0.9)):
        kit.ico("boulder", (x, y, r * 0.6), r, granite, squash=0.75)

    # the homestead in front
    for (x, y, r) in ((-10.0, -6.0, 2.6), (-3.5, -4.5, 3.0), (3.0, -6.0, 2.4), (9.0, -5.0, 2.7)):
        beehive(kit, x, y, r, thatch)
    for k in range(50):   # the reed fence round the yard
        a = 2 * math.pi * k / 50
        x, y = 0.0 + 15.0 * math.cos(a), -7.0 + 6.0 * math.sin(a)
        if -0.25 < math.cos(a) < 0.25 and math.sin(a) < 0:
            continue   # the gateway
        kit.box("reed", (x, y, 0.04), (2.0, 0.2, 1.6), reed, base=True, rot=(0, 0, a + math.pi / 2))
    for k in range(18):   # the cattle byre: a ring of posts
        a = 2 * math.pi * k / 18
        kit.cyl("byre_post", (18.0 + 3.0 * math.cos(a), -12.0 + 3.0 * math.sin(a), 0.8), 0.15, 1.6, M.trunk, 6)
    for (x, y, yaw) in ((17.5, -12.5, 0.4), (19.0, -11.0, 2.0)):
        e = kit.empty("cow", (x, y, 0.04), (0, 0, yaw))
        coat = kit.mat("nguni", "#6E4B36", 0.9)
        kit.box("cow_body", (0, 0, 0.8), (1.8, 0.7, 0.8), coat, e, base=True)
        kit.box("cow_head", (1.1, 0, 1.1), (0.5, 0.4, 0.45), coat, e, base=True)
        for lx in (-0.6, 0.6):
            for ly in (-0.22, 0.22):
                kit.box("cow_leg", (lx, ly, 0.0), (0.14, 0.14, 0.8), coat, e, base=True)
    for (x, y) in ((-22, -15), (-17, -18), (22, -2), (-23, 6), (13, -18)):
        kit.tree(x, y, rnd.uniform(1.0, 1.3))
    kit.box("track", (0, -21.0, 0), (52, 4.0, 0.07), kit.mat("red_track", "#A86B45", 0.95), base=True)
    kit.box("path", (0, -16.0, 0.04), (2.4, 6.0, 0.03), kit.mat("red_track", "#A86B45", 0.95), base=True)
    kit.vehicle(-12.0, -21.0, 0, "#F2F0EA")
    for ang in (-120, -60):
        a = math.radians(ang)
        kit.floodlight((math.cos(a) * 14, -6 + math.sin(a) * 14, 2.0), (0, -6, 2.0), energy=1200, cone_deg=55)
