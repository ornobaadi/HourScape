"""Santo Domingo: the Alcázar de Colón (1510–1514).

Checked against Wikipedia (Alcázar de Colón; 5 Dec 2026), shapes and
colours only: the palace of Diego Columbus, the oldest viceregal
residence in the Americas, built of pale golden coral stone; a long
two-storey front whose middle is an open loggia of five round arches on
each floor, solid wings at either end; it faces the broad Plaza de
España, the Ozama river behind. 1 unit = 1.2 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "santo_domingo",
    "national_of": "DO",
    "title": "Alcázar de Colón",
    "places": ["santo-domingo-do"],
    "lat": 18.4772, "lon": -69.8835, "tz_hours": -4,
    "north_deg": 0.0,
    "ortho_scale": 92,
    "target": (2.0, 0, 8),
}


def build(kit):
    M = kit.M
    coral = kit.mat("coral_stone", "#D9C29A", 0.9)
    shade = kit.mat("coral_shade", "#C4AA80", 0.9)
    roof = kit.mat("alcazar_roof", "#B4593A", 0.75)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plaza_espana", (0, -7.0, 0), (46, 18, 0.1), kit.mat("plaza_stone", "#E2D6C0", 0.85), base=True)
    kit.box("ozama", (0, 20.0, 0.05), (52, 12, 0.06), kit.mat("ozama", "#4E8A8F", 0.12), base=True)
    y = 6.0
    # the solid wings at either end
    for sx in (-1, 1):
        kit.box("alcazar_wing", (sx * 11.0, y, 0), (10, 10, 11.0), coral, base=True)
        kit.box("wing_parapet", (sx * 11.0, y, 11.0), (10.4, 10.4, 0.8), shade, base=True)
        for z in (1.6, 6.6):
            for dx in (-2.4, 2.4):
                kit.box("wing_window", (sx * 11.0 + dx, y - 5.06, z), (1.2, 0.15, 2.4), M.window_glow, base=True)
    # the loggia: two storeys of five round arches
    kit.box("loggia_back", (0, y + 2.0, 0), (12, 6, 10.4), shade, base=True)
    kit.box("loggia_floor", (0, y - 2.2, 5.0), (12, 2.6, 0.5), coral, base=True)
    kit.box("loggia_roof", (0, y - 1.0, 10.4), (12.2, 8.2, 0.6), coral, base=True)
    for z, hgt in ((0.0, 5.0), (5.5, 4.9)):
        for i in range(6):
            kit.box("loggia_pier", (-6.0 + i * 2.4, y - 3.3, z), (0.6, 0.6, hgt), coral, base=True)
        kit.box("loggia_band", (0, y - 3.3, z + hgt - 0.8), (12.2, 0.6, 0.8), coral, base=True)
        for i in range(5):
            kit.opening("loggia_arch", (-4.8 + i * 2.4, y - 3.65, z), 1.8, hgt - 0.9, 0.12, M.window_glow,
                        pointed=False)
    wash(kit, (0, y, 0), 34.0, 12.0, energy=0.35)
    for x in (-22, -18, 18, 22):
        kit.palm(x, -12.0, 0.85)
    for x in (-22, 22):
        kit.palm(x, 2.0, 0.85)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-12, -4), (12, -4)))
    traffic(kit, [(-14, 0, "#E5B53A", "taxi", {"roof": "#E5B53A"}), (2, 1, "#3FB6C8"), (15, 0, "#C8302B", "bus")])
