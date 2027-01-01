class_name World
extends Node3D
## The valley you walk around in. Reads everything from Game.S and shows it; never keeps rules of its own.

const CHUNK := Vector2i(14, 12)
const NIGHT_LIGHTS := 7
## minute: [sun colour, sun strength, sun height, sun turn, ambient colour, ambient strength, sky, night 0..1, rim strength]
const DAYLIGHT := [
	[310, "6f86ff", 0.42, 46, -40, "3a3a92", 0.66, "141233", 1.0, 0.45],
	[362, "ffc39a", 1.18, 32, -48, "7466b4", 0.84, "6a5484", 0.30, 0.50],
	[450, "ffe2b0", 1.26, 38, -52, "6a66b4", 0.80, "7a78a8", 0.0, 0.45],
	[720, "ffeec8", 1.34, 56, -34, "6f70bc", 0.80, "86a0c0", 0.0, 0.35],
	[990, "ffe0a0", 1.32, 44, -18, "6a5cae", 0.80, "8a7898", 0.0, 0.50],
	[1110, "ff9a62", 1.15, 27, -6, "5a4296", 0.72, "6a3c68", 0.30, 0.75],
	[1185, "b07aff", 0.55, 32, -20, "40368c", 0.66, "2c1c4c", 0.85, 0.60],
	[1260, "6f86ff", 0.42, 46, -40, "34368e", 0.66, "141233", 1.0, 0.45],
]
const GRASS := [
	["4aa05a", "2a6a60", "86c45c", "c8a586", "84646a"],
	["569e48", "286a54", "a8c052", "d2ac7c", "8a665c"],
	["bc8c40", "7c4c48", "e6b450", "bc937a", "705060"],
	["dfe6fb", "98a4da", "ffffff", "b0a8cc", "6a628e"],
]

var hero: Hero
var main: Node
var sun := DirectionalLight3D.new()
var env := Environment.new()
var env_node := WorldEnvironment.new()
var ground_mat := ShaderMaterial.new()
var river_mat := ShaderMaterial.new()
var people := {}
var animals := []
var shown := {"nodes": {}, "soil": {}, "crops": {}, "objs": {}}
var buildings := {}
var markers := {}
var decor := Node3D.new()
var tufts := Node3D.new()
var cursor := MeshInstance3D.new()
var lights: Array[OmniLight3D] = []
var light_spots: Array[Vector3] = []
var smoke: Array[CPUParticles3D] = []
var paths := AStarGrid2D.new()
var weather_fx: CPUParticles3D
var season_shown := -1
var critters := []
var lantern := OmniLight3D.new()
var night := 0.0
var _slow := 0.0
var _robot_hidden := false
var hunt := {}
var dressing: Node3D
var dressed_for := ""


func _ready() -> void:
	Art.setup()
	_sky()
	_ground()
	add_child(decor)
	add_child(tufts)
	_fixed_things()
	_cursor()
	for i in NIGHT_LIGHTS:
		var l := OmniLight3D.new()
		l.light_color = Color("ffad4a")
		l.omni_range = 5.2
		l.omni_attenuation = 1.1
		l.visible = false
		add_child(l)
		lights.append(l)
	hero = Hero.new()
	hero.level = self
	add_child(hero)
	lantern.light_color = Color("ffc88a")
	lantern.omni_range = 4.2
	lantern.position = Vector3(0.5, 1.9, 0.9)
	hero.add_child(lantern)
	paths.region = Rect2i(0, 0, ValleyMap.W, ValleyMap.H)
	paths.diagonal_mode = AStarGrid2D.DIAGONAL_MODE_ONLY_IF_NO_OBSTACLES
	paths.update()
	Game.changed.connect(_on_changed)
	refresh_all()


func refresh_all() -> void:
	_season()
	sync_village()
	sync_nodes()
	sync_soil()
	sync_objs()
	sync_animals()
	_block_paths()
	sync_people(true)
	hero.place_at(Vector2(Game.S.pos[0], Game.S.pos[1]))
	show_held()
	_weather()
	_daylight(0.0)


func _on_changed(what: String) -> void:
	match what:
		"nodes": sync_nodes()
		"soil": sync_soil()
		"objs": sync_objs()
		"animals": sync_animals()
		"village", "river", "flags":
			sync_village()
		"clock", "quests", "hearts":
			sync_people(false)
		"bag", "tools": show_held()


# Looks ------------------------------------------------------------------------

func _sky() -> void:
	sun.shadow_enabled = true
	sun.directional_shadow_mode = DirectionalLight3D.SHADOW_ORTHOGONAL
	sun.directional_shadow_max_distance = 62.0
	sun.shadow_bias = 0.04
	sun.shadow_normal_bias = 1.2
	sun.light_cull_mask = 0xFFFFF
	add_child(sun)
	env.background_mode = Environment.BG_COLOR
	env.tonemap_exposure = Art.exposure
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.glow_enabled = true
	env.glow_intensity = 0.5
	env.glow_bloom = 0.0
	env.glow_hdr_threshold = 1.05
	env.glow_blend_mode = Environment.GLOW_BLEND_MODE_SCREEN
	env_node.environment = env
	add_child(env_node)


static func map_image() -> Image:
	## Four samples per tile. R path, G farm earth, B woodland, A water.
	var s := 4
	var img := Image.create(ValleyMap.W * s, ValleyMap.H * s, false, Image.FORMAT_RGBA8)
	for y in img.get_height():
		for x in img.get_width():
			var p := Vector2((x + 0.5) / s, (y + 0.5) / s)
			var t := Vector2i(p)
			var wood := 0.0
			for r: Rect2i in [ValleyMap.WOODS, Rect2i(4, 42, 30, 6), Rect2i(50, 36, 30, 10)]:
				if r.has_point(t):
					wood = 0.75
			if t.x < 4 or t.y < 4 or t.x > ValleyMap.W - 5:
				wood = 1.0
			var water := 0.0
			var edge := ValleyMap.RIVER_TOP + 0.7 * sin(p.x * 0.21) + 0.35 * sin(p.x * 0.57 + 1.3)
			water = clampf((p.y - edge) * 0.9 + 0.5, 0.0, 1.0)
			img.set_pixel(x, y, Color(1.0 if ValleyMap.on_path(t) else 0.0, 0.0, wood, water))
	# Soften, so the shader has a slope to draw its wobbly edge on.
	var small := img.duplicate() as Image
	small.resize(ValleyMap.W * 2, ValleyMap.H * 2, Image.INTERPOLATE_BILINEAR)
	small.resize(ValleyMap.W * s, ValleyMap.H * s, Image.INTERPOLATE_CUBIC)
	return small


