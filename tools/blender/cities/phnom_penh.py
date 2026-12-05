"""Phnom Penh: the Independence Monument (1958, Vann Molyvann).

Checked against Wikipedia (Independence Monument, Phnom Penh; 5 Dec 2026),
shapes and colours only: a 37 m lotus-shaped stupa in pinkish-red
sandstone in the Angkorian manner, five tiers on a stepped square base,
each tier edged with rearing naga (five-headed serpent) finials, the top
closing to a point; it stands in a roundabout at the head of a long park
of lawns and fountains. 1 unit = 1.2 m."""
from cities._common import lamps, traffic, wash

CITY = {
    "id": "phnom_penh",
    "national_of": "KH",
    "title": "Independence Monument",
    "places": ["phnom-penh-kh"],
    "lat": 11.5564, "lon": 104.9282, "tz_hours": 7,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.0, 0, 13),
}


def build(kit):
    M = kit.M
    stone = kit.mat("vimean_sandstone", "#C47A5E", 0.8)
    dark = kit.mat("vimean_shade", "#A9634B", 0.85)
    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.cyl("roundabout_road", (0, 0, 0.04), 15.5, 0.08, M.road, 40)
    kit.cyl("roundabout", (0, 0, 0.1), 11.5, 0.14, M.grass, 40)
    kit.box("park", (0, 16.0, 0.08), (12.0, 14.0, 0.1), M.grass, base=True)
    for y in (12.0, 17.0, 21.0):
        kit.cyl("fountain", (0, y, 0.3), 1.6, 0.4, kit.mat("fountain", "#5FA8C8", 0.1), 16)

    # the stepped base
    z = 0.24
    for w, h in ((15.0, 0.8), (12.5, 0.8), (10.0, 1.6)):
        kit.box("base_step", (0, 0, z), (w, w, h), stone, base=True)
        z += h
    # five tiers, each a square drum ringed with naga finials, closing in
    w = 8.0
    for i in range(5):
        h = 3.0 - i * 0.3
        kit.box("tier", (0, 0, z), (w, w, h), stone, base=True)
        kit.box("tier_band", (0, 0, z + h * 0.45), (w + 0.2, w + 0.2, 0.3), dark, base=True)
        n = 5 - i // 2
        for k in range(n):
            t = -w / 2 + w * (k + 0.5) / n
            for px, py in ((t, -w / 2), (t, w / 2), (-w / 2, t), (w / 2, t)):
                kit.cyl("naga", (px, py, z + h + 0.9), 0.45 - i * 0.04, 1.8 - i * 0.15, stone, 6, r2=0.08)
        z += h
        w -= 1.4
    kit.lathe("lotus_crown", [(1.8, 0.0), (1.9, 0.8), (1.3, 2.4), (0.6, 3.6), (0.0, 4.6)], stone, 12, loc=(0, 0, z))
    kit.cyl("crown_spike", (0, 0, z + 5.2), 0.08, 1.4, M.gold, 6)
    wash(kit, (0, 0, 0.2), 30.0, 10.0, energy=0.4)

    kit.building_row(-25, -13, 15.0, 6, (4, 9))
    kit.building_row(13, 25, 15.0, 6, (4, 9))
    for x, y in [(-15, -12), (-9, -14), (9, -14), (15, -12), (-19, 4), (19, 4), (-4, 11), (4, 11)]:
        kit.palm(x, y, 0.8)
    lamps(kit, ((-6, -16.5), (6, -16.5), (-12, 8), (12, 8)))
    traffic(kit, [(-14, 0, "#F2F0EA"), (2, 1, "#2F7A5B", "van"), (15, 0, "#D4A637", "taxi", {"roof": "#F2F0EA"})])
