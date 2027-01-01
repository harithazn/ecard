shader_type spatial;
render_mode cull_back;

// One painted floor for the whole valley. The map texture says what is where:
// R path, G bare earth, B woodland floor, A water.
uniform sampler2D map : filter_linear, repeat_disable;
uniform sampler3D grain : filter_linear, repeat_enable;
uniform vec2 map_size = vec2(84.0, 60.0);
uniform vec3 grass : source_color = vec3(0.30, 0.62, 0.32);
uniform vec3 grass_dark : source_color = vec3(0.13, 0.36, 0.38);
uniform vec3 grass_light : source_color = vec3(0.56, 0.80, 0.34);
uniform vec3 path : source_color = vec3(0.72, 0.50, 0.42);
uniform vec3 path_dark : source_color = vec3(0.42, 0.24, 0.34);
uniform vec3 earth : source_color = vec3(0.45, 0.25, 0.28);
global uniform vec4 rim_light;

varying vec3 w;
varying float brush;

void vertex() {
	w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	vec3 p = vec3(w.x, 0.0, w.z);
	float big = texture(grain, p * 0.045).r;
	float mid = texture(grain, p * 0.17 + 0.4).r;
	float fine = texture(grain, p * 0.55).g;
	// Stretch a second sample so the strokes lean one way, like a wide brush.
	float stroke = texture(grain, vec3(w.x * 0.10 + w.z * 0.05, 0.3, w.z * 0.62 - w.x * 0.30)).g;
	brush = mix(mid, fine, 0.5);
	vec2 wob = (vec2(texture(grain, p * 0.33).r, texture(grain, p * 0.33 + 0.5).r) - 0.5) * 0.9;
	wob += (vec2(fine, texture(grain, p * 0.55 + 0.37).g) - 0.5) * 0.35;
	vec4 m = texture(map, (w.xz + wob) / map_size);
	if (m.a > 0.5) {
		discard;
	}

	vec3 col = grass;
	col = mix(col, grass_dark, smoothstep(0.52, 0.55, big) * 0.38);
	col = mix(col, grass_light, smoothstep(0.56, 0.59, mid * 0.5 + stroke * 0.5) * 0.30);
	col = mix(col, grass_dark, smoothstep(0.38, 0.35, stroke) * 0.20);
	col = mix(col, mix(grass_dark, earth, 0.45), smoothstep(0.45, 0.50, m.b) * (0.45 + 0.25 * step(0.5, mid)));

	float dirt = smoothstep(0.47, 0.50, m.g);
	vec3 soil = mix(earth, earth * 0.72, smoothstep(0.52, 0.55, mid));
	soil = mix(soil, earth * 1.35 + 0.02, smoothstep(0.62, 0.65, fine));
	col = mix(col, soil, dirt * 0.85);

	float on_path = smoothstep(0.485, 0.505, m.r);
	vec3 road = mix(path, path_dark, smoothstep(0.55, 0.58, mid) * 0.35);
	road = mix(road, path * 1.18, smoothstep(0.62, 0.65, stroke) * 0.45);
	road = mix(road, path_dark, smoothstep(0.33, 0.30, fine) * 0.5);
	col = mix(col, road, on_path);
	// Inked lip where the grass meets the road, and a deep one at the water.
	float lip = smoothstep(0.40, 0.445, m.r) * (1.0 - on_path);
	col = mix(col, grass_dark * 0.5, lip * 0.75);
	float shore = smoothstep(0.22, 0.34, m.a);
	col = mix(col, path * 0.9, shore);
	col = mix(col, vec3(0.03, 0.015, 0.06), smoothstep(0.42, 0.46, m.a) * 0.92);

	ALBEDO = col;
	ROUGHNESS = 1.0;
	SPECULAR = 0.0;
	EMISSION = col * rim_light.rgb * rim_light.a * 0.10;
}

void light() {
	float s = brush - 0.5;
	float att = LIGHT_IS_DIRECTIONAL ? smoothstep(0.35, 0.60, ATTENUATION + s * 0.4) : ATTENUATION;
	float lit = LIGHT_IS_DIRECTIONAL ? smoothstep(0.08, 0.14, dot(NORMAL, LIGHT)) : smoothstep(0.0, 0.3, dot(NORMAL, LIGHT) + s * 0.4);
	DIFFUSE_LIGHT += lit * 0.86 * att * LIGHT_COLOR / PI;
}
