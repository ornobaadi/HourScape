"""Karachi: the Mazar-e-Quaid, the white marble mausoleum on its terraced
platform in the gardens, with its fountains; a decorated bus.

Proportions from memory of published figures, not verified this session:
a ~75 m square base, ~43 m high; a white marble cube with tall Moorish
pointed arches on each face, curved copper grilles, and a shallow-shouldered
dome; set on a raised platform reached by terraces. Scale: 1 unit = 2.3 m.
Rights note: the architect (Yahya Merchant, d. 1990); see PROVENANCE.md."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "karachi",
    "title": "Mazar-e-Quaid",
    "places": ["karachi-pk"],
    "lat": 24.8750,
    "lon": 67.0408,
    "tz_hours": 5,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}

S = 1 / 2.3


def build(kit):
    M, rnd = kit.M, kit.rnd
    marble = kit.mat("mazar_marble", "#F4F2EC", 0.55)
    shade = kit.mat("mazar_shade", "#DAD6CC", 0.6)
    copper = kit.mat("mazar_grille", "#6F9E8A", 0.5)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("gardens", (0, 2, 0), (52, 40, 0.08), M.grass, base=True)
    # fountain avenue up to the platform
    kit.box("avenue", (0, -10.5, 0.08), (6, 13, 0.06), M.plaza, base=True)
    kit.water(0, -10.5, 2.2, 12, z=0.15)
    for k in range(5):
        kit.cyl("jet", (0, -15.5 + k * 2.5, 0.6), 0.08, 1.0, kit.mat("jet", "#F4F8FF", 0.2, "#DDEBFF", 2.0, night=True), 6)
    mazar(kit, 0.0, 6.0, marble, shade, copper)
    wash(kit, (0.0, 6.0, 2.4), 20.0, 11.0)
    for x in (-20, -15, 15, 20):
        for y in (-12, -4, 4, 12, 20):
            kit.palm(x, y, 0.85) if (x + y) % 2 else kit.tree(x, y, 0.9)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-6, -4), (6, -4)), height=4.0)
    for sx in (-1, 1):
        kit.floodlight((sx * 8, -6, 0.6), (0, 6, 12), energy=14000, cone_deg=55)
    traffic(kit, [(-14, 0, "#E03C8A", "bus", {}), (-2, 1, "#F2C230", "taxi"), (11, 0, "#E8E4DA")])


def mazar(kit, x, y, marble, shade, copper):
    e = kit.empty("MazarEQuaid", (x, y, 0))
    for i, (half, h) in enumerate([(13.0, 0.8), (11.6, 0.8), (10.4, 0.8)]):
        kit.box("platform", (0, 0, i * 0.8), (2 * half, 2 * half, h), marble, e, base=True)
    z = 2.4
    W = 75 * S * 0.62
    H = 25 * S * 0.9
    kit.box("cube", (0, 0, z), (W, W, H), marble, e, base=True)
    for f in range(4):
        face = kit.empty("face", (0, 0, z), (0, 0, f * math.pi / 2), e)
        # recessed frame, then the tall Moorish arch, then the copper grille in front of it
        kit.box("arch_frame", (0, -W / 2 + 0.02, 0), (W * 0.7, 0.08, H * 0.98), shade, face, base=True)
        kit.opening("great_arch", (0, -W / 2 + 0.2, 0), W * 0.62, H * 0.92, 0.3, kit.mat("mazar_shadow", "#5E6660", 0.8),
                    face)
        kit.opening("grille", (0, -W / 2 - 0.1, 0.0), W * 0.5, H * 0.8, 0.08, copper, face)
        for k in range(-3, 4):  # vertical mullions of the grille
            kit.box("mullion", (k * W * 0.07, -W / 2 - 0.2, 0), (0.08, 0.06, H * 0.78 - abs(k) * 0.5), shade, face, base=True)
    kit.box("cornice", (0, 0, z + H), (W + 0.4, W + 0.4, 0.4), shade, e, base=True)
    # the dome: shoulders sweeping up from the cube's corners
    zd = z + H + 0.4
    kit.prism("shoulder", [(-W / 2, -W / 2), (W / 2, -W / 2), (W / 2, W / 2), (-W / 2, W / 2)], 2.2, marble, z=zd,
              parent=e, top_scale=0.72)
    r = W * 0.36
    prof = [(r, zd + 2.2), (r * 1.02, zd + 3.4), (r * 0.94, zd + 5.0), (r * 0.72, zd + 6.6), (r * 0.42, zd + 7.8),
            (r * 0.14, zd + 8.4), (0, zd + 8.5)]
    kit.lathe("dome", prof, marble, 32, (0, 0, 0), e)
    kit.cyl("finial", (0, 0, zd + 9.2), 0.08, 1.4, kit.M.gold, 6, e)
