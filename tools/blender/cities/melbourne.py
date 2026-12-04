"""Melbourne: Flinders Street Station with its green copper dome and clock
tower, a green-and-gold W-class tram on the corner.

Proportions (from memory of published figures, not verified this session): Edwardian Baroque station
(1910), yellow-ochre render with cream and red-brick banding, a long
facade along Flinders Street, the corner dome over the main entrance and
the clock tower at the Elizabeth St end. Scale: 1 unit = 2.4 m."""
import math

CITY = {
    "id": "melbourne",
    "title": "Flinders Street Station",
    "places": ["melbourne-au"],
    "lat": -37.8183,
    "lon": 144.9671,
    "tz_hours": 10,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    ochre = kit.mat("flinders_ochre", "#E2A54C", 0.8)
    cream = kit.mat("flinders_cream", "#F1E3C4", 0.8)
    brick = M.brick
    copper = kit.mat("flinders_copper", "#5FA58E", 0.55)
    kit.set_walls(["#D9C7A2", "#C9B79C", "#B9C8D6", "#E5D8BC"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("swanston", (17.5, 0, 0), (5, 40, 0.07), M.road, base=True)
    kit.water(0, 22.5, 52, 7)   # the Yarra behind the platforms
    station(kit, -1.0, 0.0, ochre, cream, brick, copper)
    # Federation-era blocks across the road on the right
    y = -15.0
    while y < 18:
        d = min(rnd.uniform(5.5, 7.5), 19 - y)
        kit.building(23.0, y + d / 2, 5.0, d - 0.5, rnd.uniform(8, 16), rooftop_tank=0, stair_room=0.2)
        y += d
    for p in [(-18, -17), (0, -17), (14, -17), (14, 10)]:
        kit.lamp(*p)
    kit.floodlight((12, -14, 0.6), (11, -3, 16), energy=12000, cone_deg=45)
    kit.floodlight((-16, -14, 0.6), (-18, -3, 16), energy=9000, cone_deg=45)
    w_class_tram(kit, 0.0, -21.2)
    kit.vehicle(-15, -23.8, math.pi, "#E8E4DA", "car")
    kit.vehicle(17.5, -6, math.pi / 2, "#F2C230", "taxi")


def station(kit, x, y, ochre, cream, brick, copper):
    e = kit.empty("FlindersSt", (x, y, 0))
    L, D = 34.0, 9.0
    kit.box("range", (0, 0, 0), (L, D, 7.0), ochre, e, base=True)
    for z in (2.6, 4.9, 6.6):
        kit.box("band", (0, 0, z), (L + 0.1, D + 0.1, 0.35), cream, e, base=True)
    kit.box("roof", (0, 0, 7.0), (L, D - 1.0, 0.8), kit.M.roof, e, base=True)
    for k in range(13):
        kx = -L / 2 + 1.4 + k * (L - 2.8) / 12
        kit.opening("arch_win", (kx, -D / 2 + 0.25, 3.0), 1.3, 1.9, 0.35, kit.M.window_glow, e, pointed=False)
        kit.opening("arch_win2", (kx, -D / 2 + 0.25, 5.2), 1.0, 1.4, 0.35, kit.M.window_glow, e, pointed=False)
    for k in range(-3, 4):  # parapet piers and small domed corner turrets
        kit.box("parapet", (k * 4.6, -D / 2 + 0.2, 7.0), (0.6, 0.6, 1.4), cream, e, base=True)
    # corner block with the great dome over the main entrance
    cx = L / 2 - 2.5
    kit.box("dome_block", (cx, 0, 0), (9.0, D + 1.6, 9.5), ochre, e, base=True)
    kit.box("dome_band", (cx, 0, 9.5), (9.4, D + 2.0, 0.5), cream, e, base=True)
    kit.opening("entrance", (cx, -(D + 1.6) / 2 + 0.3, 0), 4.6, 6.6, 0.45, kit.M.window_glow, e, pointed=False)
    kit.arch("entrance_ring", (cx, -(D + 1.6) / 2 - 0.1, 6.6 - 2.3), 4.6, 0.6, 0.3, cream, e, segs=12)
    kit.cyl("drum", (cx, 0, 11.0), 3.4, 2.0, ochre, 16, e)
    kit.cyl("drum_band", (cx, 0, 12.1), 3.6, 0.3, cream, 16, e)
    kit.dome("dome", (cx, 0, 12.2), 3.5, copper, h=4.0, segs=20, parent=e)
    kit.cyl("lantern", (cx, 0, 16.8), 0.8, 1.4, cream, 8, e)
    kit.cyl("lantern_cap", (cx, 0, 17.9), 0.9, 0.9, copper, 8, e, r2=0.1)
    for sx in (-1, 1):
        kit.cyl("turret", (cx + sx * 4.2, -(D + 1.6) / 2 + 0.6, 10.6), 0.8, 2.2, cream, 8, e)
        kit.dome("turret_dome", (cx + sx * 4.2, -(D + 1.6) / 2 + 0.6, 11.7), 0.85, copper, h=1.1, segs=10, parent=e)
    # the clock tower at the other end
    tx = -L / 2 + 2.6
    kit.box("clock_tower", (tx, 0, 0), (4.6, 4.6, 16.0), ochre, e, base=True)
    for z in (7.0, 12.0):
        kit.box("ct_band", (tx, 0, z), (4.9, 4.9, 0.35), cream, e, base=True)
    clock = kit.mat("flinders_clock", "#F4F1EA", 0.4, "#FFE7B0", 2.0, night=True)
    kit.cyl("clock", (tx, -2.38, 13.8), 1.2, 0.12, clock, 20, e, rot=(math.pi / 2, 0, 0))
    kit.cyl("clock_e", (tx + 2.38, 0, 13.8), 1.2, 0.12, clock, 20, e, rot=(0, math.pi / 2, 0))
    kit.dome("ct_dome", (tx, 0, 16.0), 2.4, copper, h=2.6, segs=12, parent=e)
    kit.cyl("ct_spire", (tx, 0, 19.2), 0.2, 1.6, cream, 6, e, r2=0.04)
    # the famous row of clocks over the entrance steps
    for k in range(5):
        kit.box("clocks", (cx - 2.0 + k * 1.0, -(D + 1.6) / 2 - 0.3, 7.4), (0.6, 0.12, 0.6), clock, e, base=True)


def w_class_tram(kit, x, y):
    e = kit.empty("tram", (x, y, 0.06))
    green = kit.mat("wclass_green", "#2F6B45", 0.5)
    gold = kit.mat("wclass_cream", "#E8C766", 0.5)
    kit.box("body", (0, 0, 0.5), (12.0, 2.4, 1.5), green, e, base=True)
    kit.box("windows", (0, 0, 2.0), (11.6, 2.45, 0.9), kit.mat("glass", "#2C3A4E", 0.2), e, base=True)
    kit.box("roof", (0, 0, 2.9), (12.2, 2.5, 0.35), gold, e, base=True)
    kit.box("clerestory", (0, 0, 3.25), (8.0, 1.4, 0.3), green, e, base=True)
    kit.beam("pole", (2, 0, 3.5), (-1, 0, 5.4), 0.06, kit.M.iron, e)
    for wx in (-4.0, 4.0):
        for wy in (-1.2, 1.2):
            kit.cyl("wheel", (wx, wy, 0.38), 0.38, 0.25, kit.M.tire, 10, e, (math.pi / 2, 0, 0))
