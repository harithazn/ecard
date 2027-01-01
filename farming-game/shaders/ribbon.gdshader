shader_type canvas_item;

uniform vec3 tone : source_color = vec3(0.7, 0.3, 0.2);
uniform float seed = 1.0;

float hash(vec2 p) {
	vec3 q = fract(p.xyx * 0.1031);
	q += dot(q, q.yzx + 33.33);
	return fract((q.x + q.y) * q.z);
}

float vn(vec2 x) {
	vec2 i = floor(x);
	vec2 f = fract(x);
	f = f * f * (3.0 - 2.0 * f);
	return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y);
}

void fragment() {
	float bristle = vn(vec2(UV.x * 5.0 + seed * 7.0, UV.y * 15.0 + seed));
	float y = abs(UV.y - 0.5 + 0.05 * sin(UV.x * 5.0 + seed)) * 2.0;
	float a = step(y + bristle * 0.16, 0.90);
	a *= step(bristle * 0.06, UV.x) * step(UV.x + bristle * 0.34, 1.0);
	float dark = step(0.62, vn(vec2(UV.x * 3.0 + seed * 3.0, UV.y * 20.0)));
	COLOR = vec4(mix(tone, tone * 0.72, dark), a);
}