func _ground() -> void:
	ground_mat.shader = preload("res://shaders/ground.gdshader")
	var grain := Baker.grain_texture()
	ground_mat.set_shader_parameter("grain", grain)
	ground_mat.set_shader_parameter("map", load("res://baked/valley_map.png"))
	ground_mat.set_shader_parameter("map_size", Vector2(ValleyMap.W, ValleyMap.H))
	river_mat.shader = preload("res://shaders/river.gdshader")
	river_mat.set_shader_parameter("grain", grain)
	# In pieces, because a surface can only take so many lamps at once.
	for cx in range(-1, 7):
		for cz in range(-1, 6):
			var m := MeshInstance3D.new()
			var q := PlaneMesh.new()
			q.size = Vector2(CHUNK)
			m.mesh = q
			m.material_override = ground_mat
			m.position = Vector3((cx + 0.5) * CHUNK.x, 0, (cz + 0.5) * CHUNK.y)
			m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			add_child(m)
	for i in 8:
		var r := MeshInstance3D.new()
		var q := PlaneMesh.new()
		q.size = Vector2(14, 26)
		r.mesh = q
		r.material_override = river_mat
		r.position = Vector3(-7 + i * 14, -0.30, 59.5)
		r.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		add_child(r)


func put(id: String, x: float, z: float, yaw := 0.0, size := 1.0, parent: Node = null) -> Node3D:
	var n := Art.model(id)
	n.position = Vector3(x, 0, z)
	n.rotation.y = deg_to_rad(yaw)
	n.scale = Vector3.ONE * size
	(parent if parent else decor).add_child(n)
	return n


func _fixed_things() -> void:
	for f: String in ValleyMap.FIXTURES:
		var t: Vector2i = ValleyMap.FIXTURES[f]
		var id: String = "street_lamp" if f.begins_with("lamp") else ("bench" if f.begins_with("bench") else f)
		put(id, t.x + 0.5, t.y + 0.5, 90.0 if f == "bench_a" else (90.0 if f == "bench_b" else 0.0))
	var j := ValleyMap.JETTY
	put("jetty", j.position.x + 1.0, j.position.y + 2.5)
	# Edge of the valley: boulders and dark pines, so the map ends in something rather than nothing.
	var r := RandomNumberGenerator.new()
	r.seed = 11
	for x in range(0, ValleyMap.W, 2):
		put("boulder_%d" % (x / 2 % 2), x + r.randf(), 1.6 + r.randf() * 0.5, r.randf() * 360, r.randf_range(0.95, 1.3))
		put("pine_1", x + r.randf() * 1.5, -0.6 - r.randf() * 2.0, r.randf() * 360, r.randf_range(0.95, 1.35)).add_to_group("pines")
	for z in range(3, 48, 2):
		for side: float in [1.4, ValleyMap.W - 1.4]:
			if r.randf() < 0.55:
				put("boulder_%d" % (z / 2 % 2), side + r.randf_range(-0.3, 0.3), z + r.randf(), r.randf() * 360, r.randf_range(0.8, 1.15))
			else:
				put("pine_1", side + r.randf_range(-0.5, 0.5), z + r.randf(), r.randf() * 360, r.randf_range(0.9, 1.25)).add_to_group("pines")
			put("pine_1", side + signf(side - 20.0) * (1.8 + r.randf()), z + r.randf(), r.randf() * 360, r.randf_range(0.95, 1.3)).add_to_group("pines")
	for x in range(1, ValleyMap.W, 1):
		var top := ValleyMap.RIVER_TOP + 0.7 * sin(x * 0.21) + 0.35 * sin(x * 0.57 + 1.3)
		if absf(x - 45.0) > 2.5 and r.randf() < 0.34:
			put("reeds", x + r.randf(), top + 0.35, r.randf() * 360, r.randf_range(0.8, 1.1))
		if r.randf() < 0.10:
			put("lily", x + r.randf(), top + 2.0 + r.randf() * 4.0, r.randf() * 360).position.y = -0.24
	for p: Array in [[55.0, 21.9], [60.2, 21.9], [55.0, 28.3], [60.0, 28.3], [47.0, 25.6], [67.2, 24.4], [41.8, 7.6], [47.6, 9.4], [36.2, 21.3], [72.6, 20.4]]:
		put("petal_patch", p[0], p[1], r.randf() * 360)
	for p: Array in [[51.7, 16.2], [58.8, 16.4], [66.2, 16.6], [51.8, 30.4], [58.6, 30.2], [65.8, 30.6], [20.4, 18.2], [13.4, 18.4], [44.4, 33.6], [36.6, 46.2]]:
		put("bush", p[0], p[1], r.randf() * 360, r.randf_range(0.9, 1.3))
	for x in range(5, 33):
		if x < 15 or x > 18:
			put("fence", x + 0.5, 42.35)
	for z in range(25, 42):
		put("fence", 33.4, z + 0.5, 90)


