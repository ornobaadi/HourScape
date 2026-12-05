"""Jakarta: Monas (the National Monument) in Merdeka Square, tropical
trees, a TransJakarta bus and bajaj.

Proportions from memory of published figures, not verified this session:
~132 m obelisk of Italian marble rising from a "cawan" (cup) platform
~17 m high on a square base, topped by a bronze flame covered in gold
leaf. Scale: 1 unit = 3.0 m (column ~44 units).
Rights note: architect Frederich Silaban (d. 1984); see PROVENANCE.md."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "jakarta",
    "national_of": "ID",
    "title": "Monas",
    "places": ["jakarta-id"],
    "lat": -6.1754,
    "lon": 106.8272,
    "tz_hours": 7,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 22),
}

S = 1 / 3.0


def build(kit):
    M, rnd = kit.M, kit.rnd
    marble = kit.mat("monas_marble", "#EDEAE2", 0.55)
    gold = kit.mat("monas_flame", "#E3B13A", 0.25, "#FFD27A", 2.5, night=True)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("merdeka_lawn", (0, 2, 0), (52, 40, 0.08), M.grass, base=True)
    for a in (0, math.pi / 2):
        kit.box("path", (2, 3, 0.08), (46, 3.0, 0.04), M.plaza, base=True, rot=(0, 0, a))
    monas(kit, 2.0, 3.0, marble, gold)
    wash(kit, (2.0, 3.0, 0.0), 44.0, 9.0, energy=0.9)
    for _ in range(28):
        x, y = rnd.uniform(-24, 24), rnd.uniform(-16, 24)
        if abs(x - 2) < 10 and abs(y - 3) < 10:
            continue
        (kit.palm if rnd.random() < 0.4 else kit.tree)(x, y, rnd.uniform(0.9, 1.2))
    lamps(kit, ((-6, -16.5), (10, -16.5), (-6, 12), (10, 12)))
    for k in range(4):
        a = math.radians(45 + 90 * k)
        kit.floodlight((2 + math.cos(a) * 10, 3 + math.sin(a) * 10, 0.5), (2, 3, 30), energy=9000, cone_deg=25)
    traffic(kit, [(-14, 0, "#2E62B5", "bus"), (-2, 1, "#2E8B45", "taxi", {"roof": "#2E8B45"}), (12, 0, "#E8E4DA")])


def monas(kit, x, y, marble, gold):
    e = kit.empty("Monas", (x, y, 0))
    kit.box("base", (0, 0, 0), (19, 19, 1.4), marble, e, base=True)
    kit.box("base_step", (0, 0, 1.4), (17, 17, 0.6), marble, e, base=True)
    # the cup (cawan): a wide shallow bowl on legs
    z = 2.0
    kit.prism("cup_stem", [(-3, -3), (3, -3), (3, 3), (-3, 3)], 3.0, marble, z=z, parent=e, top_scale=1.0)
    kit.prism("cup", [(-3.2, -3.2), (3.2, -3.2), (3.2, 3.2), (-3.2, 3.2)], 2.4, marble, z=z + 3.0, parent=e,
              top_scale=2.6)
    kit.box("cup_rim", (0, 0, z + 5.4), (17, 17, 0.5), marble, e, base=True)
    # the obelisk: tapering square shaft
    zs = z + 5.9
    h = 100 * S * 1.0
    kit.prism("shaft", [(-2.2, -2.2), (2.2, -2.2), (2.2, 2.2), (-2.2, 2.2)], h, marble, z=zs, parent=e, top_scale=0.5)
    kit.box("observation", (0, 0, zs + h), (3.0, 3.0, 1.2), marble, e, base=True)
    kit.box("observation_glass", (0, 0, zs + h + 0.2), (3.05, 3.05, 0.7), kit.M.window_glow, e, base=True)
    # the golden flame
    zf = zs + h + 1.2
    kit.cyl("flame_base", (0, 0, zf + 0.4), 0.9, 0.8, gold, 12, e, r2=1.2)
    prof = [(1.1, zf + 0.8), (1.5, zf + 2.0), (1.4, zf + 3.4), (0.9, zf + 4.6), (0.4, zf + 5.6), (0, zf + 6.2)]
    kit.lathe("flame", prof, gold, 10, (0, 0, 0), e)
    for k in range(5):
        a = 2 * math.pi * k / 5
        kit.beam("flame_tongue", (math.cos(a) * 1.0, math.sin(a) * 1.0, zf + 2.0),
                 (math.cos(a + 0.5) * 0.5, math.sin(a + 0.5) * 0.5, zf + 5.0), 0.5, gold, e)
