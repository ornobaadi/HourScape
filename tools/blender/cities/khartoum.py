"""Khartoum: the meeting of the Niles and the Corinthia Hotel.

Checked against Wikipedia (Corinthia Hotel Khartoum, Al-Mogran; 5 Dec
2026), shapes and colours only: an 18-storey hotel (2008) shaped like a
tall rounded sail or egg, its whole face blue-green glass in a fine
grid, on the point where the Blue Nile and the White Nile meet (Al-Mogran);
palm-lined corniche, the two rivers' different colours side by side.
1 unit = 2 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "khartoum",
    "national_of": "SD",
    "title": "Corinthia Hotel",
    "places": ["khartoum-sd"],
    "lat": 15.6106, "lon": 32.5271, "tz_hours": 2,
    "north_deg": 0.0,
    "ortho_scale": 100,
    "target": (2.0, 0, 15),
}


def build(kit):
    M = kit.M
    glass = kit.mat("corinthia_glass", "#4E8FA0", 0.2)
    frame = kit.mat("corinthia_frame", "#DADFE2", 0.5)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("blue_nile", (13.0, 10.0, 0.05), (26, 32, 0.06), kit.mat("blue_nile", "#3C78A8", 0.12), base=True)
    kit.box("white_nile", (-13.0, 14.0, 0.06), (26, 24, 0.06), kit.mat("white_nile", "#8DA6A0", 0.15), base=True)
    kit.prism("mogran_point", [(-26, -16), (26, -16), (26, -6), (6, -2), (0, 4), (-6, -1), (-26, 2)], 0.5,
              kit.mat("corniche", "#D9CBA8", 0.9))
    kit.box("forecourt", (0, -9.0, 0.5), (24, 10, 0.06), M.plaza, base=True)
    # the hotel: a tall rounded sail, glass in a fine grid, a white rim
    hx, hy = 0.0, -4.0
    kit.box("podium", (hx, hy, 0.5), (16, 8, 2.4), frame, base=True)
    prof = [(7.0, 0.0), (7.4, 6.0), (7.0, 14.0), (5.6, 22.0), (3.4, 28.0), (0.0, 31.0)]
    kit.lathe("corinthia", prof, glass, 24, loc=(hx, hy, 2.9), sy=0.42)
    for k in range(1, 18):
        z = 2.9 + k * 1.65
        h = k * 1.65
        r = 0.0
        for (r0, z0), (r1, z1) in zip(prof, prof[1:]):
            if z0 <= h <= z1:
                r = r0 + (r1 - r0) * (h - z0) / (z1 - z0)
        if r > 0.5:
            ring = kit.cyl("floor_line", (hx, hy, z), r + 0.05, 0.12, frame, 24)
            ring.scale = (1.0, 0.42, 1.0)
    kit.cyl("corinthia_spike", (hx, hy, 2.9 + 31.0 + 1.0), 0.12, 2.0, frame, 6)
    wash(kit, (hx, hy, 2.9), 34.0, 14.0, energy=0.4)
    for x in range(-22, 23, 4):
        if abs(x) > 9:
            kit.palm(x, -15.0, 0.85)
    for x, y in [(-20, -6), (-14, -4), (14, -6), (20, -8)]:
        kit.palm(x, y, 0.85)
    lamps(kit, ((-8, -16.5), (8, -16.5), (-16, -16.5), (16, -16.5)))
    traffic(kit, [(-14, 0, "#F2F0EA"), (2, 1, "#E5B53A", "taxi", {"roof": "#E5B53A"}), (15, 0, "#2B5D8C", "bus")])
