"""Reykjavik: Hallgrímskirkja above colourful corrugated-iron houses.

Proportions (from memory of published figures, not verified this session): 74.5 m concrete Lutheran church; the tower is
flanked by stepped wings that echo basalt columns, rising symmetrically
to the central spire; the long nave and choir run behind. Leifur Eiríksson
statue on the square in front. Scale: 1 unit = 1.9 m (~39 units)."""
import math

CITY = {
    "id": "reykjavik",
    "national_of": "IS",
    "title": "Hallgrímskirkja",
    "places": ["reykjavik-is"],
    "lat": 64.1417,
    "lon": -21.9266,
    "tz_hours": 0,
    "north_deg": 0.0,
    "ortho_scale": 98,
    "target": (2.5, 0, 20),
}

S = 1 / 1.9
HOUSES = ["#C83A32", "#2E62B5", "#F2C230", "#2F8C5A", "#EFE9DE", "#7A4A8C", "#E07B39", "#5AA3C8"]


def build(kit):
    M, rnd = kit.M, kit.rnd
    concrete = kit.mat("hallgrims_concrete", "#E4E2DC", 0.85)
    shade = kit.mat("hallgrims_shade", "#CFCCC4", 0.85)
    copper = kit.mat("hallgrims_roof", "#5E6E6A", 0.6)
    kit.set_walls(HOUSES)

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("square", (0, -9, 0), (24, 14, 0.07), M.plaza, base=True)

    church(kit, 0, 2.0, concrete, shade, copper)
    # Leifur Eiríksson statue on its plinth
    kit.box("leif_plinth", (0, -11.5, 0), (2.2, 2.2, 3.6), kit.mat("granite_red", "#9C6A5A", 0.8), base=True)
    kit.cyl("leif", (0, -11.5, 4.6), 0.4, 2.0, kit.mat("leif_bronze", "#4E6B5E", 0.6), 8, r2=0.3)

    # colourful houses with corrugated pitched roofs
    roofs = [kit.mat("roof_red", "#B5372E", 0.6), kit.mat("roof_grey", "#5E6572", 0.6), kit.mat("roof_green", "#3E7D5A", 0.6)]
    for side in (-1, 1):
        y = -15.0
        while y < 20:
            d = min(rnd.uniform(4.0, 5.5), 21 - y)
            x = side * rnd.uniform(18.5, 21.5)
            kit.roofed(x, y + d / 2, 6.0, d - 0.6, rnd.uniform(4.5, 7.0), "gable", roof_h=2.0,
                       roof_mat=rnd.choice(roofs), rot_z=math.pi / 2)
            y += d
    for x in (-9.5, 9.5):
        kit.roofed(x, 19.5, 6.5, 5, rnd.uniform(5, 7), "gable", roof_h=2.0, roof_mat=rnd.choice(roofs))
    for p in [(-10, -16), (10, -16), (-8, -4), (8, -4)]:
        kit.lamp(*p)
    for sx in (-1, 1):
        kit.floodlight((sx * 7, -14, 0.6), (0, 0, 22), energy=13000, cone_deg=40)
    for x in (-15, -9):
        kit.conifer(x, -15.8, 0.7)
    kit.vehicle(-10, -21.2, 0, "#F2C230", "bus")
    kit.vehicle(9, -23.8, math.pi, "#3B4A5E", "car")


def church(kit, x, y, concrete, shade, copper):
    e = kit.empty("Hallgrimskirkja", (x, y, 0))
    # nave and choir behind the tower
    kit.box("nave", (0, 9.0, 0), (9.0, 16.0, 9.0), concrete, e, base=True)
    kit.gable("nave_roof", (0, 9.0, 9.0), 16.4, 9.4, 6.0, copper, e, rot=(0, 0, math.pi / 2))
    kit.lathe("apse", [(4.5, 0), (4.5, 9.0), (3.0, 12.5), (0, 13.5)], copper, 12, (0, 17.0, 0), e)
    # the tower: a tall pointed shaft with a belfry and clock near the top
    tw = 4.2
    H = 74.5 * S
    kit.box("tower", (0, 0, 0), (tw, tw, H - 9.0), concrete, e, base=True)
    kit.box("belfry_slots", (0, -tw / 2 - 0.03, H - 14.0), (tw * 0.7, 0.1, 2.6), kit.M.dark, e, base=True)
    kit.box("belfry_slots", (tw / 2 + 0.03, 0, H - 14.0), (0.1, tw * 0.7, 2.6), kit.M.dark, e, base=True)
    clock = kit.mat("hallgrims_clock", "#F4F1EA", 0.4, "#FFE7B0", 2.0, night=True)
    kit.cyl("clock", (0, -tw / 2 - 0.08, H - 17.0), 1.1, 0.12, clock, 20, e, rot=(math.pi / 2, 0, 0))
    kit.cyl("clock_side", (tw / 2 + 0.08, 0, H - 17.0), 1.1, 0.12, clock, 20, e, rot=(0, math.pi / 2, 0))
    kit.prism("spire", [(-tw / 2, -tw / 2), (tw / 2, -tw / 2), (tw / 2, tw / 2), (-tw / 2, tw / 2)], 9.0, concrete,
              z=H - 9.0, parent=e, top_scale=0.12)
    kit.cyl("cross", (0, 0, H + 0.8), 0.08, 1.6, shade, 6, e)
    kit.box("cross_bar", (0, 0, H + 1.0), (0.8, 0.12, 0.12), shade, e, base=True)
    # stepped "basalt column" wings: rows of fins rising towards the tower
    for sx in (-1, 1):
        for k in range(9):
            fx = sx * (tw / 2 + 0.55 + k * 0.95)
            h = (H - 12.0) * (1 - k / 9.5) ** 1.35 + 3.0
            kit.box("column", (fx, -0.3, 0), (0.9, 3.4, h), concrete if k % 2 == 0 else shade, e, base=True)
            kit.box("column_back", (fx, 1.6, 0), (0.9, 1.6, h * 0.75), shade, e, base=True)
    kit.box("entrance", (0, -tw / 2 - 0.06, 0), (1.8, 0.1, 3.2), kit.M.window_glow, e, base=True)
