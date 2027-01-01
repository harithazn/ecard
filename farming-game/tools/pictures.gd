extends SceneTree
## Draws the story pictures from the game's own models: city, photo, road and hill.
## godot --path . --script tools/pictures.gd        (needs a screen)

const SIZE := Vector2i(1280, 800)
var vp: SubViewport
var cam: Camera3D
var people := []


func _initialize() -> void:
	await process_frame
	var art: GDScript = load("res://src/game/art.gd")
	art.setup()
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path("res://pictures"))
	RenderingServer.global_shader_parameter_set("focus", Vector4.ZERO)
	RenderingServer.global_shader_parameter_set("ink_width", 0.0022)
	await _city(art)
	await _photo(art)
	await _road(art)
	await _hill(art)
	quit()


func _stage(sky: String, sun_col: String, sun: float, height: float, turn: float, amb: String, amb_e: float, night: float) -> void:
	vp = SubViewport.new()
	vp.size = SIZE
	vp.own_world_3d = true
	vp.msaa_3d = Viewport.MSAA_4X
	vp.render_target_update_mode = SubViewport.UPDATE_ALWAYS
	root.add_child(vp)
	var l := DirectionalLight3D.new()
	l.light_color = Color(sun_col)
	l.light_energy = sun
	l.rotation_degrees = Vector3(-height, turn, 0)
	l.shadow_enabled = true
	l.directional_shadow_mode = DirectionalLight3D.SHADOW_ORTHOGONAL
	l.directional_shadow_max_distance = 120
	vp.add_child(l)
	RenderingServer.global_shader_parameter_set("sun_dir", l.basis.z)
	var e := Environment.new()
	e.background_mode = Environment.BG_COLOR
	e.background_color = Color(sky)
	e.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color = Color(amb)
	e.ambient_light_energy = amb_e
	e.glow_enabled = true
	e.glow_intensity = 0.6
	e.glow_hdr_threshold = 1.0
	var w := WorldEnvironment.new()
	w.environment = e
	vp.add_child(w)
	cam = Camera3D.new()
	vp.add_child(cam)
	RenderingServer.global_shader_parameter_set("night", night)
	RenderingServer.global_shader_parameter_set("rim_light", Vector4(0.2, 0.8, 0.85, 0.5))


func _put(art: GDScript, id: String, p: Vector3, yaw := 0.0, k := 1.0) -> Node3D:
	var n: Node3D = art.model(id)
	n.position = p
	n.rotation.y = deg_to_rad(yaw)
	n.scale = Vector3.ONE * k
	vp.add_child(n)
	return n


## A drawn person, seen from in front or behind, standing square to this picture's camera.
func _person(id: String, p: Vector3, back: bool, mirror := 1.0, size := 1.0) -> Node3D:
	var a: Node3D = load("res://src/game/actor.gd").new()
	a.setup(id)
	a.position = p
	a.scale = Vector3.ONE * size
	a.stand.scale.y = 1.0
	people.append(a)
	vp.add_child(a)
	# Only after it joins the scene, which is when Godot would switch its movement on.
	a.set_process(false)
	a._show("B" if back else "F")
	a.paper.scale.x = mirror
	for m: MeshInstance3D in a.pieces:
		m.set_instance_shader_parameter("foot", p)
	return a


func _floor(cols: Array, map := "") -> ShaderMaterial:
	var m := ShaderMaterial.new()
	m.shader = load("res://shaders/ground.gdshader")
	m.set_shader_parameter("grain", Baker.grain_texture())
	if map == "":
		var img := Image.create(2, 2, false, Image.FORMAT_RGBA8)
		img.fill(Color(0, 0, 0, 0))
		m.set_shader_parameter("map", ImageTexture.create_from_image(img))
	else:
		m.set_shader_parameter("map", load(map))
	for i in cols.size():
		m.set_shader_parameter(["grass", "grass_dark", "grass_light", "path", "path_dark"][i], Color(cols[i] as String))
	var q := PlaneMesh.new()
	q.size = Vector2(240, 240)
	var n := MeshInstance3D.new()
	n.mesh = q
	n.material_override = m
	vp.add_child(n)
	return m


