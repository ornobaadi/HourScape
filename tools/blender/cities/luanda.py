"""Luanda: the Mausoleum of António Agostinho Neto (begun 1982, opened 2012).

Checked against Wikipedia (Mausoleum of António Agostinho Neto; 5 Dec
2026), shapes and colours only: a 120 m pale concrete tower, often likened
to a rocket or a spaceship, rising from a wide low podium: a tapering
shaft with fins down its sides closing to a sharp point; a broad
ceremonial plaza with fountains in front, palms round it. 1 unit = 3 m."""
import math

from cities._common import lamps, traffic, wash

CITY = {
    "id": "luanda",
    "national_of": "AO",
    "title": "Agostinho Neto Memorial",
    "places": ["luanda-ao"],
    "lat": -8.8270, "lon": 13.2190, "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 104,
    "target": (2.5, 0, 19),
}


def build(kit):
    M = kit.M
    concrete = kit.mat("neto_concrete", "#E6E1D6", 0.75)
    fin = kit.mat("neto_fin", "#D2CBBD", 0.8)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("plaza", (0, -4, 0), (40, 26, 0.08), M.plaza, base=True)
    for x in (-7, 7):
        kit.box("fountain", (x, -11.0, 0.08), (5.0, 7.0, 0.3), kit.mat("fountain", "#5FA8C8", 0.1), base=True)
    # the podium
    kit.cyl("podium", (0, 4.0, 1.0), 11.0, 2.0, concrete, 8)
    kit.cyl("podium_top", (0, 4.0, 2.4), 8.0, 0.8, concrete, 8)
    for i in range(5):
        kit.box("stairs", (0, -7.6 + i * 0.5, i * 0.4), (8.0, 0.55, 0.4), M.stone, base=True)
    # the shaft: a lathe-turned spire, then four fins down its sides
    kit.lathe("neto_tower", [(4.2, 0.0), (3.6, 10.0), (3.0, 22.0), (2.5, 30.0), (1.4, 36.0), (0.0, 41.0)],
              concrete, 8, loc=(0, 4.0, 2.8))
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        c, s = math.cos(a), math.sin(a)
        kit.beam("neto_fin", (6.4 * c, 4.0 + 6.4 * s, 2.8), (3.4 * c, 4.0 + 3.4 * s, 26.0), 0.8, fin)
    kit.box("neto_band", (0, 4.0, 18.0), (5.6, 5.6, 0.5), fin, base=True)
    for z in (6.0, 12.0, 24.0):
        kit.box("neto_slit", (0, 4.0 - 3.3 + z * 0.015, z), (0.5, 0.3, 3.0), M.window_glow, base=True)
    wash(kit, (0, 4.0, 2.8), 42.0, 10.0, energy=0.4)

    kit.building_row(-25, -14, 15.0, 6, (6, 14))
    kit.building_row(14, 25, 15.0, 6, (6, 14))
    for x, y in [(-18, -14), (-12, -15), (12, -15), (18, -14), (-20, -4), (20, -4), (-20, 6), (20, 6)]:
        kit.palm(x, y, 0.85)
    lamps(kit, ((-5, -16.5), (5, -16.5), (-14, -8), (14, -8)))
    traffic(kit, [(-14, 0, "#3A6EA5", "taxi", {"roof": "#F2F0EA"}), (2, 1, "#F2F0EA"), (15, 0, "#C93A2F", "bus")])
