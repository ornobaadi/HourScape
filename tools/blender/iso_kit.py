"""
iso_kit — shared toolkit for building and rendering isometric city scenes.

A city file (tools/blender/cities/<id>.py) only describes its landmark and
surroundings using these helpers; lighting, sky, camera, materials and
rendering are identical for every city, which is what keeps the art
consistent across hundreds of cities.

Keep LOOK_KEYS and solar_position in sync with lib/engine/scene_look.dart and
lib/core/solar/solar.dart.
"""
import math
import random
from datetime import datetime, timedelta, timezone

import bpy  # must come before bmesh when running as the pip `bpy` module
import bmesh  # noqa: E402
from mathutils import Vector

# ---------------------------------------------------------------- constants
MIN_LIGHT_ELEV = 12.0      # artistic floor for the sun's height (degrees)
CAMERA_DIR = Vector((0.62, -1.0, 0.78))  # same view angle for every city
ASSET_KEYS = {             # name: (sun elevation, sun azimuth) for app layers
    "dawn": (5.0, 110.0),
    "day": (50.0, 165.0),
    "dusk": (5.0, 250.0),
    "night": (-25.0, 250.0),
}


# ------------------------------------------------------------------ colour
def hx(h):
    """sRGB hex -> linear RGB tuple (what Blender's colour inputs expect)."""
    h = h.lstrip("#")
    return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))


# elevation: sky_top, sky_bottom, ambient, ambient strength, sun colour, sun strength, night
LOOK_KEYS = [
    (-18, "#0B1030", "#1C2550", "#26305E", 0.55, "#FFFFFF", 0.0, 1.0),
    (-6,  "#1A2456", "#6A5A86", "#4A4C7A", 0.65, "#FFFFFF", 0.0, 1.0),
    (-1,  "#3F4E8C", "#F0A27A", "#8A7A90", 0.75, "#FF8A50", 0.4, 0.6),
    (4,   "#7090C8", "#FFC290", "#B8A8A8", 0.60, "#FFB070", 3.6, 0.12),
    (14,  "#6FA0E0", "#E8EEF2", "#B8C4D8", 0.70, "#FFE8CC", 3.8, 0.0),
    (40,  "#5C9CEB", "#CFE4F8", "#BCCCE4", 0.75, "#FFF6EA", 4.0, 0.0),
]


def look_for(el, morning=False):
    keys = [(k[0], hx(k[1]), hx(k[2]), hx(k[3]), k[4], hx(k[5]), k[6], k[7]) for k in LOOK_KEYS]
    if el <= keys[0][0]:
        out = list(keys[0][1:])
    elif el >= keys[-1][0]:
        out = list(keys[-1][1:])
    else:
        for a, b in zip(keys, keys[1:]):
            if a[0] <= el <= b[0]:
                t = (el - a[0]) / (b[0] - a[0])
                out = [tuple(x + (y - x) * t for x, y in zip(va, vb)) if isinstance(va, tuple)
                       else va + (vb - va) * t for va, vb in zip(a[1:], b[1:])]
                break
    if morning and -8 < el < 15:  # mornings: cooler, pinker than evenings
        k = 0.45 * max(0.0, 1 - abs(el - 3) / 14)
        mix = lambda c, h: tuple(x + (y - x) * k for x, y in zip(c, hx(h)))
        out[0], out[1], out[4] = mix(out[0], "#8A9AD8"), mix(out[1], "#F6B3B8"), mix(out[4], "#FFD2B0")
    return out


# -------------------------------------------------------------------- sun
def solar_position(dt_utc, lat, lon):
    """(elevation°, azimuth° from north clockwise). NOAA-style approximation."""
    jd = dt_utc.timestamp() / 86400.0 + 2440587.5
    n = jd - 2451545.0
    L = (280.460 + 0.9856474 * n) % 360
    g = math.radians((357.528 + 0.9856003 * n) % 360)
    lam = math.radians(L + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g))
    eps = math.radians(23.439 - 0.0000004 * n)
    ra = math.atan2(math.cos(eps) * math.sin(lam), math.cos(lam))
    dec = math.asin(math.sin(eps) * math.sin(lam))
    gmst = (18.697374558 + 24.06570982441908 * n) % 24
    ha = math.radians(gmst * 15 + lon) - ra
    la = math.radians(lat)
    el = math.asin(math.sin(la) * math.sin(dec) + math.cos(la) * math.cos(dec) * math.cos(ha))
    az = math.atan2(-math.sin(ha) * math.cos(dec),
                    math.sin(dec) * math.cos(la) - math.cos(dec) * math.sin(la) * math.cos(ha))
    return math.degrees(el), math.degrees(az) % 360