func _season() -> void:
	var s: int = Game.season()
	if s == season_shown:
		return
	season_shown = s
	var g: Array = GRASS[s]
	for i in 5:
		ground_mat.set_shader_parameter(["grass", "grass_dark", "grass_light", "path", "path_dark"][i], Color(g[i] as String))
	river_mat.set_shader_parameter("frozen", 0.45 if s == 3 else 0.0)
	for n: Node in get_tree().get_nodes_in_group("pines"):
		_swap_mesh(n, "pine_%d" % s)
	for k: String in shown.nodes.keys():
		shown.nodes[k].node.queue_free()
	shown.nodes = {}
	for c: Node in tufts.get_children():
		c.queue_free()
	# Little grass everywhere, drawn in one go per patch of ground.
	var r := RandomNumberGenerator.new()
	r.seed = 5
	var mesh := Art.mesh("tuft_%d" % s)
	for cx in 6:
		for cz in 5:
			var mm := MultiMesh.new()
			mm.transform_format = MultiMesh.TRANSFORM_3D
			mm.mesh = mesh
			var spots := []
			for i in 95:
				var p := Vector2((cx + r.randf()) * 14.0, (cz + r.randf()) * 10.0)
				var t := Vector2i(p)
				if ValleyMap.on_path(t) or ValleyMap.solid(t, {"coop": true}) or ValleyMap.is_water(p.x, p.y + 0.8) or ValleyMap.FARM.has_point(t) and r.randf() < 0.55:
					continue
				spots.append(Transform3D(Basis(Vector3.UP, r.randf() * TAU).scaled(Vector3.ONE * r.randf_range(0.7, 1.35)), Vector3(p.x, 0, p.y)))
			mm.instance_count = spots.size()
			for i in spots.size():
				mm.set_instance_transform(i, spots[i])
			var mi := MultiMeshInstance3D.new()
			mi.multimesh = mm
			mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			tufts.add_child(mi)


func _swap_mesh(n: Node, id: String) -> void:
	var fresh := Art.model(id)
	for part: String in ["Mesh", "Ink"]:
		(n.get_node(part) as MeshInstance3D).mesh = (fresh.get_node(part) as MeshInstance3D).mesh
	fresh.free()


func _daylight(_delta: float) -> void:
	var m: float = Game.S.min
	var a: Array = DAYLIGHT[0]
	var b: Array = DAYLIGHT[DAYLIGHT.size() - 1]
	if m >= b[0]:
		a = b
	else:
		for i in DAYLIGHT.size() - 1:
			if m >= DAYLIGHT[i][0] and m < DAYLIGHT[i + 1][0]:
				a = DAYLIGHT[i]
				b = DAYLIGHT[i + 1]
	var k := 0.0 if a[0] == b[0] else smoothstep(0.0, 1.0, (m - a[0]) / float(b[0] - a[0]))
	var wet: float = 0.62 if Game.S.weather != "sun" else 1.0
	sun.light_color = Color(a[1]).lerp(Color(b[1]), k).lerp(Color("a8b4e0"), 0.0 if wet == 1.0 else 0.55)
	sun.light_energy = lerpf(a[2], b[2], k) * (wet if Game.S.weather != "snow" else 0.82) * Art.sun_scale
	sun.rotation_degrees = Vector3(-lerpf(a[3], b[3], k), lerpf(a[4], b[4], k), 0)
	RenderingServer.global_shader_parameter_set("sun_dir", sun.basis.z)
	env.ambient_light_color = Color(a[5]).lerp(Color(b[5]), k)
	env.ambient_light_energy = lerpf(a[6], b[6], k) * (1.08 if wet < 1.0 else 1.0) * Art.shade_scale
	env.background_color = Color(a[7]).lerp(Color(b[7]), k)
	night = lerpf(a[8], b[8], k)
	RenderingServer.global_shader_parameter_set("night", night)
	RenderingServer.global_shader_parameter_set("rim_light", Vector4(0.16, 0.80, 0.82, lerpf(a[9], b[9], k)))
	RenderingServer.global_shader_parameter_set("wind", 2.0 if Game.S.weather == "rain" else 1.0)


func _weather() -> void:
	if weather_fx:
		weather_fx.queue_free()
		weather_fx = null
	var w: String = Game.S.weather
	if w == "sun":
		return
	weather_fx = CPUParticles3D.new()
	var snow := w == "snow"
	weather_fx.amount = 260 if snow else 420
	weather_fx.lifetime = 4.5 if snow else 0.75
	weather_fx.preprocess = 4.0
	weather_fx.emission_shape = CPUParticles3D.EMISSION_SHAPE_BOX
	weather_fx.emission_box_extents = Vector3(13, 0.5, 11)
	weather_fx.direction = Vector3(-0.25, -1, 0.1)
	weather_fx.spread = 12.0 if snow else 1.5
	weather_fx.gravity = Vector3.ZERO
	weather_fx.initial_velocity_min = 1.6 if snow else 13.0
	weather_fx.initial_velocity_max = 2.4 if snow else 16.0
	var q := QuadMesh.new()
	q.size = Vector2(0.075, 0.075) if snow else Vector2(0.018, 0.55)
	var m := StandardMaterial3D.new()
	m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	m.albedo_color = Color(0.95, 0.97, 1.0, 0.85) if snow else Color(0.70, 0.86, 1.0, 0.50)
	m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	m.billboard_mode = BaseMaterial3D.BILLBOARD_PARTICLES if snow else BaseMaterial3D.BILLBOARD_FIXED_Y
	q.material = m
	weather_fx.mesh = q
	weather_fx.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	weather_fx.local_coords = false
	add_child(weather_fx)


func _cursor() -> void:
	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	# Four inked corner marks rather than a full square.
	for c in 4:
		var b := Basis(Vector3.UP, c * PI * 0.5)
		for r: Rect2 in [Rect2(-0.49, -0.49, 0.26, 0.055), Rect2(-0.49, -0.49, 0.055, 0.26)]:
			var q := [Vector3(r.position.x, 0, r.position.y), Vector3(r.end.x, 0, r.position.y), Vector3(r.end.x, 0, r.end.y), Vector3(r.position.x, 0, r.end.y)]
			for i: int in [0, 1, 2, 0, 2, 3]:
				st.add_vertex(b * (q[i] as Vector3))
	var mat := StandardMaterial3D.new()
	mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	mat.albedo_color = Color("fff2c8")
	mat.cull_mode = BaseMaterial3D.CULL_DISABLED
	mat.no_depth_test = true
	cursor.mesh = st.commit()
	cursor.material_override = mat
	cursor.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(cursor)


# Showing the state ------------------------------------------------------------

