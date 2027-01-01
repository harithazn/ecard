shader_type spatial;
render_mode cull_back;

// kind: 0 paint, 1 metal, 2 wood, 3 organic, 4 soil, 5 leaf
uniform int kind = 0;
uniform vec3 base : source_color = vec3(0.6);
uniform vec3 shade : source_color = vec3(0.2, 0.1, 0.3);
uniform vec3 edge : source_color = vec3(1.0, 0.9, 0.7);
uniform vec3 wear : source_color = vec3(0.3, 0.2, 0.2);
uniform float glow = 0.0;

varying vec3 v_local;
varying vec3 v_item;
varying float v_edge;
varying float v_rand;
varying float brush;

float hash(vec3 p) {
	p = fract(p * 0.3183099 + 0.1);
	p *= 17.0;
	return fract(p.x * p.y * p.z * (p.x + p.y + p.z));
}

float vnoise(vec3 x) {
	vec3 i = floor(x);
	vec3 f = fract(x);
	f = f * f * (3.0 - 2.0 * f);
	return mix(
		mix(mix(hash(i), hash(i + vec3(1, 0, 0)), f.x),
			mix(hash(i + vec3(0, 1, 0)), hash(i + vec3(1, 1, 0)), f.x), f.y),
		mix(mix(hash(i + vec3(0, 0, 1)), hash(i + vec3(1, 0, 1)), f.x),
			mix(hash(i + vec3(0, 1, 1)), hash(i + vec3(1, 1, 1)), f.x), f.y), f.z);
}

float fbm(vec3 p) {
	return vnoise(p) * 0.55 + vnoise(p * 2.1 + 7.3) * 0.3 + vnoise(p * 4.3 + 3.1) * 0.15;
}

void vertex() {
	v_local = CUSTOM0.xyz;
	v_item = VERTEX;
	v_edge = COLOR.r;
	v_rand = COLOR.b;
}

void fragment() {
	vec3 p = v_local + v_rand * 19.0;
	float big = fbm(p * 3.0);
	float fine = fbm(p * vec3(11.0, 11.0, 11.0) + 4.0);
	brush = mix(big, fine, 0.45);

	// Three flat paint tones rather than a smooth gradient.
	vec3 col = base;
	col = mix(col, mix(base, shade, 0.38), smoothstep(0.50, 0.53, big));
	col = mix(col, base * 1.22 + 0.02, smoothstep(0.37, 0.34, big) * 0.75);
	col *= 0.93 + 0.14 * v_rand;

	if (kind == 2) {
		float g = vnoise(p * vec3(9.0) + fine * 0.8);
		float line = 1.0 - smoothstep(0.018, 0.05, abs(g - 0.5));
		col = mix(col, shade * 0.45, line * 0.8);
	} else if (kind == 1) {
		float rust = smoothstep(0.58, 0.61, fbm(p * 5.0 + 11.0));
		col = mix(col, wear, rust * 0.8);
	} else if (kind == 0) {
		float chip = smoothstep(0.60, 0.62, fine * 0.6 + big * 0.45 + v_edge * 0.10);
		col = mix(col, wear, chip * 0.85);
	} else if (kind == 4) {
		float crumb = smoothstep(0.56, 0.60, fbm(p * 8.0));
		col = mix(col, shade, crumb * 0.7);
		col = mix(col, edge, smoothstep(0.30, 0.27, fbm(p * 9.0 + 5.0)) * 0.45);
	}

	// Dry-brush highlight on every bevel, broken up by noise.
	float stroke = smoothstep(0.35, 0.40, fine + 0.08);
	col = mix(col, edge, v_edge * stroke * 0.85);

	// Spotted blacks: undersides and contact areas fall to ink.
	vec3 wn = (INV_VIEW_MATRIX * vec4(NORMAL, 0.0)).xyz;
	float under = kind == 5 ? 0.0 : smoothstep(-0.50, -0.80, wn.y + (brush - 0.5) * 0.3);
	col = mix(col, vec3(0.018, 0.010, 0.035), under * 0.8);

	ALBEDO = col;
	ROUGHNESS = 1.0;
	SPECULAR = 0.0;
	EMISSION = col * vec3(0.05, 0.03, 0.10) * (0.6 + 0.8 * max(wn.y, 0.0)) + base * glow;
}

void light() {
	float w = brush - 0.5;
	float nl = dot(NORMAL, LIGHT);
	float nv = clamp(dot(NORMAL, VIEW), 0.0, 1.0);
	float att = LIGHT_IS_DIRECTIONAL ? smoothstep(0.35, 0.60, ATTENUATION + w * 0.35) : ATTENUATION;
	if (kind == 5) {
		// Leaves are thin: light comes through them, so they never go fully dark.
		nl = abs(nl) * 0.8 + 0.15;
		att = mix(att, 1.0, 0.62);
	}
	float lit = smoothstep(0.03, 0.09, nl + w * 0.45);
	float hot = smoothstep(0.66, 0.71, nl + w * 0.6);
	float rim = smoothstep(0.62, 0.68, 1.0 - nv + w * 0.25) * lit;
	float band = lit * 0.66 + hot * 0.40 + rim * 0.9;
	if (kind == 1 || kind == 0) {
		float nh = dot(NORMAL, normalize(LIGHT + VIEW));
		float power = kind == 1 ? 1.1 : 0.45;
		float cut = kind == 1 ? 0.955 : 0.982;
		band += smoothstep(cut, cut + 0.008, nh + w * 0.04) * power;
	}
	DIFFUSE_LIGHT += band * att * LIGHT_COLOR / PI;
}
