shader_type spatial;
render_mode cull_back;

uniform sampler3D grain : filter_linear, repeat_enable;
uniform vec3 dirty : source_color = vec3(0.33, 0.29, 0.30);
uniform vec3 dirty_dark : source_color = vec3(0.17, 0.13, 0.22);
uniform vec3 clean : source_color = vec3(0.13, 0.58, 0.78);
uniform vec3 clean_dark : source_color = vec3(0.08, 0.26, 0.56);
uniform float health = 0.0;
uniform float frozen = 0.0;
varying vec3 w;

void vertex() {
	w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
}

void fragment() {
	float t = TIME * (1.0 - frozen);
	float a = texture(grain, vec3(w.x * 0.07 - t * 0.035, t * 0.02, w.z * 0.26)).r;
	float b = texture(grain, vec3(w.x * 0.13 - t * 0.07, 0.5 + t * 0.03, w.z * 0.62)).g;
	float n = a * 0.55 + b * 0.45;
	vec3 mid = mix(dirty, clean, health);
	vec3 deep = mix(dirty_dark, clean_dark, health);
	vec3 col = mix(mid, deep, smoothstep(0.50, 0.53, n));
	col = mix(col, mid * 1.35 + 0.05, smoothstep(0.41, 0.385, n));
	// Bright slivers only appear once the river is well.
	col = mix(col, vec3(0.86, 0.98, 1.0), smoothstep(0.335, 0.320, n) * mix(0.15, 1.0, health));
	col = mix(col, vec3(0.80, 0.88, 1.0), frozen * 0.55);
	ALBEDO = col;
	ROUGHNESS = 1.0;
	SPECULAR = 0.0;
	EMISSION = col * 0.10;
}

void light() {
	DIFFUSE_LIGHT += smoothstep(0.1, 0.2, dot(NORMAL, LIGHT)) * ATTENUATION * LIGHT_COLOR / PI;
}
