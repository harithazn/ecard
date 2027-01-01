extends SceneTree
## Takes one view of the farm apart for tools/styles/paint.py: finished picture, flat colour, light,
## surface direction, distance, and which object is which.
## godot --path . --fixed-fps 30 --resolution 1920x1080 --script tools/styles/passes.gd -- out-folder flat-cast-folder

var M: Node
var G: Node
var out := ""
var codes := {}


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	out = a[0]
	await process_frame
	G = root.get_node("Game")
	M = load("res://scenes/game.tscn").instantiate()
	root.add_child(M)
	while not M.title_cam:
		await process_frame
	while M.ui.curtain.color.a > 0.02:
		await process_frame
	await _stage()
	await _shot("now")
	var env: Environment = M.world.env
	env.glow_enabled = false
	env.tonemap_mode = Environment.TONE_MAPPER_LINEAR
	env.adjustment_enabled = false
	root.msaa_3d = Viewport.MSAA_DISABLED
	# The same people without their ink.
	var art: GDScript = load("res://src/game/art.gd")
	var img := Image.load_from_file(a[1] + "/cast.png")
	img.generate_mipmaps()
	art._cast = JSON.parse_string(FileAccess.get_file_as_string(a[1] + "/cast.json"))
	art._cut.clear()
	art.cutout().set_shader_parameter("picture", ImageTexture.create_from_image(img))
	for who: Node3D in _people():
		var v: String = who.view
		who.view = ""
		who._show(v)
		if who.held_id != "":
			var h: String = who.held_id
			who.hold("")
			who.hold(h)
		for m: MeshInstance3D in who.pieces:
			m.set_instance_shader_parameter("foot", who.global_position)
	await process_frame
	for p: String in ["base", "normal", "id", "depth"]:
		_rewrite(p)
		await _shot(p)
	env.ambient_light_energy = 0.0
	for l: Node in M.world.find_children("*", "Light3D", true, false):
		(l as Light3D).visible = l == M.world.sun
	M.world.sun.light_color = Color.WHITE
	M.world.sun.light_energy = 1.0
	_rewrite("light")
	await _shot("light")
	quit()


func _people() -> Array:
	var all := [M.world.hero.actor]
	for w: String in M.world.people:
		all.append(M.world.people[w].node)
	for x: Dictionary in M.world.animals:
		all.append(x.node)
	return all


func _stage() -> void:
	G.new_game(8, "Newcomer", "Lantern Farm", 4)
	G.S.flags = {"robot_awake": true, "found_robot": true}
	for q: String in Story.QUESTS:
		G.S.quests[q] = "done"
	G.S.rebuilt["bakery"] = 1
	G.S.npcs["baker"] = {"h": 420, "talked": true, "gift": true, "scenes": {}, "met": true}
	G.S.day = 9
	G.S.min = 640.0
	G.S.animals = [{"kind": "hen"}, {"kind": "hen"}, {"kind": "goat"}]
	for k: String in G.S.nodes.keys():
		var t := ValleyMap.unkey(k)
		if Rect2i(9, 20, 20, 14).has_point(t) or G.S.nodes[k].t == "ivy":
			G.S.nodes.erase(k)
	G.S.nodes[ValleyMap.key(Vector2i(10, 24))] = {"t": "tree", "hp": 9}
	G.S.nodes[ValleyMap.key(Vector2i(23, 24))] = {"t": "rock", "hp": 3}
	G.S.nodes[ValleyMap.key(Vector2i(24, 28))] = {"t": "tree", "hp": 9}
	var crops := ["tomato", "cabbage", "strawberry", "purple_tomato", "carrot", "tomato", "cabbage"]
	for i in 7:
		for z in 2:
			G.S.soil[ValleyMap.key(Vector2i(12 + i, 25 + z))] = {"w": z == 1, "c": crops[(i + z * 3) % 7], "g": 99, "f": 0}
	await M._start_playing()
	M.ui.root.visible = false
	var w: Node3D = M.world
	w.hero.place_at(Vector2(16.4, 23.9))
	w.hero.zoom = 9.0
	w.hero.shown_zoom = 9.0
	for i in 20:
		await process_frame
	w.hero.actor.hold("hoe")
	w.hero.actor.look_towards(Vector2(1, -0.4))
	w.people.baker.node.position = Vector3(18.3, 0, 22.9)
	w.people.baker.node.look_towards(Vector2(-1, 0.6))
	w.people.robot.node.position = Vector3(12.4, 0, 22.7)
	w.people.robot.node.look_towards(Vector2(1, 0.3))
	for i in 3:
		w.animals[i].node.position = [Vector3(20.3, 0, 23.9), Vector3(21.2, 0, 22.9), Vector3(20.2, 0, 26.2)][i]
		w.animals[i].wait = 99.0
		w.animals[i].node.look_towards([Vector2(-1, 0.2), Vector2(1, 0.3), Vector2(-1, 0)][i])
	for n: Node in w.find_children("*", "CPUParticles3D", true, false):
		n.queue_free()
	for c: Dictionary in w.critters:
		if c.node:
			c.node.visible = false
	w.process_mode = Node.PROCESS_MODE_ALWAYS
	for i in 14:
		await process_frame
	w.hero.place_at(Vector2(16.4, 23.9))
	w.hero.look = Vector3(17.0, 0, 23.6)
	w.hero.set_process(false)
	var b: Basis = w.hero.cam.global_transform.basis
	w.hero.cam.global_position = Vector3(16.9, 0.7, 22.9) + b.z * (9.0 * 0.5 / tan(deg_to_rad(9.0)))
	RenderingServer.global_shader_parameter_set("focus", Vector4(0, 0, 0, 0))
	RenderingServer.global_shader_parameter_set("wind", 0.0)
	w.set_process(false)
	for n: Node in _people():
		n.set_process(false)
	if w.get("cursor"):
		w.cursor.visible = false
	await process_frame


