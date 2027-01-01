"""The same models, lit in raylib instead of Godot, one set of ten at a time.

    pip install raylib
    python raylib/relight.py                  open a window (1 day, 2 dusk, 3 night, drag to orbit)
    python raylib/relight.py --shot out.png   save one frame and exit
    python raylib/relight.py --sheet folk     choose a set: tools, folk, crops or places

Loads renders/glb/*.glb, which scenes/render_items.tscn writes with --glb.
"""
import argparse
import json
import math
from pathlib import Path

import pyray as rl

ROOT = Path(__file__).resolve().parent.parent
SHADOW = 4096
SPACING = 3.15
YAW = 32.0  # the game camera angle; rows are laid out square to it

# key direction (towards the light), key colour, rim colour, ambient colour
MOODS = {
    "day": ((-0.45, 0.85, 0.50), (1.55, 1.42, 1.18), (0.35, 0.60, 0.75), (0.34, 0.31, 0.58)),
    "dusk": ((-0.50, 0.70, 0.60), (1.45, 1.05, 0.68), (0.15, 0.85, 0.80), (0.24, 0.15, 0.46)),
    "night": ((-0.50, 0.75, 0.55), (0.38, 0.46, 0.85), (0.12, 0.55, 0.60), (0.12, 0.11, 0.34)),
}

VERT = """#version 330
in vec3 vertexPosition; in vec3 vertexNormal; in vec4 vertexColor;
uniform mat4 mvp; uniform mat4 matModel; uniform mat4 matNormal;
out vec3 pos; out vec3 nrm; out vec4 tint;
void main() {
    pos = (matModel * vec4(vertexPosition, 1.0)).xyz;
    nrm = normalize((matNormal * vec4(vertexNormal, 0.0)).xyz);
    tint = vertexColor;
    gl_Position = mvp * vec4(vertexPosition, 1.0);
}"""

NOISE = """
float hash(vec3 p) { p = fract(p * 0.3183099 + 0.1); p *= 17.0; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
float vn(vec3 x) {
    vec3 i = floor(x), f = fract(x); f = f * f * (3.0 - 2.0 * f);
    return mix(mix(mix(hash(i), hash(i + vec3(1,0,0)), f.x), mix(hash(i + vec3(0,1,0)), hash(i + vec3(1,1,0)), f.x), f.y),
               mix(mix(hash(i + vec3(0,0,1)), hash(i + vec3(1,0,1)), f.x), mix(hash(i + vec3(0,1,1)), hash(i + vec3(1,1,1)), f.x), f.y), f.z);
}"""

# GLB base colours arrive in linear space, so light in linear and encode at the end.
PAINT = "#version 330\n" + NOISE + """
in vec3 pos; in vec3 nrm; in vec4 tint; out vec4 frag;
uniform vec4 colDiffuse; uniform vec3 eye; uniform vec3 key; uniform vec3 keyCol; uniform vec3 rimCol; uniform vec3 ambient;
uniform mat4 lightVP; uniform sampler2D shadowMap; uniform vec4 lamp; uniform float glow;
float shade(vec3 n) {
    vec4 q = lightVP * vec4(pos + n * 0.025, 1.0);
    vec3 c = q.xyz / q.w * 0.5 + 0.5;
    if (any(lessThan(c, vec3(0.0))) || any(greaterThan(c, vec3(1.0)))) return 1.0;
    return c.z - 0.0006 > texture(shadowMap, c.xy).r ? 0.0 : 1.0;
}
void main() {
    vec3 n = normalize(nrm), v = normalize(eye - pos);
    vec3 p = pos + tint.b * 19.0;
    float big = vn(p * 3.0) * 0.6 + vn(p * 7.0) * 0.4, fine = vn(p * 11.0) * 0.6 + vn(p * 25.0) * 0.4;
    float w = mix(big, fine, 0.45) - 0.5;
    vec3 col = colDiffuse.rgb;
    col = mix(col, col * vec3(0.42, 0.34, 0.55), smoothstep(0.54, 0.57, big) * 0.6);
    col = mix(col, col * 1.5 + 0.02, smoothstep(0.36, 0.33, big) * 0.6);
    col = mix(col, min(col * 2.0 + vec3(0.16, 0.12, 0.07), vec3(1.0)), tint.r * step(0.36, fine) * 0.8);
    float nl = dot(n, key), s = shade(n);
    float band = smoothstep(0.03, 0.09, nl + w * 0.4) * 0.70 + smoothstep(0.66, 0.71, nl + w * 0.5) * 0.45;
    vec3 light = ambient * (0.75 + 0.35 * n.y) + keyCol * band * s;
    float edge = smoothstep(0.55, 0.62, 1.0 - max(dot(n, v), 0.0) + w * 0.2);
    light += rimCol * (smoothstep(0.52, 0.58, dot(n, normalize(vec3(0.55, 0.45, -0.75))) + w * 0.3) * 0.55 + edge * 0.5);
    vec3 d = lamp.xyz - pos; float r = length(d);
    light += vec3(1.0, 0.55, 0.16) * lamp.w * smoothstep(0.02, 0.1, dot(n, d / r) + w * 0.3) * pow(max(1.0 - r / 3.4, 0.0), 1.4);
    vec3 c = col * light + colDiffuse.rgb * glow;
    frag = vec4(pow(clamp(c, 0.0, 1.0), vec3(1.0 / 2.2)), colDiffuse.a);
}"""

