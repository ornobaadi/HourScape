"""Copenhagen: Nyhavn, the 17th-century canal lined with brightly painted
townhouses and old wooden ships.

Checked against a Wikipedia photo (5 Dec 2026), shapes and colours only:
a straight canal running away from the viewer, cobbled quays on both
sides, rows of narrow three- to five-storey houses in yellow, orange,
red, blue, ochre and cream with steep red-tile or slate roofs, many with
gables; wooden sailing ships with tall masts moored along the quays; a
low bridge across the canal's mouth. 1 unit = 1.2 m."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "copenhagen",
    "national_of": "DK",
    "title": "Nyhavn",
    "places": ["copenhagen-dk"],
    "lat": 55.6799, "lon": 12.5910, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 88,
    "target": (2.5, 0, 8),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    kit.set_walls(["#E8B83A", "#D9682E", "#B8352B", "#3F6FA0", "#E7DCC6", "#7FA36A", "#D99A3A", "#C24F3C"])
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    canal = kit.mat("nyhavn_water", "#3E6A7C", 0.1)
    kit.box("canal", (0, 4.0, -0.4), (11.0, 44.0, 0.5), canal, base=True)
    cobble = kit.mat("nyhavn_cobbles", "#9A938A", 0.95)
    for sx in (-1, 1):
        kit.box("quay", (sx * 9.0, 4.0, 0), (7.0, 44.0, 0.25), cobble, base=True)
        kit.box("quay_edge", (sx * 5.6, 4.0, 0), (0.4, 44.0, 0.3), M.stone, base=True)
    kit.box("bridge", (0, -16.0, 0), (12.0, 3.0, 0.5), M.stone, base=True)
    for sx in (-1, 1):
        kit.box("bridge_rail", (0, -16.0 + sx * 1.4, 0.5), (12.0, 0.15, 0.8), M.iron, base=True)

    rng = kit.rnd
    roofs = [M.terracotta, M.roof, kit.mat("nyhavn_tile_dark", "#8E3B2C", 0.8)]
    for sx in (-1, 1):
        y = -14.0
        while y < 24.0:
            w = rng.uniform(3.4, 4.8)
            h = rng.uniform(8.5, 13.5)
            kit.roofed(sx * 15.5, y + w / 2, w - 0.15, 6.0, h, "gable", roof_h=rng.uniform(2.6, 3.6),
                       roof_mat=rng.choice(roofs), rot_z=math.pi / 2)
            # a dormer or a stepped street gable on some houses
            if rng.random() < 0.35:
                kit.box("dormer", (sx * 13.2, y + w / 2, h + 0.4), (1.2, 1.4, 1.4), rng.choice(M.buildings), base=True)
            y += w
    for sx in (-1, 1):  # cafe umbrellas and benches along the sunny quay
        for k in range(5):
            kit.cyl("umbrella", (sx * 10.5, -10.0 + k * 6.0, 2.3), 1.1, 0.3, kit.mat("umbrella", "#F2EFE6"), 10,
                    r2=0.1)
            kit.cyl("umbrella_pole", (sx * 10.5, -10.0 + k * 6.0, 1.1), 0.05, 2.2, M.pole, 6)

    for x, y, colour in [(-3.0, -6.0, "#2F3A2E"), (3.0, 2.0, "#6B2C25"), (-3.0, 10.0, "#1F3550"), (3.0, 18.0, "#5C4A32")]:
        ship(kit, x, y, colour, rnd)
    lamps(kit, ((-6, -16.5), (6, -16.5)))
    traffic(kit, [(-14, 0, "#E8E4DA"), (14, 1, "#F2C230", "bus")])


def ship(kit, x, y, colour, rnd):
    """Old wooden sailing ship moored along the quay, bow towards the canal mouth."""
    L = rnd.uniform(9.0, 11.0)
    b = kit.boat(x, y, -math.pi / 2, L, colour, cabin=False)
    wood = kit.mat("ship_deck", "#8A6A48", 0.8)
    kit.box("deck_house", (-L * 0.2, 0, 0.7), (L * 0.25, L * 0.18, 0.8), wood, b, base=True)
    sail = kit.mat("furled_sail", "#EDE6D6", 0.9)
    for mx, mh in ((L * 0.15, 11.0), (-L * 0.15, 9.0)):
        kit.cyl("mast", (mx, 0, 0.7 + mh / 2), 0.12, mh, wood, 6, b)
        kit.beam("boom", (mx, 0, 2.2), (mx - L * 0.3, 0, 2.0), 0.12, wood, b)
        kit.beam("sail", (mx, 0, 2.45), (mx - L * 0.28, 0, 2.3), 0.3, sail, b)
        kit.beam("gaff", (mx, 0, mh * 0.75), (mx - L * 0.2, 0, mh * 0.75 - 1.0), 0.1, wood, b)
    kit.beam("bowsprit", (L * 0.45, 0, 0.8), (L * 0.75, 0, 1.4), 0.12, wood, b)
