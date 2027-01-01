shader_type canvas_item;

uniform vec3 tone : source_color = vec3(0.1, 0.5, 0.5);
uniform vec3 deep : source_color = vec3(0.05, 0.2, 0.3);
uniform float seed = 0.0;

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

// Broad diagonal strokes that run dry at both ends.
void fragment() {
	vec2 p = UV * 2.0 - 1.0;
	float c = cos(0.42);
	float s = sin(0.42);
	p = vec2(c * p.x - s * p.y, s * p.x + c * p.y);
	float mask = 0.0;
	float tonal = 0.0;
	for (int i = 0; i < 5; i++) {
		float fi = float(i);
		float y = p.y - (-0.62 + fi * 0.29) + 0.05 * sin(p.x * 2.6 + fi * 1.7 + seed);
		float bristle = vn(vec2(p.x * 1.6 + seed + fi * 3.0, (p.y + fi) * 46.0));
		float len = 0.86 + 0.18 * hash(vec2(fi, seed)) - 0.34 * abs(fi - 1.6) * 0.5;
		float off = (hash(vec2(seed, fi + 4.0)) - 0.5) * 0.24;
		float end = smoothstep(len + 0.02, len - 0.16, abs(p.x - off) + bristle * 0.24);
		float side = smoothstep(0.185, 0.165, abs(y) + bristle * 0.035);
		float m = step(0.5, end * side);
		mask = max(mask, m);
		tonal += m * (bristle * 0.7 + 0.3 * vn(p * 5.0 + seed));
	}
	float t = step(0.44, fract(tonal) * 0.75 + 0.28 * (0.6 - p.y));
	COLOR = vec4(mix(deep, tone, t), mask);
}