func _sync(kind: String, want: Dictionary, parent: Node3D = self) -> void:
	var have: Dictionary = shown[kind]
	for k: String in have.keys():
		if not want.has(k) or want[k][0] != have[k].id:
			have[k].node.queue_free()
			have.erase(k)
	for k: String in want:
		if not have.has(k):
			var t := ValleyMap.unkey(k)
			var n := put(want[k][0], t.x + 0.5, t.y + 0.5, want[k][1], want[k][2], parent)
			have[k] = {"id": want[k][0], "node": n}


func _noise(t: Vector2i, n: int) -> float:
	return fposmod(sin(t.x * 127.1 + t.y * 311.7 + n * 74.7) * 43758.5453, 1.0)


func sync_nodes() -> void:
	var want := {}
	var s: int = Game.season()
	for k: String in Game.S.nodes:
		var n: Dictionary = Game.S.nodes[k]
		var t := ValleyMap.unkey(k)
		var a := _noise(t, 1)
		match n.t:
			"tree": want[k] = [("pine_%d" if a < 0.30 else "tree_%d") % s, _noise(t, 2) * 360, 0.86 + 0.34 * _noise(t, 3)]
			"rock": want[k] = ["rock_%d" % int(a * 2), _noise(t, 2) * 360, 1.0 + 0.2 * a]
			"weed": want[k] = ["weed_%d" % int(a * 2), _noise(t, 2) * 360, 1.0]
			"grass": want[k] = ["tall_grass" if s < 2 else "tall_grass_dry", _noise(t, 2) * 360, 1.0]
			"forage": want[k] = ["item_" + n.id, _noise(t, 2) * 360, 0.50]
			"ivy": want[k] = ["ivy", 0.0, 1.0]
			_: want[k] = [n.t, _noise(t, 2) * 360, 1.0]
	_sync("nodes", want)


func sync_soil() -> void:
	var beds := {}
	var crops := {}
	for k: String in Game.S.soil:
		var s: Dictionary = Game.S.soil[k]
		beds[k] = ["soil_wet" if s.w else "soil", 0.0, 1.0]
		var t := ValleyMap.unkey(k)
		if s.get("dead", false):
			crops[k] = ["crop_dead", _noise(t, 2) * 360, 1.0]
		elif s.c != "":
			var d: int = DB.CROPS[s.c].days
			var st := 2 if s.g >= d else (1 if s.g * 2 >= d else 0)
			# A plant that fruits again goes back to green, not to seed.
			if st == 0 and DB.CROPS[s.c].regrow > 0 and s.g > 0 and s.g >= d - DB.CROPS[s.c].regrow:
				st = 1
			crops[k] = ["crop_%s_%d" % [s.c, st], (_noise(t, 2) - 0.5) * 24.0, 0.94 + 0.12 * _noise(t, 3)]
	_sync("soil", beds)
	_sync("crops", crops)


func sync_objs() -> void:
	var want := {}
	for k: String in Game.S.objs:
		var o: Dictionary = Game.S.objs[k]
		var yaw := 0.0
		if o.id == "fence":
			var t := ValleyMap.unkey(k)
			if Game.obj_at(t + Vector2i(0, 1)).get("id", "") == "fence" or Game.obj_at(t - Vector2i(0, 1)).get("id", "") == "fence":
				yaw = 90.0
		want[k] = [o.id, yaw, 1.0]
	_sync("objs", want)
	_collect_lights()


func _building_model(id: String) -> String:
	match id:
		"cottage": return "cottage"
		"old_shed": return "old_shed_open" if Game.S.flags.has("robot_awake") else "old_shed_closed"
		"coop": return "coop" if Game.S.projects.has("coop") else ""
		"market": return "market_people" if Game.S.rebuilt.has("market") else "market_auto"
		"works": return "works_door"
	return id + ("_ok" if Game.S.rebuilt.has(id) else "_ruin")


## Tables, stalls, flags and lanterns, out from first thing in the morning on a festival day.
func sync_festival() -> void:
	var game: String = Game.festival_today().get("game", "")
	if game == dressed_for:
		return
	dressed_for = game
	if dressing:
		dressing.queue_free()
		dressing = null
	_block_paths()
	_collect_lights()
	if game == "":
		return
	dressing = Node3D.new()
	add_child(dressing)
	for z: float in [21.15, 28.05]:
		for i in 3:
			put("bunting", 50.9 + i * 5.0, z, 0.0, 1.0, dressing)
		put("bunting_pole", 65.9, z, 0.0, 1.0, dressing)
	if game == "hunt":
		return
	for i in ValleyMap.FESTIVE.size():
		var t: Vector2i = ValleyMap.FESTIVE[i]
		var what: String = {"fair": "fair_table", "lantern": "feast_table"}.get(game, "stall" if i != 3 else "feast_table")
		put(what, t.x + 1.0, t.y + 0.5, 0.0, 1.0, dressing)
	if game != "fair":
		for t: Vector2i in ValleyMap.LANTERNS:
			put("lantern", t.x + 0.5, t.y + 0.5, 0.0, 1.0, dressing)


func sync_village() -> void:
	sync_festival()
	for id: String in ValleyMap.BUILDINGS:
		var m := _building_model(id)
		if buildings.get(id, {}).get("id", "") == m:
			continue
		if buildings.has(id):
			buildings[id].node.queue_free()
		if m == "":
			continue
		var r: Rect2i = ValleyMap.BUILDINGS[id].rect
		var c := Vector2(r.position) + Vector2(r.size) * 0.5
		var size := 1.0
		if id == "market":
			c.y -= 0.35
			size = 1.55
		elif id == "works":
			size = 1.12
			c.y -= 0.2
		buildings[id] = {"id": m, "node": put(m, c.x, c.y, 0.0, size, self)}
	var mon := "monument" if Game.S.flags.has("monument") else "monument_site" if Game.S.flags.has("farewell") else ""
	if buildings.get("monument", {}).get("id", "") != mon:
		if buildings.has("monument"):
			buildings.monument.node.queue_free()
			buildings.erase("monument")
		if mon != "":
			buildings["monument"] = {"id": mon, "node": put(mon, ValleyMap.MONUMENT.position.x + 1.5, ValleyMap.MONUMENT.position.y + 1.5, 0, 1.0, self)}
	river_mat.set_shader_parameter("health", clampf(Game.S.river / 85.0, 0.0, 1.0))
	_chimneys()
	_collect_lights()


