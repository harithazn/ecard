shader_type spatial;
render_mode unshaded, cull_front, shadows_disabled, fog_disabled;

uniform vec3 ink : source_color = vec3(0.035, 0.016, 0.055);
uniform float width = 0.0052;

// Inverted hull with a hand-inked wobble. Width is a share of view height, so it holds at any zoom.
void vertex() {
	vec4 clip = PROJECTION_MATRIX * MODELVIEW_MATRIX * vec4(VERTEX, 1.0);
	vec3 n = normalize((MODELVIEW_MATRIX * vec4(NORMAL, 0.0)).xyz);
	vec2 dir = (PROJECTION_MATRIX * vec4(n, 0.0)).xy;
	float aspect = VIEWPORT_SIZE.x / VIEWPORT_SIZE.y;
	dir = normalize(vec2(dir.x * aspect, dir.y) + 1e-5);
	float wob = sin(VERTEX.x * 7.0 + VERTEX.y * 5.0) * sin(VERTEX.z * 6.0 + VERTEX.y * 9.0);
	float w = width * (1.0 + 0.45 * wob) * COLOR.r;
	clip.xy += vec2(dir.x / aspect, dir.y) * w * 2.0 * clip.w;
	// The shell must not cast: seen from the light it would swell and shade the model it wraps.
	POSITION = IN_SHADOW_PASS ? vec4(0.0, 0.0, -2.0, 1.0) : clip;
}

void fragment() {
	ALBEDO = ink;
}