def sun_events(day, lat, lon, tz_hours):
    tz = timezone(timedelta(hours=tz_hours))
    start = datetime(day.year, day.month, day.day, tzinfo=tz)
    mins = [start + timedelta(minutes=m) for m in range(24 * 60)]
    els = [solar_position(t.astimezone(timezone.utc), lat, lon)[0] for t in mins]
    up = [i for i, e in enumerate(els) if e >= -0.833]
    noon = max(range(len(els)), key=lambda i: els[i])
    return mins[up[0]], mins[noon], mins[up[-1]]


# -------------------------------------------------------------------- kit
class Kit:
    """One scene. City files call the builder methods; render_city.py drives the rest."""

    def __init__(self, seed=7):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        self.scene = bpy.context.scene
        self.coll = self.scene.collection
        random.seed(seed)
        self.rnd = random
        self.night_emitters, self.night_values, self.night_lights = [], [], []
        self._mat_cache = {}
        M = self.M = type("Palette", (), {})()
        M.marble = self.mat("marble", "#F2EFE8", 0.6)
        M.iron = self.mat("iron", "#1E2024", 0.5)
        M.red = self.mat("red", "#C4161C", 0.7)
        M.stone = self.mat("stone", "#E2DCD0")
        M.plaza = self.mat("plaza", "#CFC3AE")
        M.grass = self.mat("grass", "#6FA857")
        M.dirt = self.mat("dirt", "#8A5A3C")
        M.road = self.mat("road", "#4A4C55")
        M.line = self.mat("line", "#F4F1E6")
        M.water = self.mat("water", "#4F8FC0", 0.15)
        M.trunk = self.mat("trunk", "#6B4A32")
        M.leaves = [self.mat(f"leaf{i}", c) for i, c in enumerate(["#3F8A4A", "#4E9A50", "#2F7A45", "#5BA65A"])]
        M.tank = self.mat("tank", "#1A1A1E", 0.4)
        M.tire = self.mat("tire", "#202020")
        M.dark = self.mat("dark", "#2A2A30")
        M.pole = self.mat("pole", "#3A3D44", 0.5)
        M.bulb = self.mat("bulb", "#FFF2D0", 0.3, "#FFD08A", 12.0, night=True)
        M.buildings = [self.building_mat(f"bldg{i}", c) for i, c in enumerate(
            ["#EFE9DE", "#E8D7B8", "#EBC0B5", "#A9D3CC", "#F1DFA0", "#C9D3E0", "#E5E1D6", "#D9B79A"])]

    # ------------------------------------------------------------ materials
    @staticmethod
    def _new_mat(name):
        m = bpy.data.materials.new(name)
        if bpy.app.version < (5, 0, 0):
            m.use_nodes = True
        return m

    def mat(self, name, hexcol, rough=0.85, emit_hex=None, emit_strength=0.0, night=False):
        """Flat colour. night=True makes the emission scale with darkness."""
        key = (name, hexcol)
        if key in self._mat_cache:
            return self._mat_cache[key]
        m = self._new_mat(name)
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = (*hx(hexcol), 1)
        b.inputs["Roughness"].default_value = rough
        b.inputs["Specular IOR Level"].default_value = 0.15
        if emit_hex:
            b.inputs["Emission Color"].default_value = (*hx(emit_hex), 1)
            b.inputs["Emission Strength"].default_value = emit_strength
            if night:
                self.night_emitters.append((b, emit_strength))
        self._mat_cache[key] = m
        return m

    def building_mat(self, name, wall_hex, pitch=1.7, floor=3.0):
        """Wall + procedural windows (object space, metres) that light up at night."""
        m = self._new_mat(name)
        N, Lk = m.node_tree.nodes, m.node_tree.links
        bsdf = N["Principled BSDF"]
        bsdf.inputs["Roughness"].default_value = 0.9
        bsdf.inputs["Specular IOR Level"].default_value = 0.1

        def M(op, a, b=None):
            n = N.new("ShaderNodeMath")
            n.operation = op
            for i, v in enumerate((a, b)):
                if v is None:
                    continue
                if isinstance(v, (int, float)):
                    n.inputs[i].default_value = v
                else:
                    Lk.new(v, n.inputs[i])
            return n.outputs[0]

        tc, sep = N.new("ShaderNodeTexCoord"), N.new("ShaderNodeSeparateXYZ")
        Lk.new(tc.outputs["Object"], sep.inputs[0])
        hs = M("DIVIDE", M("ADD", sep.outputs["X"], sep.outputs["Y"]), pitch)
        vs = M("DIVIDE", sep.outputs["Z"], floor)
        fh, fv = M("FRACT", hs), M("FRACT", vs)
        mh = M("MULTIPLY", M("GREATER_THAN", fh, 0.28), M("LESS_THAN", fh, 0.78))
        mv = M("MULTIPLY", M("GREATER_THAN", fv, 0.35), M("LESS_THAN", fv, 0.80))
        above = M("GREATER_THAN", sep.outputs["Z"], 2.6)
        geo, sn = N.new("ShaderNodeNewGeometry"), N.new("ShaderNodeSeparateXYZ")
        Lk.new(geo.outputs["Normal"], sn.inputs[0])
        side = M("LESS_THAN", M("ABSOLUTE", sn.outputs["Z"]), 0.5)
        win = M("MULTIPLY", M("MULTIPLY", mh, mv), M("MULTIPLY", above, side))
        comb = N.new("ShaderNodeCombineXYZ")
        Lk.new(M("FLOOR", hs), comb.inputs[0])
        Lk.new(M("FLOOR", vs), comb.inputs[1])
        oi = N.new("ShaderNodeObjectInfo")
        Lk.new(M("MULTIPLY", oi.outputs["Random"], 100.0), comb.inputs[2])
        wn = N.new("ShaderNodeTexWhiteNoise")
        wn.noise_dimensions = "3D"
        Lk.new(comb.outputs[0], wn.inputs["Vector"])
        lit = M("GREATER_THAN", wn.outputs["Value"], 0.58)
        night = N.new("ShaderNodeValue")
        night.outputs[0].default_value = 0.0
        self.night_values.append(night)
        strength = M("MULTIPLY", M("MULTIPLY", M("MULTIPLY", win, lit), night.outputs[0]), 5.0)
        mix = N.new("ShaderNodeMix")
        mix.data_type = "RGBA"
        Lk.new(win, mix.inputs[0])
        mix.inputs[6].default_value = (*hx(wall_hex), 1)
        mix.inputs[7].default_value = (*hx("#3B4A5E"), 1)
        Lk.new(mix.outputs[2], bsdf.inputs["Base Color"])
        bsdf.inputs["Emission Color"].default_value = (*hx("#FFC878"), 1)
        Lk.new(strength, bsdf.inputs["Emission Strength"])
        return m

    # -------------------------------------------------------------- geometry
    def _obj(self, name, bm, material, parent, loc, rot):
        me = bpy.data.meshes.new(name)
        bm.to_mesh(me)
        bm.free()
        for p in me.polygons:
            p.use_smooth = False
        if material:
            me.materials.append(material)
        ob = bpy.data.objects.new(name, me)
        self.coll.objects.link(ob)
        ob.location, ob.rotation_euler = loc, rot
        if parent:
            ob.parent = parent
        return ob

    def empty(self, name, loc=(0, 0, 0), rot=(0, 0, 0), parent=None, scale=1.0):
        e = bpy.data.objects.new(name, None)
        self.coll.objects.link(e)
        e.location, e.rotation_euler, e.scale = loc, rot, (scale,) * 3
        if parent:
            e.parent = parent
        return e

    def box(self, name, center, size, material, parent=None, rot=(0, 0, 0), base=False):
        """Box in real metres. base=True puts the origin on the bottom face."""
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
        if base:
            bmesh.ops.translate(bm, vec=Vector((0, 0, size[2] / 2)), verts=bm.verts)
        return self._obj(name, bm, material, parent, center, rot)

    def cyl(self, name, loc, r, depth, material, segs=12, parent=None, rot=(0, 0, 0), r2=None):
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs,
                              radius1=r, radius2=r if r2 is None else r2, depth=depth)
        return self._obj(name, bm, material, parent, loc, rot)

    def ico(self, name, loc, r, material, parent=None, squash=1.0):
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r)
        bmesh.ops.scale(bm, vec=Vector((1, 1, squash)), verts=bm.verts)
        return self._obj(name, bm, material, parent, loc, (0, 0, self.rnd.uniform(0, 6.28)))

    # --------------------------------------------------------- set dressing
    def diorama(self, size=52.0, thickness=3.0):
        M = self.M
        self.box("dirt", (0, 0, -0.2 - thickness), (size, size, thickness), M.dirt, base=True)
        self.box("grass", (0, 0, -0.2), (size, size, 0.2), M.grass, base=True)

    def road(self, y, width, length, dash_every=5.0):
        self.box("road", (0, y, 0), (length, width, 0.06), self.M.road, base=True)
        x = -length / 2 + 2
        while x < length / 2 - 1:
            self.box("dash", (x, y, 0.06), (2.2, 0.25, 0.02), self.M.line, base=True)
            x += dash_every

    def building(self, x, y, w, d, h, rooftop_tank=0.7, stair_room=0.5):
        m = self.rnd.choice(self.M.buildings)
        b = self.box("bldg", (x, y, 0), (w, d, h), m, base=True)
        if self.rnd.random() < rooftop_tank:
            self.cyl("tank", (x + self.rnd.uniform(-w / 4, w / 4), y + self.rnd.uniform(-d / 4, d / 4), h + 0.55),
                     0.55, 1.1, self.M.tank, segs=10)
        if self.rnd.random() < stair_room:
            self.box("stair_room", (x - w / 4, y + d / 4, h), (2.0, 2.0, 2.4), m, base=True)
        self.box("parapet", (x, y, h), (w + 0.15, d + 0.15, 0.35), m, base=True)
        return b

    def building_row(self, x0, x1, y, depth, h_range, gap=0.6, w_range=(5, 7.5)):
        x = x0
        while x < x1 - 0.5:
            w = min(self.rnd.uniform(*w_range), x1 - x)
            self.building(x + w / 2, y, w - gap, depth, self.rnd.uniform(*h_range))
            x += w

    def tree(self, x, y, s=1.0):
        h = 2.2 * s
        self.cyl("trunk", (x, y, h / 2), 0.22 * s, h, self.M.trunk, segs=6)
        self.ico("leaves", (x, y, h + 1.2 * s), self.rnd.uniform(1.6, 2.2) * s,
                 self.rnd.choice(self.M.leaves), squash=1.1)

    def lamp(self, x, y, height=5.0, energy=500.0):
        self.cyl("pole", (x, y, height / 2), 0.1, height, self.M.pole, segs=8)
        self.ico("bulb", (x, y, height + 0.2), 0.35, self.M.bulb)
        ld = bpy.data.lights.new("lamp", "POINT")
        ld.color, ld.shadow_soft_size = hx("#FFC880"), 0.3
        lo = bpy.data.objects.new("lamp", ld)
        lo.location = (x, y, height - 0.2)
        self.coll.objects.link(lo)
        self.night_lights.append((ld, energy))

    def floodlight(self, pos, target, energy=14000.0, cone_deg=55):
        ld = bpy.data.lights.new("flood", "SPOT")
        ld.color, ld.spot_size, ld.spot_blend, ld.shadow_soft_size = hx("#FFE2B8"), math.radians(cone_deg), 0.4, 0.4
        lo = bpy.data.objects.new("flood", ld)
        lo.location = pos
        lo.rotation_euler = (Vector(target) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
        self.coll.objects.link(lo)
        self.night_lights.append((ld, energy))

    # ------------------------------------------------ world, lights, camera
    def setup(self, ortho_scale, target, res=(960, 1200), samples=32, transparent=False):
        self._world(res)
        self._sun_moon()
        cam_d = bpy.data.cameras.new("Cam")
        cam_d.type, cam_d.ortho_scale, cam_d.clip_end = "ORTHO", ortho_scale, 400
        cam = bpy.data.objects.new("Cam", cam_d)
        self.coll.objects.link(cam)
        tgt = Vector(target)
        cam.location = tgt + CAMERA_DIR.normalized() * 150
        cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler()
        self.scene.camera = cam

        r = self.scene.render
        r.engine = "CYCLES"
        r.resolution_x, r.resolution_y, r.resolution_percentage = res[0], res[1], 100
        r.film_transparent = transparent
        c = self.scene.cycles
        c.device, c.samples, c.use_adaptive_sampling, c.max_bounces = "CPU", samples, True, 4
        c.use_denoising = True
        try:
            c.denoiser = "OPENIMAGEDENOISE"
        except Exception:
            pass
        self.scene.view_settings.view_transform = "Standard"
        self.set_format("PNG", transparent)

    def set_format(self, fmt, transparent):
        s = self.scene.render.image_settings
        try:
            s.file_format = fmt
        except TypeError:
            s.file_format = "PNG"
        s.color_mode = "RGBA" if transparent else "RGB"
        if s.file_format == "WEBP":
            s.quality = 90
        return s.file_format

    def _world(self, res):
        w = bpy.data.worlds.new("Sky")
        self.scene.world = w
        if bpy.app.version < (5, 0, 0):
            w.use_nodes = True
        N, L = w.node_tree.nodes, w.node_tree.links
        for n in list(N):
            N.remove(n)

        def node(t, **props):
            n = N.new(t)
            for k, v in props.items():
                setattr(n, k, v)
            return n

        out, tc, sep = node("ShaderNodeOutputWorld"), node("ShaderNodeTexCoord"), node("ShaderNodeSeparateXYZ")
        L.new(tc.outputs["Window"], sep.inputs[0])
        self._grad = node("ShaderNodeMix", data_type="RGBA")
        L.new(sep.outputs["Y"], self._grad.inputs[0])
        vm = node("ShaderNodeVectorMath", operation="MULTIPLY")
        vm.inputs[1].default_value = (res[0] / res[1], 1, 1)
        L.new(tc.outputs["Window"], vm.inputs[0])
        vor = node("ShaderNodeTexVoronoi", voronoi_dimensions="2D")
        vor.inputs["Scale"].default_value = 70
        L.new(vm.outputs[0], vor.inputs["Vector"])
        star = node("ShaderNodeMath", operation="LESS_THAN")
        star.inputs[1].default_value = 0.035
        L.new(vor.outputs["Distance"], star.inputs[0])
        upper = node("ShaderNodeMath", operation="GREATER_THAN")
        upper.inputs[1].default_value = 0.5
        L.new(sep.outputs["Y"], upper.inputs[0])
        sm = node("ShaderNodeMath", operation="MULTIPLY")
        L.new(star.outputs[0], sm.inputs[0])
        L.new(upper.outputs[0], sm.inputs[1])
        self._stars = node("ShaderNodeMath", operation="MULTIPLY")
        L.new(sm.outputs[0], self._stars.inputs[0])
        add = node("ShaderNodeMix", data_type="RGBA", blend_type="ADD")
        L.new(self._stars.outputs[0], add.inputs[0])
        L.new(self._grad.outputs[2], add.inputs[6])
        add.inputs[7].default_value = (1, 1, 1, 1)
        bg_cam = node("ShaderNodeBackground")
        L.new(add.outputs[2], bg_cam.inputs["Color"])
        self._amb = node("ShaderNodeBackground")
        lp, mix = node("ShaderNodeLightPath"), node("ShaderNodeMixShader")
        L.new(lp.outputs["Is Camera Ray"], mix.inputs[0])
        L.new(self._amb.outputs[0], mix.inputs[1])
        L.new(bg_cam.outputs[0], mix.inputs[2])
        L.new(mix.outputs[0], out.inputs["Surface"])

    def _sun_moon(self):
        self.sun_d = bpy.data.lights.new("Sun", "SUN")
        self.sun_d.angle = math.radians(0.8)
        self.sun_o = bpy.data.objects.new("Sun", self.sun_d)
        self.coll.objects.link(self.sun_o)
        self.moon_d = bpy.data.lights.new("Moon", "SUN")
        self.moon_d.angle, self.moon_d.color = math.radians(1.5), hx("#9DB4FF")
        moon = bpy.data.objects.new("Moon", self.moon_d)
        moon.rotation_euler = Vector((-0.4, -0.6, 0.7)).to_track_quat("Z", "Y").to_euler()
        self.coll.objects.link(moon)

    def apply_sun(self, el, az, north_deg=0.0):
        """Light the scene for a sun at elevation/azimuth (degrees)."""
        sky_top, sky_bot, amb, amb_s, sun_col, sun_s, night = look_for(el, morning=az < 180)
        a = math.radians(az - north_deg)
        e = math.radians(max(el, MIN_LIGHT_ELEV))
        d = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)))
        self.sun_o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        self.sun_d.color, self.sun_d.energy = sun_col, (sun_s if el > -1.5 else 0.0)
        self.moon_d.energy = 0.35 * night
        self._grad.inputs[6].default_value = (*sky_bot, 1)
        self._grad.inputs[7].default_value = (*sky_top, 1)
        self._amb.inputs["Color"].default_value = (*amb, 1)
        self._amb.inputs["Strength"].default_value = amb_s
        self._stars.inputs[1].default_value = max(0.0, night - 0.5) * 2.0
        for n in self.night_values:
            n.outputs[0].default_value = night
        for b, base in self.night_emitters:
            b.inputs["Emission Strength"].default_value = base * night
        for ld, base in self.night_lights:
            ld.energy = base * night

    def render(self, path):
        self.scene.render.filepath = path
        bpy.ops.render.render(write_still=True)
