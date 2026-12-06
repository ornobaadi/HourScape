"""Banjul: Arch 22.

Drawn from general knowledge of published photos, shapes and colours
only: the 35 m gateway (1996) over the main road into Banjul; two legs of
four tall square columns each carry a broad gallery block (a museum and
viewing deck) under a stepped roof; cream render with ochre-gold trim;
the Unknown Soldier statue at its foot; palms along the avenue.
1 unit = 1.4 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "banjul",
    "national_of": "GM",
    "title": "Arch 22",
    "places": ["banjul-gm"],
    "lat": 13.4531, "lon": -16.5775, "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 3, 11),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    cream = kit.mat("arch_cream", "#EFE5CF", 0.75)
    gold = kit.mat("arch_gold", "#C99A3E", 0.45)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    # Independence Drive runs back under the arch
    kit.box("avenue", (0, 3.0, 0), (10.0, 44.0, 0.06), M.road, base=True)
    for k in range(7):
        kit.box("dash", (0, -15.0 + k * 6.0, 0.06), (0.25, 2.2, 0.02), M.line, base=True)
    kit.box("plaza", (0, 3.0, 0.0), (34.0, 16.0, 0.05), kit.mat("arch_plaza", "#D7CCB4", 0.9), base=True)

    ay = 3.0
    H = 18.0
    for sx in (-1, 1):   # the two legs, four columns each
        lx = sx * 8.5
        for cx in (-1.6, 1.6):
            for cy in (-1.6, 1.6):
                kit.box("column", (lx + cx, ay + cy, 0.06), (1.6, 1.6, H), cream, base=True)
                kit.box("column_cap", (lx + cx, ay + cy, H - 0.8), (2.0, 2.0, 0.8), gold, base=True)
        kit.box("leg_plinth", (lx, ay, 0.06), (6.0, 6.0, 1.0), gold, base=True)
    # the gallery block and its stepped roof
    z = H + 0.06
    kit.box("gallery", (0, ay, z), (24.0, 8.0, 6.0), cream, base=True)
    kit.box("gallery_band", (0, ay, z), (24.3, 8.3, 0.8), gold, base=True)
    for k in range(9):
        kit.box("gallery_window", (-10.0 + k * 2.5, ay - 4.05, z + 2.2), (1.4, 0.12, 2.4), M.window_glow, base=True)
    z += 6.0
    for k, (w, d) in enumerate(((25.0, 9.0), (19.0, 7.0), (13.0, 5.0))):
        kit.box("roof_step", (0, ay, z), (w, d, 1.4), gold if k % 2 == 0 else cream, base=True)
        z += 1.4
    kit.prism("roof_top", [(-5.5, -2.0), (5.5, -2.0), (5.5, 2.0), (-5.5, 2.0)], 2.4, gold, loc=(0, ay, z),
              top_scale=0.3)
    kit.cyl("roof_finial", (0, ay, z + 2.4 + 0.8), 0.15, 1.6, gold, 6)
    # the arch soffit between the legs
    kit.arch("arch_soffit", (0, ay, H - 5.0), 11.0, 0.8, 5.0, cream, segs=14)

    # the Unknown Soldier
    bronze = kit.mat("soldier_bronze", "#4E5C52", 0.4)
    kit.box("soldier_plinth", (-9.5, -8.0, 0.06), (2.4, 2.4, 2.0), cream, base=True)
    kit.cyl("soldier", (-9.5, -8.0, 2.06 + 1.1), 0.45, 2.2, bronze, 10, r2=0.35)
    kit.ico("soldier_head", (-9.5, -8.0, 4.6), 0.32, bronze)

    kit.set_walls(["#EFE6D2", "#E5D3B3", "#F2EEE4", "#D9C2A0", "#CFE0D8"])
    for (x, y, w, d, h) in ((-19.0, -12.0, 8, 6, 6.0), (19.0, -12.0, 8, 6, 6.0), (-20.0, 17.0, 9, 8, 8.0),
                            (19.0, 18.0, 9, 8, 9.0)):
        kit.building(x, y, w, d, h, rooftop_tank=0.3, stair_room=0.2)
    for y in (-14.0, -8.0, 14.0, 20.0):
        for sx in (-1, 1):
            kit.palm(sx * 7.0, y, rnd.uniform(0.95, 1.1), lean=0.04)
    wash(kit, (0, ay, 0.06), 28.0, 12.0, energy=0.22)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-14, 0), (14, 0)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-4, 1, "#E8C547", "taxi"), (12, 0, "#3E9E5B", "bus")])
    kit.vehicle(-2.2, 10.0, math.pi / 2, "#C9302C")
    kit.vehicle(2.2, -6.0, -math.pi / 2, "#2B2D33")