func _shoot(id: String, from: Vector3, to: Vector3, fov: float, frame := false) -> void:
	cam.fov = fov
	cam.position = from
	cam.look_at(to)
	cam.current = true
	var paint: ShaderMaterial = load("res://src/game/art.gd").cutout()
	paint.set_shader_parameter("camera_yaw", cam.rotation.y)
	paint.set_shader_parameter("squash", 1.0)
	for a: Node3D in people:
		a.stand.rotation.y = cam.rotation.y
	people.clear()
	for i in 3:
		await RenderingServer.frame_post_draw
	var img := vp.get_texture().get_image()
	img.convert(Image.FORMAT_RGB8)
	if frame:
		# An old print: pale border, a little faded, corners not quite true.
		for y in img.get_height():
			for x in img.get_width():
				var c := img.get_pixel(x, y)
				var g := c.get_luminance()
				img.set_pixel(x, y, c.lerp(Color(g * 1.08 + 0.10, g * 0.92 + 0.07, g * 0.70 + 0.05), 0.42))
		var page := Image.create(SIZE.x, SIZE.y, false, Image.FORMAT_RGB8)
		page.fill(Color("f3e6c8"))
		img.resize(SIZE.x - 110, SIZE.y - 150, Image.INTERPOLATE_LANCZOS)
		page.blit_rect(img, Rect2i(Vector2i.ZERO, img.get_size()), Vector2i(55, 50))
		img = page
	img.save_jpg("res://pictures/%s.jpg" % id, 0.86)
	vp.queue_free()
	await process_frame
	print("drew ", id)


func _city(art: GDScript) -> void:
	_stage("3c4c86", "cfdcff", 0.9, 40, -40, "5a68b8", 0.85, 1.0)
	_floor(["7f8cc0", "5a669c", "a0acd8"])
	# The same block over and over. That is the whole point of it.
	for x in range(-7, 8):
		for z in range(-9, 3):
			if x == 0:
				continue
			var k := MeshKit.new(Node3D.new(), 3)
			k.bare = true
			vp.add_child(k.root)
			k.root.position = Vector3(x * 4.6, 0, z * 5.4)
			var h := 11.0 + 5.0 * absf(sin(x * 2.3 + z * 1.1))
			k.box(Vector3(3.2, h, 3.2), "shell", MeshKit.at(Vector3(0, h * 0.5, 0)), 0.10)
			for f in int(h / 1.3):
				k.box(Vector3(2.7, 0.34, 0.06), "cyan_on" if (x * 7 + z * 3 + f) % 4 else "cloth_navy", MeshKit.at(Vector3(0, 1.1 + f * 1.3, 1.62)), 0.02, 0.4)
				k.box(Vector3(0.06, 0.34, 2.7), "cyan_on" if (x * 3 + z * 5 + f) % 3 else "cloth_navy", MeshKit.at(Vector3(1.62, 1.1 + f * 1.3, 0)), 0.02, 0.4)
	for p: Array in [[-2.6, 8.2, 6.0], [2.8, 9.6, 2.0], [0.4, 7.4, 9.0], [-1.0, 11.2, -4.0], [3.6, 7.0, 8.4]]:
		var k := MeshKit.new(Node3D.new(), 4)
		k.bare = true
		vp.add_child(k.root)
		k.root.position = Vector3(p[0], p[1] - 1.3, p[2])
		Folk._delivery_drone(k)
		for c: Node in k.root.get_children():
			if c is MeshInstance3D:
				c.visible = false
	_person("newcomer", Vector3(0.1, 0, 11.0), true)
	await _shoot("city", Vector3(0.9, 2.1, 19.5), Vector3(0.0, 4.6, 0), 42)