func _shot(id: String) -> void:
	for i in 3:
		await RenderingServer.frame_post_draw
	root.get_texture().get_image().save_png("%s/%s.png" % [out, id])
	print("took ", id)


const SRGB := "\nvec3 enc(vec3 c) { return pow(clamp(c, 0.0, 1.0), vec3(2.2)); }\n"


func _rewrite(p: String) -> void:
	var say := {
		"ink_world": {"base": "ALBEDO = enc(b0.rgb * (0.94 + 0.12 * v_rand) + b0.a * 0.1);", "normal": "ALBEDO = enc(wn * 0.5 + 0.5);",
			"id": "ALBEDO = enc(vec3(fract(sin(dot(MODEL_MATRIX[3].xz, vec2(12.99, 78.23))) * 437.5) * 0.9 + 0.1, float(v_row) / 255.0, v_rand));"},
		"ground": {"base": "vec3 f = mix(grass, mix(grass_dark, earth, 0.45), step(0.48, m.b) * 0.55); f = mix(f, earth, step(0.485, m.g)); f = mix(f, path, step(0.495, m.r)); ALBEDO = pow(f, vec3(1.0));",
			"normal": "ALBEDO = enc(vec3(0.5, 1.0, 0.5));", "id": "ALBEDO = enc(vec3(0.0, step(0.495, m.r) * 0.5 + step(0.485, m.g) * 0.25, 0.0));"},
		"cutout": {"base": "ALBEDO = enc(c.rgb); EMISSION = vec3(0.0);", "normal": "ALBEDO = enc(vec3(0.62, 0.72, 0.85)); EMISSION = vec3(0.0);",
			"id": "ALBEDO = enc(vec3(fract(sin(dot(round(w_foot.xz * 8.0), vec2(12.99, 78.23))) * 437.5) * 0.9 + 0.1, 1.0, 0.5)); EMISSION = vec3(0.0);"},
	}
	var deep := "{ float q = clamp((-VERTEX.z - 14.0) / 40.0, 0.0, 0.9999) * 255.0; ALBEDO = enc(vec3(floor(q) / 255.0, fract(q), 0.0)); }"
	for n: Node in M.world.find_children("*", "GeometryInstance3D", true, false):
		var g := n as GeometryInstance3D
		var mats := [g.material_override]
		if g is MeshInstance3D and g.mesh:
			for i in g.mesh.get_surface_count():
				mats.append(g.mesh.surface_get_material(i))
				mats.append(g.get_surface_override_material(i))
		if g is MultiMeshInstance3D and g.multimesh and g.multimesh.mesh:
			for i in g.multimesh.mesh.get_surface_count():
				mats.append(g.multimesh.mesh.surface_get_material(i))
		for m: Variant in mats:
			if m is ShaderMaterial:
				var s: Shader = m.shader
				var id := s.resource_path.get_file().get_basename()
				if id != "":
					codes[id] = [s, codes[id][1] if codes.has(id) else s.code]
	for id: String in codes:
		var c: String = codes[id][1]
		if id in ["ink_line_world", "glass"]:
			codes[id][0].code = c.replace("void fragment() {", "void fragment() {\n	discard;")
			continue
		if not say.has(id):
			continue
		c = c.replace("void vertex() {", SRGB + "varying vec3 w_foot;\nvoid vertex() {\n	w_foot = %s;" % ("foot" if id == "cutout" else "vec3(0.0)"))
		var extra := "	ROUGHNESS = 1.0;\n"
		if p == "light":
			extra += "	ALBEDO = vec3(1.0);\n	EMISSION = vec3(0.0);\n"
			var l := c.find("void light()")
			c = c.substr(0, l) + "void light() {\n	DIFFUSE_LIGHT += %s * ATTENUATION * LIGHT_COLOR / PI;\n}\n" % ("1.0" if id == "cutout" else "max(dot(NORMAL, LIGHT), 0.0)")
		else:
			var l := c.find("void light()")
			c = c.substr(0, l) if l > 0 else c
			c = c.replace("render_mode cull_back", "render_mode cull_back, unshaded").replace("specular_disabled, alpha_to_coverage", "unshaded").replace("	ALPHA_ANTIALIASING_EDGE = 0.45;\n	ALPHA_TEXTURE_COORDINATE = UV * vec2(textureSize(picture, 0));\n", "")
			extra += "	" + (deep if p == "depth" else str(say[id][p])) + "\n	EMISSION = vec3(0.0);\n"
		var close := c.find("\n}\n", c.find("void fragment()"))
		c = c.substr(0, close) + "\n" + extra + c.substr(close)
		codes[id][0].code = c
