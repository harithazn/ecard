shader_type spatial;
render_mode cull_disabled, specular_disabled, alpha_to_coverage;

// Drawn people in a modelled valley. Each part is a flat piece of one picture, standing upright and facing
// the camera. Light falls on the whole drawing evenly, because its own shading is already inked in.
uniform sampler2D picture : filter_linear_mipmap_anisotropic, repeat_disable;
uniform float camera_yaw = 0.5585;
uniform float squash = 0.7314;
uniform float lift = 0.16;
global uniform vec3 sun_dir;
instance uniform vec3 foot = vec3(0.0);

vec3 lin(vec3 c) {
#if CURRENT_RENDERER == RENDERER_COMPATIBILITY
	return c;
#else
	return pow(c, vec3(2.2));
#endif
}

void vertex() {
	// The browser renderer does not say when it is drawing shadows, but only the sun sees without perspective.
	if (IN_SHADOW_PASS || PROJECTION_MATRIX[3][3] > 0.5) {
		// Turn to face the sun, so the shadow on the ground is the whole figure and not a thin slice of it.
		vec3 w = (MODEL_MATRIX * vec4(VERTEX, 1.0)).xyz - foot;
		vec3 right = vec3(cos(camera_yaw), 0.0, -sin(camera_yaw));
		vec2 s = normalize(sun_dir.xz + vec2(1e-5));
		vec3 across = vec3(s.y, 0.0, -s.x);
		across *= dot(across, right) < 0.0 ? -1.0 : 1.0;
		vec3 p = foot + across * dot(w, right) + vec3(0.0, w.y * squash, 0.0);
		VERTEX = (inverse(MODEL_MATRIX) * vec4(p, 1.0)).xyz;
		POSITION = PROJECTION_MATRIX * MODELVIEW_MATRIX * vec4(VERTEX, 1.0);
	} else {
		// Drawn in its own place, but lit as if it stood a step nearer the sun, or everybody would be in their own shadow.
		POSITION = PROJECTION_MATRIX * MODELVIEW_MATRIX * vec4(VERTEX, 1.0);
		VERTEX += (inverse(MODEL_MATRIX) * vec4(sun_dir * 0.85, 0.0)).xyz;
	}
}

void fragment() {
	vec4 c = texture(picture, UV);
	ALPHA = c.a;
	ALPHA_SCISSOR_THRESHOLD = 0.30;
	ALPHA_ANTIALIASING_EDGE = 0.45;
	ALPHA_TEXTURE_COORDINATE = UV * vec2(textureSize(picture, 0));
	ALBEDO = lin(c.rgb);
	// People carry a little light of their own, so the eye finds them first, even in a shadow.
	EMISSION = ALBEDO * lift;
	ROUGHNESS = 1.0;
	NORMAL = normalize((VIEW_MATRIX * vec4(0.0, 1.0, 0.0, 0.0)).xyz);
}

void light() {
	float a = LIGHT_IS_DIRECTIONAL ? smoothstep(0.35, 0.60, ATTENUATION) * 1.02 : ATTENUATION * 0.9;
	DIFFUSE_LIGHT += a * LIGHT_COLOR / PI;
}
