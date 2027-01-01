shader_type spatial;
render_mode unshaded, cull_disabled, depth_draw_never, shadows_disabled;

uniform vec3 tint : source_color = vec3(0.45, 0.95, 0.95);
uniform float body = 0.10;
varying vec3 v_local;

void vertex() {
	v_local = CUSTOM0.xyz;
}

void fragment() {
	float nv = abs(dot(NORMAL, VIEW));
	float d = v_local.x + v_local.y * 0.7 + v_local.z * 0.7;
	float streak = step(0.72, fract(d * 1.9)) * step(fract(d * 1.9), 0.90) + step(0.93, fract(d * 1.9)) * 0.7;
	float rim = smoothstep(0.42, 0.34, nv);
	ALBEDO = mix(tint, vec3(1.0), max(streak * 0.7, rim * 0.35));
	ALPHA = clamp(body + streak * 0.26 + rim * 0.45, 0.0, 1.0);
}
