shader_type spatial;
render_mode unshaded, depth_draw_never, cull_disabled, shadows_disabled;

uniform vec3 tint : source_color = vec3(1.0, 0.6, 0.2);
uniform float strength = 1.0;

// Stepped rings instead of a smooth falloff, so the glow matches the flat paint.
void fragment() {
	vec2 d = UV * 2.0 - 1.0;
	float r = length(d) + 0.025 * sin(atan(d.y, d.x) * 7.0);
	float a = step(r, 0.94) * 0.07 + step(r, 0.66) * 0.10 + step(r, 0.40) * 0.20;
	ALBEDO = tint;
	ALPHA = clamp(a * strength, 0.0, 1.0);
}
