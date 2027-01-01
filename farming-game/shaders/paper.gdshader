shader_type canvas_item;

uniform vec3 low : source_color = vec3(0.07, 0.035, 0.13);
uniform vec3 high : source_color = vec3(0.11, 0.06, 0.20);
uniform vec2 size = vec2(3840.0, 2560.0);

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
	vec2 p = UV * size / 420.0;
	vec2 q = vec2(p.x * 0.9 - p.y * 0.4, p.x * 0.4 + p.y * 0.9);
	float n = vn(q * vec2(0.7, 2.6)) * 0.6 + vn(q * vec2(2.0, 9.0)) * 0.4;
	COLOR = vec4(mix(low, high, smoothstep(0.50, 0.56, n) * 0.55 + smoothstep(0.64, 0.68, n) * 0.35), 1.0);
}
