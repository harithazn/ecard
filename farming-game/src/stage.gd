class_name Stage
extends RefCounted
## Shared lighting and camera, so the viewer, the sprites and the sheet all match.

## azimuth/elevation in degrees: [key, rim, fill], each [azimuth, elevation, colour, energy]
const MOODS := {
	"dusk": {"ambient": "4a3486", "ambient_energy": 0.54, "key": [-38, 44, "ffd9a0", 1.55], "rim": [152, 26, "35e0d8", 1.35], "fill": [88, 12, "ff4d8d", 0.42]},
	"portrait": {"ambient": "4a3486", "ambient_energy": 0.62, "key": [-8, 33, "ffdcaa", 1.50], "rim": [165, 28, "35e0d8", 1.35], "fill": [100, 12, "ff4d8d", 0.42]},
	"day": {"ambient": "6c64b8", "ambient_energy": 0.90, "key": [-40, 56, "fff1cf", 1.75], "rim": [150, 34, "8fe6ff", 0.80], "fill": [88, 14, "ffb86b", 0.30]},
	"night": {"ambient": "2b2a78", "ambient_energy": 0.62, "key": [-40, 50, "8fa0ff", 0.78], "rim": [152, 26, "35e0d8", 1.00], "fill": [88, 12, "c04dff", 0.28]},
}


static func lights(mood: String) -> Node3D:
	var m: Dictionary = MOODS[mood]
	var root := Node3D.new()
	root.name = "Lights"
	for id: String in ["key", "rim", "fill"]:
		var d: Array = m[id]
		var l := DirectionalLight3D.new()
		l.name = id
		l.rotation_degrees = Vector3(-d[1], d[0], 0)
		l.light_color = Color(d[2] as String)
		l.light_energy = d[3]
		l.shadow_enabled = id != "fill"
		l.directional_shadow_mode = DirectionalLight3D.SHADOW_ORTHOGONAL
		l.directional_shadow_max_distance = 30.0
		l.shadow_bias = 0.03
		l.shadow_normal_bias = 1.0
		root.add_child(l)
	var env := WorldEnvironment.new()
	env.name = "Env"
	var e := Environment.new()
	e.background_mode = Environment.BG_COLOR
	e.background_color = Color("140a24")
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Color(m.ambient as String)
	e.ambient_light_energy = m.ambient_energy
	e.ssao_enabled = true
	e.ssao_radius = 0.35
	e.ssao_intensity = 3.0
	e.ssao_power = 1.8
	e.ssao_light_affect = 0.25
	e.glow_enabled = true
	e.glow_intensity = 0.55
	e.glow_bloom = 0.0
	e.glow_hdr_threshold = 1.15
	e.glow_blend_mode = Environment.GLOW_BLEND_MODE_SCREEN
	env.environment = e
	root.add_child(env)
	return root


## Places the camera at the game angle and fits the whole item in a square frame.
static func frame(cam: Camera3D, item: Node3D, yaw := 32.0, pitch := 30.0, margin := 1.15) -> void:
	var view := Basis.from_euler(Vector3(deg_to_rad(-pitch), deg_to_rad(yaw), 0))
	var box := AABB()
	var first := true
	for mi: MeshInstance3D in item.find_children("*", "MeshInstance3D", true, false):
		if not mi.has_meta("mat"):
			continue
		var xf := Transform3D(view.inverse()) * _to_root(mi, item)
		for v: Vector3 in (mi.mesh as ArrayMesh).surface_get_arrays(0)[Mesh.ARRAY_VERTEX]:
			var p := xf * v
			if first:
				box.position = p
				first = false
			else:
				box = box.expand(p)
	var centre := view * box.get_center()
	var height := maxf(box.size.x, box.size.y) * margin
	cam.fov = 18.0
	var dist := height * 0.5 / tan(deg_to_rad(cam.fov * 0.5))
	cam.transform = Transform3D(view, centre + view.z * dist)
	cam.near = maxf(0.1, dist - 8.0)
	cam.far = dist + 12.0


static func _to_root(n: Node3D, item: Node3D) -> Transform3D:
	var xf := n.transform
	var p := n.get_parent() as Node3D
	while p != null and p != item:
		xf = p.transform * xf
		p = p.get_parent() as Node3D
	return xf
