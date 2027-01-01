shader_type spatial;
render_mode unshaded, cull_front, shadows_disabled;

uniform vec3 ink : source_color = vec3(0.035, 0.016, 0.055);
global uniform float ink_width;
global uniform float wind;
global uniform vec4 focus;

varying vec3 v_world;
varying float v_front;

void vertex() {
	vec3 w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	float s = COLOR.a * wind;
	VERTEX.x += s * (sin(TIME * 1.7 + w.x * 0.9 + w.z * 0.7) * 0.07 + sin(TIME * 4.3 + w.z * 2.1) * 0.02);
	VERTEX.z += s * cos(TIME * 1.3 + w.x * 0.6) * 0.04;
	v_world = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz;
	v_front = dot(MODEL_MATRIX[3].xz - focus.xz, normalize(CAMERA_POSITION_WORLD.xz - focus.xz));
	vec4 clip = PROJECTION_MATRIX * MODELVIEW_MATRIX * vec4(VERTEX, 1.0);
	vec3 n = normalize((MODELVIEW_MATRIX * vec4(NORMAL, 0.0)).xyz);
	float aspect = VIEWPORT_SIZE.x / VIEWPORT_SIZE.y;
	vec2 dir = normalize(vec2((PROJECTION_MATRIX * vec4(n, 0.0)).x * aspect, (PROJECTION_MATRIX * vec4(n, 0.0)).y) + 1e-5);
	float wob = sin(VERTEX.x * 7.0 + VERTEX.y * 5.0) * sin(VERTEX.z * 6.0 + VERTEX.y * 9.0);
	clip.xy += vec2(dir.x / aspect, dir.y) * ink_width * (1.0 + 0.4 * wob) * COLOR.r * 2.0 * clip.w;
	POSITION = IN_SHADOW_PASS ? vec4(0.0, 0.0, -2.0, 1.0) : clip;
}

void fragment() {
	// Anything whose foot is nearer the camera than the player opens up, so nobody gets lost behind a tree.
	vec3 to_cam = normalize(CAMERA_POSITION_WORLD - focus.xyz);
	vec3 off = v_world - focus.xyz;
	if (focus.w > 0.5 && v_front > 0.25 && v_world.y > 0.04 && length(off - to_cam * dot(off, to_cam)) < 1.48 + 0.08 * sin(v_world.y * 9.0 + v_world.x * 7.0)) {
		if (!IN_SHADOW_PASS) {
			discard;
		}
	}
	ALBEDO = ink;
}
