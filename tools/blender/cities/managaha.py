"""Saipan: Managaha Island in the lagoon.

Drawn from general knowledge of published photos, shapes and colours
only: the little round islet of Managaha in Saipan's lagoon, a ring of
white sand round a dense green crown of ironwood and tropical trees,
rusting Second World War guns among the trees and the wreck of a
tank in the shallows; the glass-clear turquoise lagoon shading to
deep blue at the reef; ferries and boats; on the near shore Garapan's
beach, palms and a row of hotels, with Mount Tapochau behind on the
left. 1 unit = 4 m."""
import math

from cities._common import hill, lamps, traffic

CITY = {
    "id": "managaha",
    "national_of": "MP",
    "title": "Managaha Island",
    "places": ["saipan-mp"],
    "lat": 15.2410, "lon": 145.7120, "tz_hours": 10,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 3, 7),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    shallow = kit.mat("saipan_shallow", "#5ED6D0", 0.1)
    lagoon = kit.mat("saipan_lagoon", "#2FB2C4", 0.1)
    deep = kit.mat("saipan_deep", "#1F6FA8", 0.12)
    sand = kit.mat("managaha_sand", "#F4EEDC", 0.95)
    rust = kit.mat("rust", "#7A4A30", 0.8)
    kit.diorama(52)
    kit.box("deep", (0, 22.0, 0), (52, 8.0, 0.06), deep, base=True)
    kit.box("lagoon", (0, 3.5, 0), (52, 29.0, 0.07), lagoon, base=True)
    kit.box("near_beach", (0, -14.5, 0), (52, 7.0, 0.12), sand, base=True)
    kit.box("beach_road", (0, -21.5, 0), (52, 5.0, 0.07), M.road, base=True)

    # the islet: shallows, sand ring, tree crown
    ix, iy = 4.0, 6.0
    kit.cyl("islet_shallows", (ix, iy, 0.08), 14.0, 0.04, shallow, 32)
    kit.cyl("islet_sand", (ix, iy, 0.12), 10.0, 0.24, sand, 32)
    kit.cyl("islet_ground", (ix, iy, 0.3), 7.5, 0.4, kit.mat("islet_ground", "#9CA46A", 0.95), 24)
    for k in range(26):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(0, 6.2)
        x, y = ix + r * math.cos(a), iy + r * math.sin(a)
        if rnd.random() < 0.35:
            kit.conifer(x, y, rnd.uniform(0.9, 1.2))
        else:
            kit.tree(x, y, rnd.uniform(1.0, 1.4))
    for (x, y) in ((ix - 8.5, iy - 3.0), (ix + 8.6, iy - 2.0), (ix - 6.0, iy - 6.6), (ix + 5.0, iy - 7.6)):
        kit.palm(x, y, rnd.uniform(0.9, 1.1), lean=0.18)
    # the guns and the tank wreck in the shallows
    for (x, y, a) in ((ix - 3.0, iy - 7.2, 0.3), (ix + 2.0, iy - 8.0, -0.2)):
        e = kit.empty("gun", (x, y, 0.36), (0, 0, a))
        kit.box("gun_base", (0, 0, 0), (1.2, 1.2, 0.6), rust, e, base=True)
        kit.beam("gun_barrel", (0, 0, 0.6), (0, -2.2, 1.0), 0.25, rust, parent=e)
    e = kit.empty("tank", (ix + 11.0, iy - 6.0, 0.0), (0, 0, 0.6))
    kit.box("tank_hull", (0, 0, 0), (2.4, 1.5, 0.7), rust, e, base=True)
    kit.box("tank_turret", (0.2, 0, 0.7), (1.0, 0.9, 0.4), rust, e, base=True)
    # boats and the ferry
    kit.boat(-14.0, 0.0, 0.3, 8.0, "#F2F0EA")
    kit.boat(-8.0, -9.0, -0.2, 5.0, "#E8C547", cabin=False)
    kit.boat(18.0, -6.0, 0.6, 5.0, "#3E78B8", cabin=False)
    kit.boat(20.0, 20.0, 0.1, 6.0, "#F2F0EA")
    # Garapan's shore: palms, hotels, Mount Tapochau
    hill(kit, "tapochau", -20.0, -12.5, 6.0, 4.0, 9.0, kit.mat("tapochau", "#4C8A4A", 0.95), rough=0.15, top=0.2)
    kit.set_walls(["#F4EFE6", "#E9D9B5", "#CFE6E0"])
    for (x, w, h) in ((-6.0, 7.0, 7.0), (4.0, 6.0, 5.5), (14.0, 8.0, 9.0), (23.0, 5.0, 6.0)):
        kit.building(x, -13.0, w, 3.2, h, rooftop_tank=0.0, stair_room=0.3)
    for x in (-12, -1, 9, 19):
        kit.palm(x, -17.0, rnd.uniform(1.0, 1.2))
    lamps(kit, ((-10, -18.6), (6, -18.6), (20, -18.6)), height=4.5)
    traffic(kit, [(-16, 0, "#F2F0EA"), (-2, 1, "#E8C547", "van"), (12, 0, "#2B2D33")])