func _chimneys() -> void:
	for p: CPUParticles3D in smoke:
		p.queue_free()
	smoke.clear()
	for id: String in buildings:
		var s := (buildings[id].node as Node3D).find_child("Smoke", true, false) as Node3D
		if s == null:
			continue
		var p := CPUParticles3D.new()
		p.mesh = Art.mesh("puff")
		p.amount = 7
		p.lifetime = 4.2
		p.preprocess = 4.0
		p.direction = Vector3(0.35, 1, 0)
		p.spread = 9.0
		p.gravity = Vector3(0.12, 0.05, 0)
		p.initial_velocity_min = 0.45
		p.initial_velocity_max = 0.62
		var c := Curve.new()
		c.add_point(Vector2(0, 0.35))
		c.add_point(Vector2(0.55, 1.15))
		c.add_point(Vector2(1, 0.0))
		p.scale_amount_curve = c
		p.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		s.add_child(p)
		smoke.append(p)


func _collect_lights() -> void:
	light_spots.clear()
	for f: String in ValleyMap.FIXTURES:
		if f.begins_with("lamp"):
			var t: Vector2i = ValleyMap.FIXTURES[f]
			light_spots.append(Vector3(t.x + 0.5, 1.9, t.y + 0.9))
	if dressed_for in ["market", "lantern"]:
		for t: Vector2i in ValleyMap.LANTERNS:
			light_spots.append(Vector3(t.x + 0.84, 1.5, t.y + 0.5))
	for id: String in ValleyMap.BUILDINGS:
		if id == "cottage" or id == "market" or Game.S.rebuilt.has(id) or id == "old_shed" and Game.S.flags.has("robot_awake"):
			var d: Vector2i = ValleyMap.BUILDINGS[id].door
			light_spots.append(Vector3(d.x + 1.4, 1.2, d.y + 0.35))
	for k: String in Game.S.objs:
		if Game.S.objs[k].id == "lamp":
			var t := ValleyMap.unkey(k)
			light_spots.append(Vector3(t.x + 0.84, 1.2, t.y + 0.9))
	for k: String in Game.S.soil:
		if Game.S.soil[k].c == "moon_melon" and Game.ripe(ValleyMap.unkey(k)):
			var t := ValleyMap.unkey(k)
			light_spots.append(Vector3(t.x + 0.5, 0.8, t.y + 0.9))


func _place_lights() -> void:
	var near := light_spots.duplicate()
	var at := hero.position
	near.sort_custom(func(a: Vector3, b: Vector3) -> bool: return a.distance_squared_to(at) < b.distance_squared_to(at))
	for i in lights.size():
		lights[i].visible = night > 0.08 and i < near.size()
		if i < near.size():
			lights[i].position = near[i]
			lights[i].light_energy = 1.5 * night
	lantern.visible = night > 0.1
	lantern.light_energy = 0.55 * night


func show_held() -> void:
	if hero:
		hero.actor.hold(Game.held().get("id", ""))


# People and animals -----------------------------------------------------------

func _block_paths() -> void:
	for x in ValleyMap.W:
		for z in ValleyMap.H:
			paths.set_point_solid(Vector2i(x, z), Game.blocked(Vector2i(x, z)))


func sync_people(jump: bool) -> void:
	var here: Array = Game.S.npcs.keys()
	if Game.S.flags.has("robot_awake"):
		if not Game.S.flags.has("farewell"):
			here.append("robot")
	for who: String in people.keys():
		if not who in here:
			_mark(who, null, false)
			people[who].node.queue_free()
			people.erase(who)
	for who: String in here:
		if not people.has(who):
			var a := Actor.new().setup("who_" + who)
			add_child(a)
			var t := Game.spot_of(who)
			a.position = Vector3(t.x + 0.5, 0, t.y + 0.5)
			people[who] = {"node": a, "path": [], "goal": t, "wait": 0.0}
		var p: Dictionary = people[who]
		var goal: Vector2i = Game.spot_of(who)
		var a: Actor = p.node
		if jump:
			a.position = Vector3(goal.x + 0.5, 0, goal.y + 0.5)
			p.goal = goal
			p.path = []
		elif goal != p.goal:
			p.goal = goal
			p.path = Array(paths.get_id_path(Vector2i(floori(a.position.x), floori(a.position.z)), goal, true)).slice(1)
		a.visible = not Game.at_home(who) and not (who == "robot" and _robot_hidden)
		_mark(who, a, Game.has_news(who))
	# The robot's eyes in the dark, before anyone has met him.
	_mark("shed", null, Game.S.quests.get("wake", "") == "active")


func _mark(id: String, on: Node3D, show: bool) -> void:
	if show and not markers.has(id):
		var m := Art.model("marker")
		if on:
			on.add_child(m)
			m.position = Vector3(0, 3.05, 0)
		else:
			add_child(m)
			m.position = Vector3(9.5, 2.2, 20.2)
		markers[id] = m
	elif not show and markers.has(id):
		markers[id].queue_free()
		markers.erase(id)


func _walk_people(delta: float) -> void:
	for who: String in people:
		var p: Dictionary = people[who]
		var a: Actor = p.node
		if not a.visible:
			continue
		var d2 := Vector2(hero.position.x - a.position.x, hero.position.z - a.position.z)
		if p.wait > 0.0:
			p.wait -= delta
			a.speed = 0.0
			a.look_towards(d2)
			continue
		if p.path.is_empty():
			a.speed = 0.0
			if d2.length() < 2.6:
				a.look_towards(d2)
			elif fmod(Time.get_ticks_msec() * 0.001 + a.idle_seed * 3.0, 9.0) < 0.02:
				a.face = randf_range(-1.0, 1.4)
			continue
		var t: Vector2i = p.path[0]
		var to := Vector2(t.x + 0.5 - a.position.x, t.y + 0.5 - a.position.z)
		if to.length() < 0.08:
			p.path.remove_at(0)
			continue
		if d2.length() < 0.75 and d2.dot(to) > 0.0:
			a.speed = 0.0
			a.look_towards(d2)
			continue
		var s := 1.7 if who != "robot" else 1.05
		a.position += Vector3(to.normalized().x, 0, to.normalized().y) * minf(s * delta, to.length())
		a.look_towards(to)
		a.speed = s