# Normals in RGB and a per-part id in alpha, for the ink pass.
GUIDE = """#version 330
in vec3 pos; in vec3 nrm; in vec4 tint; out vec4 frag;
void main() { frag = vec4(normalize(nrm) * 0.5 + 0.5, 0.2 + 0.8 * tint.b); }"""

INK = """#version 330
in vec2 fragTexCoord; out vec4 frag;
uniform sampler2D texture0; uniform sampler2D guide; uniform vec2 texel;
vec4 g(vec2 o) { return texture(guide, fragTexCoord + o * texel); }
void main() {
    float w = 0.9;
    vec4 a = g(vec2(-w, -w)) - g(vec2(w, w)), b = g(vec2(-w, w)) - g(vec2(w, -w));
    float line = smoothstep(0.8, 1.2, length(a.rgb) + length(b.rgb)) * 0.8;
    line = max(line, step(0.012, max(abs(a.a), abs(b.a))));
    vec3 col = texture(texture0, fragTexCoord).rgb;
    frag = vec4(mix(col, vec3(0.03, 0.012, 0.05), line), 1.0);
}"""


class Scene:
    def __init__(self, width, height, sheet):
        self.size = (width, height)
        self.paint = rl.load_shader_from_memory(VERT, PAINT)
        self.guide = rl.load_shader_from_memory(VERT, GUIDE)
        self.ink = rl.load_shader_from_memory(rl.ffi.NULL, INK)
        self.items = []
        self.lamp = (0.0, 0.0, 0.0)
        for i, item in enumerate(sheet["items"]):
            path = ROOT / "renders/glb" / f"{item['id']}.glb"
            if not path.exists():
                raise SystemExit(f"Missing {path}. Export the models first, see README.md.")
            x, z = (i % 5 - 2) * SPACING, (i // 5 - 0.5) * SPACING * 1.55
            c, s = math.cos(math.radians(YAW)), math.sin(math.radians(YAW))
            at = rl.Vector3(x * c + z * s, 0.0, z * c - x * s)
            model = rl.load_model(str(path))
            if model.meshCount == 0:
                raise SystemExit(f"raylib could not read {path}")
            # Buildings are bigger than hand tools: shrink anything wider than its place in the row.
            box = rl.get_model_bounding_box(model)
            span = max(box.max.x - box.min.x, box.max.z - box.min.z)
            self.items.append((model, at, min(1.0, 2.9 / span)))
            if item["id"] == "signal_lamp":
                self.lamp = (at.x + 0.75, 1.15, at.z + 0.45)
        self.color_rt = rl.load_render_texture(width, height)
        self.guide_rt = rl.load_render_texture(width, height)
        self.shadow_rt = self._shadow_target()

    @staticmethod
    def _shadow_target():
        t = rl.RenderTexture()
        t.id = rl.rl_load_framebuffer()
        t.texture.width = t.texture.height = SHADOW
        rl.rl_enable_framebuffer(t.id)
        t.depth.id = rl.rl_load_texture_depth(SHADOW, SHADOW, False)
        t.depth.width = t.depth.height = SHADOW
        rl.rl_framebuffer_attach(t.id, t.depth.id, rl.RL_ATTACHMENT_DEPTH, rl.RL_ATTACHMENT_TEXTURE2D, 0)
        if not rl.rl_framebuffer_complete(t.id):
            raise SystemExit("Shadow framebuffer is incomplete")
        rl.rl_disable_framebuffer()
        return t

    def _set(self, name, values):
        kind = {1: rl.SHADER_UNIFORM_FLOAT, 3: rl.SHADER_UNIFORM_VEC3, 4: rl.SHADER_UNIFORM_VEC4}[len(values)]
        data = rl.ffi.new("float[]", values)
        rl.set_shader_value(self.paint, rl.get_shader_location(self.paint, name), data, kind)

    def _draw(self, shader, glass=True):
        glow = rl.get_shader_location(self.paint, "glow")
        for model, at, size in self.items:
            shrink = rl.matrix_multiply(model.transform, rl.matrix_scale(size, size, size))
            place = rl.matrix_multiply(shrink, rl.matrix_translate(at.x, at.y, at.z))
            for see_through in (False, True) if glass else (False,):
                for m in range(model.meshCount):
                    mat = model.materials[model.meshMaterial[m]]
                    if (mat.maps[0].color.a < 250) != see_through:
                        continue
                    mat.shader = shader
                    if shader is self.paint:
                        e = mat.maps[rl.MATERIAL_MAP_EMISSION].color
                        lit = 0.8 if e.r + e.g + e.b > 0 else 0.0
                        rl.set_shader_value(shader, glow, rl.ffi.new("float[]", [lit]), rl.SHADER_UNIFORM_FLOAT)
                    rl.draw_mesh(model.meshes[m], mat, place)

    def render(self, cam, mood):
        key, key_col, rim, ambient = MOODS[mood]
        n = math.sqrt(sum(k * k for k in key))
        key = [k / n for k in key]
        sun = rl.Camera3D(rl.Vector3(*[k * 20 for k in key]), rl.Vector3(0, 0, 0), rl.Vector3(0, 1, 0), 21.0, rl.CAMERA_ORTHOGRAPHIC)

        rl.begin_texture_mode(self.shadow_rt)
        rl.clear_background(rl.WHITE)
        rl.begin_mode_3d(sun)
        light_vp = rl.matrix_multiply(rl.rl_get_matrix_modelview(), rl.rl_get_matrix_projection())
        self._draw(self.guide, glass=False)
        rl.end_mode_3d()
        rl.end_texture_mode()

        self._set("key", key)
        self._set("keyCol", key_col)
        self._set("rimCol", rim)
        self._set("ambient", ambient)
        self._set("eye", [cam.position.x, cam.position.y, cam.position.z])
        self._set("lamp", [*self.lamp, {"day": 0.0, "dusk": 1.3, "night": 2.4}[mood] if any(self.lamp) else 0.0])
        rl.set_shader_value_matrix(self.paint, rl.get_shader_location(self.paint, "lightVP"), light_vp)
        slot = rl.ffi.new("int[]", [10])
        rl.rl_enable_shader(self.paint.id)
        rl.rl_active_texture_slot(10)
        rl.rl_enable_texture(self.shadow_rt.depth.id)
        rl.rl_set_uniform(rl.get_shader_location(self.paint, "shadowMap"), slot, rl.SHADER_UNIFORM_INT, 1)

        rl.begin_texture_mode(self.color_rt)
        rl.clear_background(rl.Color(24, 12, 44, 255))
        rl.begin_mode_3d(cam)
        self._draw(self.paint)
        rl.end_mode_3d()
        rl.end_texture_mode()

        rl.begin_texture_mode(self.guide_rt)
        rl.clear_background(rl.BLANK)
        rl.begin_mode_3d(cam)
        rl.rl_disable_color_blend()
        self._draw(self.guide, glass=False)
        rl.end_mode_3d()
        rl.rl_enable_color_blend()
        rl.end_texture_mode()

    def present(self, width, height):
        w, h = self.size
        texel = rl.ffi.new("float[]", [1.0 / w, 1.0 / h])
        rl.begin_shader_mode(self.ink)
        rl.set_shader_value(self.ink, rl.get_shader_location(self.ink, "texel"), texel, rl.SHADER_UNIFORM_VEC2)
        rl.set_shader_value_texture(self.ink, rl.get_shader_location(self.ink, "guide"), self.guide_rt.texture)
        rl.draw_texture_pro(self.color_rt.texture, rl.Rectangle(0, 0, w, -h), rl.Rectangle(0, 0, width, height), rl.Vector2(0, 0), 0.0, rl.WHITE)
        rl.end_shader_mode()


def orbit(yaw, pitch, dist):
    y, p = math.radians(yaw), math.radians(pitch)
    eye = rl.Vector3(math.sin(y) * math.cos(p) * dist, math.sin(p) * dist + 0.7, math.cos(y) * math.cos(p) * dist)
    return rl.Camera3D(eye, rl.Vector3(0, 0.7, 0), rl.Vector3(0, 1, 0), 18.0, rl.CAMERA_PERSPECTIVE)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shot", type=Path)
    ap.add_argument("--mood", choices=MOODS, default="dusk")
    ap.add_argument("--width", type=int, default=1600)
    ap.add_argument("--height", type=int, default=900)
    sheets = {s["id"]: s for s in json.loads((ROOT / "data/catalog.json").read_text(encoding="utf-8"))}
    ap.add_argument("--sheet", choices=sheets, default="tools")
    a = ap.parse_args()

    rl.set_trace_log_level(rl.LOG_WARNING)
    rl.set_config_flags(rl.FLAG_WINDOW_HIGHDPI if not a.shot else 0)
    rl.init_window(a.width, a.height, "Farm items, raylib lighting")
    rl.set_target_fps(60)
    # Tight depth range: the default far plane of 4000 leaves too little precision for the shadow map.
    rl.rl_set_clip_planes(1.0, 60.0)
    scene = Scene(a.width * 2, a.height * 2, sheets[a.sheet])
    for rt in (scene.color_rt, scene.guide_rt):
        rl.set_texture_filter(rt.texture, rl.TEXTURE_FILTER_BILINEAR)
    yaw, pitch, mood = YAW, 32.0, a.mood

    if a.shot:
        out = rl.load_render_texture(a.width * 2, a.height * 2)
        scene.render(orbit(yaw, pitch, 31.0), mood)
        rl.begin_texture_mode(out)
        scene.present(a.width * 2, a.height * 2)
        rl.end_texture_mode()
        img = rl.load_image_from_texture(out.texture)
        rl.image_flip_vertical(img)
        ok = rl.export_image(img, str(a.shot))
        rl.close_window()
        raise SystemExit(0 if ok else "Could not save the image")

    while not rl.window_should_close():
        for k, m in ((rl.KEY_ONE, "day"), (rl.KEY_TWO, "dusk"), (rl.KEY_THREE, "night")):
            if rl.is_key_pressed(k):
                mood = m
        if rl.is_mouse_button_down(rl.MOUSE_BUTTON_LEFT):
            d = rl.get_mouse_delta()
            yaw, pitch = yaw - d.x * 0.3, min(80.0, max(8.0, pitch + d.y * 0.2))
        scene.render(orbit(yaw, pitch, 31.0), mood)
        rl.begin_drawing()
        scene.present(rl.get_screen_width(), rl.get_screen_height())
        rl.draw_text("1 day   2 dusk   3 night   drag to orbit", 24, rl.get_screen_height() - 40, 20, rl.Color(253, 238, 203, 255))
        rl.end_drawing()
    rl.close_window()


if __name__ == "__main__":
    main()
