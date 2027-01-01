shader_type spatial;
render_mode cull_back;

// The same paint as ink_paint, for whole scenes: every colour comes from one palette texture,
// and the brush noise is baked, so a building costs two draw calls.
// Vertex colour: R bevel, G palette row, B per-part random, A how much it sways in the wind.
uniform sampler2D palette : filter_nearest, repeat_disable;
uniform sampler3D grain : filter_linear_mipmap, repeat_enable;
global uniform vec4 rim_light;
global uniform vec3 rim_dir;
global uniform float night;
global uniform float wind;
global uniform vec4 focus;
instance uniform vec4 flash : source_color = vec4(1.0, 1.0, 1.0, 0.0);

varying vec3 v_local;
varying float v_edge;
varying float v_rand;
varying flat int v_row;
varying flat int v_kind;
varying float brush;

vec3 lin(vec3 c) {
#if CURRENT_RENDERER == RENDERER_COMPATIBILITY
	return c;
#else
	return pow(c, vec3(2.2));
#endif
}

varying vec3 v_world;
varying float v_front;

void vertex() {
	v_local = CUSTOM0.xyz;
	v_edge = COLOR.r;
	v_rand = COLOR.b;
	v_row = int(COLOR.g * 255.0 + 0.5);
	v_kind = int(texelFetch(palette, ivec2(1, v_row), 0).a * 8.0 + 0.5);
	vec3 w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	float s = COLOR.a * wind;
	VERTEX.x += s * (sin(TIME * 1.7 + w.x * 0.9 + w.z * 0.7) * 0.07 + sin(TIME * 4.3 + w.z * 2.1) * 0.02);
	VERTEX.z += s * cos(TIME * 1.3 + w.x * 0.6) * 0.04;
	v_world = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	v_front = dot(MODEL_MATRIX[3].xz - focus.xz, normalize(CAMERA_POSITION_WORLD.xz - focus.xz));
}

void fragment() {
	// Anything whose foot is nearer the camera than the player opens up, so nobody gets lost behind a tree.
	vec3 to_cam = normalize(CAMERA_POSITION_WORLD - focus.xyz);
	vec3 off = v_world - focus.xyz;
	if (focus.w > 0.5 && v_front > 0.25 && v_world.y > 0.50 && length(off - to_cam * dot(off, to_cam)) < 1.20 + 0.08 * sin(v_world.y * 9.0 + v_world.x * 7.0)) {
		if (!IN_SHADOW_PASS) {
			discard;
		}
	}
	vec4 b0 = texelFetch(palette, ivec2(0, v_row), 0);
	vec3 base = lin(b0.rgb);
	vec3 shade = lin(texelFetch(palette, ivec2(1, v_row), 0).rgb);
	vec3 edge = lin(texelFetch(palette, ivec2(2, v_row), 0).rgb);
	vec4 wear = texelFetch(palette, ivec2(3, v_row), 0);
	vec3 p = v_local + v_rand * 19.0;
	vec2 n1 = texture(grain, p * 0.19).rg;
	float fine = texture(grain, p * 0.71 + 0.3).g;
	float big = n1.r;
	brush = mix(big, fine, 0.45);

	vec3 col = base;
	col = mix(col, mix(base, shade, 0.38), smoothstep(0.54, 0.57, big));
	col = mix(col, base * 1.22 + 0.02, smoothstep(0.42, 0.39, big) * 0.7);
	col *= 0.93 + 0.14 * v_rand;
	if (v_kind == 2) {
		float line = 1.0 - smoothstep(0.012, 0.035, abs(texture(grain, p * 0.55).r - 0.5));
		col = mix(col, shade * 0.45, line * 0.7);
	} else if (v_kind == 1 || v_kind == 0) {
		float chip = smoothstep(0.64, 0.66, fine * 0.6 + big * 0.45 + v_edge * 0.05);
		col = mix(col, lin(wear.rgb), chip * 0.8);
	} else if (v_kind == 4) {
		col = mix(col, shade, smoothstep(0.58, 0.61, fine) * 0.6);
		col = mix(col, edge, smoothstep(0.37, 0.34, fine) * 0.35);
	}
	col = mix(col, edge, v_edge * smoothstep(0.40, 0.45, fine + 0.08) * 0.85);

	vec3 wn = normalize((INV_VIEW_MATRIX * vec4(NORMAL, 0.0)).xyz);
	float under = v_kind == 5 ? 0.0 : smoothstep(-0.50, -0.80, wn.y);
	col = mix(col, vec3(0.018, 0.010, 0.035), under * 0.8);

	// Rim light is painted straight on, which saves a second light with shadows.
	float w = brush - 0.5;
	float facing = smoothstep(0.30, 0.36, dot(wn, rim_dir) + w * 0.5);
	float graze = smoothstep(0.55, 0.62, 1.0 - clamp(dot(NORMAL, VIEW), 0.0, 1.0) + w * 0.25);
	float glow = b0.a * 2.0;
	// Row flag: windows only shine once it gets dark.
	glow *= wear.a > 0.5 ? mix(0.25, 1.25, night) : 1.0;

	ALBEDO = mix(col, flash.rgb, flash.a);
	ROUGHNESS = 1.0;
	SPECULAR = 0.0;
	EMISSION = col * rim_light.rgb * rim_light.a * facing * (0.35 + graze) + base * glow + flash.rgb * flash.a * 0.4;
}

void light() {
	float w = brush - 0.5;
	float nl = dot(NORMAL, LIGHT);
	float att = LIGHT_IS_DIRECTIONAL ? smoothstep(0.35, 0.60, ATTENUATION + w * 0.35) : ATTENUATION;
	if (v_kind == 5) {
		nl = abs(nl) * 0.8 + 0.15;
		att = mix(att, 1.0, LIGHT_IS_DIRECTIONAL ? 0.45 : 0.0);
	}
	float lit = smoothstep(0.12, 0.18, nl + w * 0.45);
	float hot = smoothstep(0.66, 0.71, nl + w * 0.6);
	float band = lit * 0.70 + hot * 0.36;
	if (v_kind <= 1) {
		float cut = v_kind == 1 ? 0.955 : 0.982;
		band += smoothstep(cut, cut + 0.008, dot(NORMAL, normalize(LIGHT + VIEW)) + w * 0.04) * (v_kind == 1 ? 1.0 : 0.4);
	}
	DIFFUSE_LIGHT += band * att * LIGHT_COLOR / PI;
}