func sync_animals() -> void:
	if animals.size() != Game.S.animals.size():
		for a: Dictionary in animals:
			a.node.queue_free()
		animals.clear()
		for i in Game.S.animals.size():
			var n := Actor.new().setup(Game.S.animals[i].kind)
			add_child(n)
			n.position = Vector3(28.5 + i * 0.7, 0, 21.6 + (i % 2) * 0.8)
			animals.append({"node": n, "to": n.position, "wait": randf() * 3.0})
	for i in animals.size():
		_mark("animal%d" % i, null, false)


func _walk_animals(delta: float) -> void:
	for i in animals.size():
		var a: Dictionary = animals[i]
		var n: Actor = a.node
		n.visible = Game.S.min < 1230 and Game.S.min > 375
		if a.wait > 0.0:
			a.wait -= delta
			n.speed = 0.0
			if a.wait <= 0.0:
				a.to = Vector3(randf_range(27.6, 32.4), 0, randf_range(21.3, 24.6))
			continue
		var d: Vector3 = a.to - n.position
		var step := d.normalized() * delta * 0.9
		var nt := Vector2i(floori(n.position.x + d.normalized().x * 0.4), floori(n.position.z + d.normalized().z * 0.4))
		if d.length() < 0.1 or Game.blocked(nt):
			a.wait = randf_range(1.5, 6.0)
			continue
		n.position += step
		n.look_towards(Vector2(d.x, d.z))
		n.speed = 1.6


func _critters(delta: float) -> void:
	# Butterflies by day, fireflies by night, a robin that leaves if you get close.
	var want := 0
	if Game.S.weather == "sun" and season_shown < 3:
		want = 7 if night < 0.3 else 12
	while critters.size() > want:
		critters.pop_back().node.queue_free()
	var kind := "butterfly" if night < 0.3 else "spark"
	while critters.size() < want:
		critters.append({"node": null, "kind": "", "at": hero.position, "seed": randf() * 100.0})
	for c: Dictionary in critters:
		if c.kind != kind:
			if c.node:
				c.node.queue_free()
			c.node = put(kind, 0, 0, 0, 1.0 if kind == "butterfly" else 0.7, self)
			c.kind = kind
			c.at = hero.position + Vector3(randf_range(-9, 9), 0, randf_range(-7, 7))
		if (c.at as Vector3).distance_to(hero.position) > 13.0:
			c.at = hero.position + Vector3(randf_range(-10, 10), 0, randf_range(-8, 8))
		var t: float = Time.get_ticks_msec() * 0.001 + c.seed
		var n: Node3D = c.node
		n.position = c.at + Vector3(sin(t * 0.7) * 1.4 + sin(t * 1.9) * 0.4, 0.8 + 0.35 * sin(t * 2.3), cos(t * 0.53) * 1.3)
		if kind == "butterfly":
			n.rotation.y = atan2(cos(t * 0.7), -sin(t * 0.53))
			var f := sin(t * 17.0) * 0.9
			for w: String in ["WingL", "WingR"]:
				(n.get_node(w) as Node3D).rotation.z = f if w == "WingL" else -f
		else:
			n.scale = Vector3.ONE * (0.35 + 0.45 * maxf(0.0, sin(t * 1.7)))


## Puts the valley away while the player is underground, and brings it back.
func set_shown(on: bool) -> void:
	visible = on
	process_mode = Node.PROCESS_MODE_INHERIT if on else Node.PROCESS_MODE_DISABLED
	env_node.environment = env if on else null
	if on:
		hero.cam.current = true


# Every frame ------------------------------------------------------------------

func _process(delta: float) -> void:
	if not visible:
		return
	_daylight(delta)
	_walk_people(delta)
	_walk_animals(delta)
	_critters(delta)
	for m: String in markers:
		var n: Node3D = markers[m]
		n.rotation.y += delta * 2.0
		n.position.y += sin(Time.get_ticks_msec() * 0.004) * delta * 0.25
	if weather_fx:
		weather_fx.position = hero.position + Vector3(2.0, 8.0, 1.0)
	_slow -= delta
	if _slow <= 0.0:
		_slow = 0.4
		_place_lights()
		for k: String in Game.S.objs:
			if Game.S.objs[k].id == "sprinkler" and Game.S.objs[k].get("wound", false) and Game.S.min < 540 and shown.objs.has(k):
				burst((shown.objs[k].node as Node3D).position + Vector3(0, 0.75, 0), Color("8fe4ff"), 9, 2.0)
	for k: String in Game.S.objs:
		if Game.S.objs[k].get("wound", false) and Game.S.min < 540 and shown.objs.has(k):
			var h := (shown.objs[k].node as Node3D).get_node_or_null("Head") as Node3D
			if h:
				h.rotation.y += delta * 3.0
	var t := hero.target()
	cursor.visible = not hero.frozen and _cursor_matters(t)
	cursor.position = Vector3(t.x + 0.5, 0.05 if Game.soil(t).is_empty() else 0.13, t.y + 0.5)


func _cursor_matters(t: Vector2i) -> bool:
	var h := Game.held()
	if h.is_empty():
		return Game.ripe(t)
	return DB.item(h.id).k in ["tool", "seed", "place"] or h.id == "compost" or Game.ripe(t)


# What the hero asks of a level ------------------------------------------------

func is_blocked(t: Vector2i) -> bool:
	return Game.blocked(t)


func on_road(t: Vector2i) -> bool:
	return ValleyMap.on_path(t) or Game.obj_at(t).get("id", "") == "path"


func footstep(t: Vector2i) -> void:
	Sound.play("step_wood" if ValleyMap.JETTY.has_point(t) else ("step_stone" if on_road(t) else "step_grass"), -15.0, 0.12)
	if Game.node_at(t).get("t", "") in ["grass", "weed"]:
		wobble(t)


func clamp_look(p: Vector3) -> Vector3:
	return Vector3(clampf(p.x, 9.0, ValleyMap.W - 9.0), p.y, clampf(p.z, 8.0, 52.0))