func _photo(art: GDScript) -> void:
	_stage("e8b070", "ffcf90", 1.5, 24, -46, "8a6a9a", 0.8, 0.0)
	_floor(["6aa850", "3c7a58", "b0c860"])
	_put(art, "cottage", Vector3(-2.6, 0, -3.5), 14)
	_put(art, "tractor", Vector3(2.5, 0, 0.2), 118)
	var f := _person("gardener", Vector3(0.1, 0, 1.3), false, 1.0, 1.25)
	f.joints.ArmL.node.rotation.z = 2.35
	for i in 9:
		_put(art, "crop_pumpkin_2" if i % 3 else "crop_corn_2", Vector3(-4.6 + i * 1.05, 0, 3.6 + 0.3 * (i % 2)), i * 40)
	for p: Array in [[-7.0, -6, 1.2], [-4.4, -9, 1.3], [1.2, -8.5, 1.35], [4.8, -6.5, 1.2], [7.6, -8.5, 1.4], [9.2, -4.0, 1.1]]:
		_put(art, "tree_2", Vector3(p[0], 0, p[1]), p[0] * 50, p[2])
	for x in range(-7, 8):
		_put(art, "fence", Vector3(x, 0, 5.0))
	await _shoot("photo", Vector3(3.2, 3.1, 13.0), Vector3(0.4, 1.35, 0), 34, true)


func _road(art: GDScript) -> void:
	_stage("8a7ab8", "ffd0a0", 1.3, 26, -60, "6a62b0", 0.85, 0.2)
	_floor(["4aa05a", "2a6a60", "86c45c", "c8a586", "84646a"], "res://baked/valley_map.png")
	_person("newcomer", Vector3(40.5, 0, 23.6), true, -1.0)
	_put(art, "cottage", Vector3(17, 0, 18.5))
	_put(art, "old_shed_closed", Vector3(10, 0, 18.5))
	_put(art, "street_lamp", Vector3(38.5, 0, 21.4))
	var r := RandomNumberGenerator.new()
	r.seed = 2
	for i in 60:
		var p := Vector3(r.randf_range(4, 44), 0, r.randf_range(2, 17) if i % 3 else r.randf_range(29, 40))
		_put(art, "pine_0" if i % 2 else "tree_0", p, r.randf() * 360, r.randf_range(0.9, 1.4))
	for i in 40:
		_put(art, "weed_%d" % (i % 2) if i % 3 else "tall_grass", Vector3(r.randf_range(8, 42), 0, r.randf_range(25.6, 30)), r.randf() * 360)
	await _shoot("road", Vector3(47.5, 3.4, 25.4), Vector3(28.0, 0.9, 21.6), 30)


func _hill(art: GDScript) -> void:
	_stage("3c2a66", "ff9a62", 0.85, 12, -128, "4a3c92", 0.72, 1.0)
	_floor(["3f7a58", "24504e", "74a050", "a07a70", "5c4458"])
	_person("robot", Vector3(-0.95, 0, 0), true)
	_person("newcomer", Vector3(0.75, 0, 0.1), true, -1.0)
	_put(art, "bench", Vector3(3.1, 0, 0.3), 180)
	_put(art, "petal_patch", Vector3(-2.6, 0, 0.6))
	_put(art, "petal_patch", Vector3(1.9, 0, 1.0), 90)
	_put(art, "boulder_1", Vector3(-5.4, 0, -0.6), 30, 0.8)
	# The village below, pushed down and away.
	var at := [["bakery_ok", -9, -20], ["workshop_ok", -3.5, -22], ["forge_ok", 2.5, -21], ["kitchen_ok", -7, -29], ["library_ok", -0.5, -31], ["market_people", 9, -25], ["cottage", 13, -33], ["garden_ok", 5, -33]]
	for a: Array in at:
		_put(art, a[0], Vector3(a[1], -0.02, a[2]), (a[1] as float) * -1.5)
		var l := OmniLight3D.new()
		l.position = Vector3(a[1], 1.4, a[2] + 2.6)
		l.light_color = Color("ffb050")
		l.light_energy = 2.2
		l.omni_range = 6.0
		vp.add_child(l)
	for i in 26:
		_put(art, "pine_1" if i % 3 else "tree_1", Vector3(-26 + i * 2.1, 0, -39 - 4 * (i % 3)), i * 50, 1.3)
	await _shoot("hill", Vector3(0.3, 4.6, 8.4), Vector3(0.2, 0.7, -9.0), 38)
