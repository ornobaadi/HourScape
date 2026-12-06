"""Maseru: the Basotho Hat building.

Drawn from general knowledge of published photos, shapes and colours
only: the craft centre at the entrance to the city, built in the shape
of the mokorotlo, the conical woven Basotho hat that is the national
symbol: a broad thatch-coloured cone rising in rings to a stacked knob
on top, on a low round wall; beside it the hat itself on the flag; Qiloane
hill (whose shape the hat copies) and the flat-topped mountains behind.
1 unit = 1 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "maseru",
    "national_of": "LS",
    "title": "Basotho Hat",
    "places": ["maseru-ls"],
    "lat": -29.3100, "lon": 27.4786, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (0.0, 3, 8),
}


def hat(kit, x, y, z, s, straw, band, segs=24):
    """The mokorotlo: a flared cone in rings, the woven knob on top."""
    prof = [(10.0 * s, 0.0), (9.6 * s, 0.8 * s), (8.4 * s, 2.6 * s), (6.6 * s, 5.0 * s), (4.6 * s, 7.6 * s),
            (2.8 * s, 10.0 * s), (1.5 * s, 11.8 * s), (0.0, 12.6 * s)]
    kit.lathe("hat_cone", prof, straw, segs, loc=(x, y, z))
    for k, (r, h) in enumerate(((9.15, 1.6), (7.55, 3.8), (5.65, 6.3), (3.75, 8.8))):
        kit.lathe("hat_ring", [(r * s + 0.25 * s, h * s - 0.25 * s), (r * s + 0.32 * s, h * s), (r * s - 0.5 * s,
                                                                                               h * s + 0.5 * s)],
                  band, segs, loc=(x, y, z), caps=False)
    kx, kz = x, z + 12.2 * s
    for k, (r, h) in enumerate(((1.1, 0.7), (0.85, 0.7), (0.6, 0.6))):
        kit.cyl("hat_knob", (kx, y, kz + h * s / 2), r * s, h * s, band if k % 2 == 0 else straw, 12)
        kz += h * s
    kit.ico("hat_knob_top", (kx, y, kz + 0.3 * s), 0.45 * s, straw)


def build(kit):
    M, rnd = kit.M, kit.rnd
    straw = kit.mat("mokorotlo_straw", "#C9A35E", 0.95)
    band = kit.mat("mokorotlo_band", "#8A6A3A", 0.9)
    stone = kit.mat("hat_wall", "#B9A88C", 0.9)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("forecourt", (0, -9.0, 0), (24.0, 14.0, 0.06), kit.mat("forecourt", "#D2C3A6", 0.9), base=True)

    hx, hy = 0.0, 4.0
    kit.cyl("hat_wall", (hx, hy, 0.06 + 1.6), 10.4, 3.2, stone, 28)
    for k in range(10):   # windows round the drum, the doorway at the front
        a = math.radians(-160 + k * 16)
        kit.box("hat_window", (hx + 10.4 * math.cos(a), hy + 10.4 * math.sin(a), 0.9), (0.25, 1.4, 1.6),
                M.window_glow, base=True, rot=(0, 0, a))
    hat(kit, hx, hy, 3.26, 1.12, straw, band)
    kit.box("porch", (hx, hy - 10.6, 0.06), (4.0, 2.4, 3.0), stone, base=True)
    kit.box("porch_door", (hx, hy - 11.85, 0.06), (2.0, 0.12, 2.4), M.window_glow, base=True)
    kit.box("flagpole", (11.0, -8.0, 0.06), (0.15, 0.15, 9.0), M.pole, base=True)
    for k, col in enumerate(("#2E5DA8", "#F2F0EA", "#2E8B57")):   # Lesotho's flag, the hat at its centre
        kit.box("flag", (11.9, -8.0, 8.4 - k * 0.5), (1.8, 0.05, 0.5), kit.mat(f"ls_flag_{k}", col, 0.7),
                base=True)

    # Qiloane and the flat-topped mountains behind
    rock = kit.mat("maloti_rock", "#9A8466", 0.95)
    grass = kit.mat("maloti_grass", "#9FA867", 0.95)
    for (x0, x1, h, m) in ((-26.0, -6.0, 13.0, grass), (8.0, 26.0, 12.0, grass)):
        kit.prism("mesa", [(x0, 18.0), (x1, 18.0), (x1, 25.8), (x0, 25.8)], h, m, top_scale=0.75)
        kit.prism("mesa_cap", [(x0 + 3, 19.0), (x1 - 3, 19.0), (x1 - 3, 24.8), (x0 + 3, 24.8)], 2.0, rock,
                  z=h - 0.5, top_scale=0.9)
    kit.cyl("qiloane", (0.0, 21.5, 7.0), 4.5, 14.0, rock, 14, r2=1.1)
    kit.cyl("qiloane_top", (0.0, 21.5, 14.0 + 1.0), 1.4, 2.0, rock, 10, r2=0.6)

    kit.set_walls(["#E7DDC8", "#D3CBBE", "#E9D8B6", "#C9D3D8"])
    for (x, y, w, d, h) in ((-20.0, -11.0, 7, 6, 6.0), (20.0, 2.0, 7, 8, 9.0), (-20.0, 4.0, 7, 8, 8.0)):
        kit.building(x, y, w, d, h, rooftop_tank=0.3, stair_room=0.2)
    for (x, y) in ((-14, -14), (14, -14), (-15, 12), (15, 12), (-6, -14)):
        kit.tree(x, y, rnd.uniform(0.8, 1.0))
    wash(kit, (hx, hy, 0.06), 17.0, 11.0, energy=0.22)
    lamps(kit, ((-9, -16.5), (5, -16.5), (-11, -6), (7, -10)))
    traffic(kit, [(-16, 0, "#F2F0EA"), (-3, 1, "#2B2D33"), (9, 0, "#3E78B8", "bus"), (21, 1, "#C9302C")])