func wobble(t: Vector2i) -> void:
	var k := ValleyMap.key(t)
	for kind: String in ["nodes", "crops", "objs"]:
		if shown[kind].has(k):
			var n: Node3D = shown[kind][k].node
			if not is_instance_valid(n) or n.has_meta("busy"):
				continue
			n.set_meta("busy", true)
			var s := n.scale
			var tw := n.create_tween()
			tw.tween_property(n, "scale", s * Vector3(1.10, 0.88, 1.10), 0.06)
			tw.tween_property(n, "scale", s * Vector3(0.95, 1.08, 0.95), 0.08)
			tw.tween_property(n, "scale", s, 0.10)
			tw.tween_callback(func() -> void: n.remove_meta("busy"))


func burst(at: Vector3, colour: Color, n := 12, force := 2.6) -> void:
	var p := CPUParticles3D.new()
	var b := BoxMesh.new()
	b.size = Vector3.ONE * 0.085
	var m := StandardMaterial3D.new()
	m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	m.albedo_color = colour
	b.material = m
	p.mesh = b
	p.one_shot = true
	p.explosiveness = 0.95
	p.amount = n
	p.lifetime = 0.65
	p.direction = Vector3.UP
	p.spread = 65.0
	p.initial_velocity_min = force * 0.5
	p.initial_velocity_max = force
	p.gravity = Vector3(0, -9, 0)
	p.angular_velocity_max = 400.0
	p.scale_amount_min = 0.5
	p.scale_amount_max = 1.3
	p.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	p.position = at
	add_child(p)
	p.emitting = true
	get_tree().create_timer(1.2).timeout.connect(p.queue_free)


const BURST := {"dig": "a8604c", "pour": "8fe4ff", "refill": "8fe4ff", "cut": "9ed860", "chop": "d8924c", "fell": "7cc850", "crack": "cbc4e4", "shatter": "cbc4e4", "pop": "ffe08a"}


## Uses whatever is in hand.
func use() -> void:
	var h := Game.held()
	var t := hero.target()
	hero.face_target()
	if Game.ripe(t) and (h.is_empty() or DB.item(h.id).k != "tool" or h.id == "sickle"):
		_harvest(t)
		return
	if h.is_empty():
		interact()
		return
	var k: String = DB.item(h.id).k
	if k == "tool":
		if h.id == "rod":
			if hero.riding:
				return
			hero.actor.strike("cast")
			main.start_fishing(t, hero)
			return
		hero.actor.strike("pour" if h.id == "can" else ("cut" if h.id == "sickle" else "hit"))
		await get_tree().create_timer(0.16).timeout
		var r: Dictionary = Game.use_tool(h.id, t, hero.aim_dir())
		if r.has("fx"):
			Sound.play(r.fx, 0.0 if r.ok else -8.0, 0.08)
		for x: Vector2i in r.get("tiles", []):
			wobble(x)
			if BURST.has(r.fx):
				burst(Vector3(x.x + 0.5, 0.25, x.y + 0.5), Color(BURST[r.fx]), 26 if r.fx in ["fell", "shatter"] else 9, 4.0 if r.fx in ["fell", "shatter"] else 2.4)
		if r.get("fx", "") in ["fell", "shatter"]:
			hero.shake = 0.5
			_block_tile(t)
		elif r.get("fx", "") == "cut":
			for x: Vector2i in r.tiles:
				_block_tile(x)
		return
	if k == "seed":
		if Game.plant(t, h.id):
			Sound.play("plant", 0.0, 0.1)
			burst(Vector3(t.x + 0.5, 0.15, t.y + 0.5), Color("a8604c"), 5, 1.4)
			wobble(t)
		return
	if h.id == "compost" and Game.spread_compost(t):
		Sound.play("plant", 0.0, 0.1)
		burst(Vector3(t.x + 0.5, 0.15, t.y + 0.5), Color("6a3a44"), 10, 1.6)
		return
	if k == "place":
		if Game.place(t, h.id):
			Sound.play("place")
			_block_tile(t)
			wobble(t)
		else:
			Sound.play("no", -6.0)
		return
	if DB.item(h.id).get("e", 0) > 0:
		main.ask_eat(Game.S.sel)
		return
	interact()


func _block_tile(t: Vector2i) -> void:
	paths.set_point_solid(t, Game.blocked(t))


func _harvest(t: Vector2i) -> void:
	hero.actor.strike("cut")
	if Game.harvest(t):
		Sound.play("harvest", 0.0, 0.06)
		burst(Vector3(t.x + 0.5, 0.5, t.y + 0.5), Color("ffe08a"), 14, 2.8)
		wobble(t)


