shader_type canvas_item;

uniform vec3 ink : source_color = vec3(0.028, 0.012, 0.045);
uniform float width = 7.0;

// Heavy outer contour around the whole item. Soft glows stay unlined.
void fragment() {
	vec4 c = texture(TEXTURE, UV);
	float a = c.a > 0.95 ? 1.0 : 0.0;
	for (int i = 0; i < 12 && a < 0.99; i++) {
		float t = float(i) * TAU / 12.0;
		a = max(a, smoothstep(0.75, 0.95, textureLod(TEXTURE, UV + vec2(cos(t), sin(t)) * width * TEXTURE_PIXEL_SIZE, 0.0).a));
	}
	float out_a = max(c.a, a);
	COLOR = vec4(mix(ink, c.rgb, c.a / max(out_a, 1e-4)), out_a);
}