## The closest thing worth pressing the talk button for: {kind, label, ...}, or empty.
func nearby() -> Dictionary:
	var at := Vector2(hero.position.x, hero.position.z)
	if hero.riding:
		return {"kind": "dismount", "label": "Get off the tractor"}
	var best := {}
	var best_d := 1.75
	for who: String in people:
		var a: Actor = people[who].node
		if a.visible:
			var d := at.distance_to(Vector2(a.position.x, a.position.z))
			if d < best_d:
				best_d = d
				best = {"kind": "talk", "who": who, "label": "Talk to %s" % (Story.ROBOT.n if who == "robot" else Story.PEOPLE[who].n)}
	if not best.is_empty() and best.who == "robot" and Game.S.quests.get("walk", "") == "active" and Game.S.min >= 1080:
		best = {"kind": "farewell", "label": "Sit with the old robot"}
	if not best.is_empty():
		return best
	for p: Dictionary in hunt.get("spots", []):
		if at.distance_to(Vector2(p.t.x + 0.5, p.t.y + 0.5)) < 1.3:
			return {"kind": "packet", "p": p, "label": "Pick up the packet"}
	for i in animals.size():
		var n: Actor = animals[i].node
		if n.visible and at.distance_to(Vector2(n.position.x, n.position.z)) < 1.3:
			var s: Dictionary = Game.S.animals[i]
			if s.ready or not s.pet:
				return {"kind": "animal", "i": i, "label": ("Collect from the %s" if s.ready else "Pet the %s") % DB.ANIMALS[s.kind].n.to_lower()}
	var t := hero.target()
	if Game.ripe(t):
		return {"kind": "harvest", "t": t, "label": "Harvest"}
	for x: Vector2i in [t, hero.tile()]:
		if Game.node_at(x).get("t", "") == "forage":
			return {"kind": "forage", "t": x, "label": "Pick up %s" % DB.name_of(Game.node_at(x).id)}
	var o := Game.obj_at(t)
	if o.get("id", "") in ["chest", "sprinkler", "composter", "jam_pot", "beehive"]:
		return {"kind": "object", "t": t, "label": {"chest": "Open", "sprinkler": "Wind up", "composter": "Turn", "jam_pot": "Use", "beehive": "Check"}[o.id] + " the " + DB.name_of(o.id).to_lower()}
	for f: String in ValleyMap.FIXTURES:
		var ft: Vector2i = ValleyMap.FIXTURES[f]
		if at.distance_to(Vector2(ft.x + 0.5, ft.y + 0.5)) < 1.45 and not f.begins_with("lamp"):
			return {"kind": "fixture", "id": f, "label": _fixture_label(f)}
	for id: String in ValleyMap.BUILDINGS:
		if not buildings.has(id):
			continue
		var d: Vector2i = ValleyMap.BUILDINGS[id].door
		if at.distance_to(Vector2(d.x + 0.5, d.y + 0.5)) < 1.25:
			var l := _door_label(id)
			if l != "":
				return {"kind": "door", "id": id, "label": l}
	if Game.S.quests.get("stone_and_flowers", "") == "active" and Vector2i(at).distance_to(ValleyMap.MONUMENT.get_center()) < 3.2:
		return {"kind": "monument", "label": "Give what everyone needs"}
	return {}


func _fixture_label(f: String) -> String:
	match f:
		"bin": return "Open the shipping box"
		"table": return "Use the seedling table"
		"well", "fountain": return "Fill the watering can" if Game.count("can") > 0 and Game.S.water < Game.can_capacity() else "Look at the water"
		"board": return "Join %s" % Game.festival_today().n if festival_open() else "Read the notice board"
	return "Sit for a while"


func festival_open() -> bool:
	return not Game.festival_today().is_empty() and Game.S.min >= 840 and not Game.S.flags.has("fest_%d" % Game.S.day) and hunt.is_empty()


func _door_label(id: String) -> String:
	match id:
		"cottage": return "Collect what is waiting" if Game.S.spill.size() > 0 and Game.S.bag.has(null) else "Go inside"
		"old_shed":
			return "Look inside" if Game.S.quests.get("wake", "") == "active" else ""
		"coop": return "See to the animals"
		"works": return "Go down into the old works" if Game.S.quests.has("under_hill") else "Try the round door"
		"market": return "Shop"
	if Game.can_rebuild(id):
		return "Rebuild %s" % DB.REBUILDS[id].n.replace("The ", "the ")
	if Game.S.rebuilt.has(id):
		return {"bakery": "Buy bread", "workshop": "Ask about building work", "forge": "See the smith's work", "kitchen": "Use the kitchen", "library": "Visit the museum", "garden": "Buy from the garden house", "boathouse": "Look at the fisher's book"}[id]
	return "Look at the old building"


func interact() -> void:
	var n := nearby()
	if n.is_empty():
		return
	match n.kind:
		"dismount": hero.ride(false)
		"talk":
			people[n.who].wait = 6.0
			hero.actor.look_towards(Vector2(people[n.who].node.position.x - hero.position.x, people[n.who].node.position.z - hero.position.z))
			main.talk(n.who)
		"farewell": main.farewell()
		"harvest": _harvest(n.t)
		"forage":
			if Game.forage(n.t):
				Sound.play("pick", 0.0, 0.1)
				burst(Vector3(n.t.x + 0.5, 0.3, n.t.y + 0.5), Color("ffe08a"), 8, 2.0)
		"packet":
			n.p.node.queue_free()
			hunt.spots.erase(n.p)
			hunt.found += 1
			Sound.play("pick", 0.0, 0.1)
		"animal":
			var s := Game.tend(n.i)
			Sound.play(s if s != "" else "pop")
			burst(animals[n.i].node.position + Vector3(0, 1.0, 0), Color("ff7a9c"), 7, 1.6)
			animals[n.i].wait = 2.0
		"object":
			if Game.obj_at(n.t).id == "chest":
				main.open_chest(Game.obj_at(n.t))
			else:
				var s := Game.use_object(n.t)
				Sound.play(s if s != "" else "no", 0.0 if s != "" else -8.0)
				if s != "":
					wobble(n.t)
		"fixture": main.use_fixture(n.id)
		"door": main.use_door(n.id)
		"monument": main.give_monument()


func give() -> void:
	var n := nearby()
	if n.get("kind", "") == "talk":
		people[n.who].wait = 6.0
		main.give_to(n.who)


func start_hunt() -> void:
	hunt = {"found": 0, "left": 75.0, "spots": []}
	var r := Rect2i(44, 19, 28, 18)
	while hunt.spots.size() < 14:
		var t := Vector2i(randi_range(r.position.x, r.end.x), randi_range(r.position.y, r.end.y))
		if not Game.blocked(t) and Game.node_at(t).is_empty():
			hunt.spots.append({"t": t, "node": put("parcel_hidden", t.x + 0.5, t.y + 0.5, randf() * 360, 1.2, self)})


func end_hunt() -> int:
	for p: Dictionary in hunt.spots:
		p.node.queue_free()
	var n: int = hunt.found
	hunt = {}
	return n


## Ploughing from the tractor: tills what you drive over, for as long as you steer.
func plough() -> void:
	var t := hero.tile()
	if Game.can_till(t) and Game.spend(0.8, "farming"):
		Game.S.soil[ValleyMap.key(t)] = {"w": Game.S.weather == "rain", "c": "", "g": 0, "f": 0}
		Game.bump("tilled")
		Game.changed.emit("soil")
		Sound.play("dig", -8.0, 0.1)
		burst(Vector3(t.x + 0.5, 0.2, t.y + 0.5), Color("a8604c"), 6, 1.8)
