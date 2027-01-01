extends Node
## Builds every world model once and saves it, so the game starts quickly.
## Step 1, no window needed: godot --headless --path . res://scenes/bake.tscn -- --models [--part=0/4] [--only=hen,goat]
## Step 2, needs a screen:   godot --path . res://scenes/bake.tscn -- --icons

const PEOPLE := ["newcomer", "baker", "carpenter", "smith", "gardener", "cook", "fisher", "librarian", "shopkeeper"]
const ICON := 96
const ICON_COLUMNS := 16


func _ready() -> void:
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path("res://baked"))
	var args := Array(OS.get_cmdline_user_args())
	if "--materials" in args:
		_materials()
	if "--models" in args:
		_models(args)
	if "--icons" in args:
		await _icons()
		await _portraits()
	get_tree().quit()


func _materials() -> void:
	Baker.palette_image().save_png("res://baked/palette.png")
	# Noise slices stacked in one tall picture. Baker.ready_materials() turns them back into a volume.
	var slices := Baker.grain_slices()
	var strip := Image.create(slices.size(), slices.size() * slices.size(), false, Image.FORMAT_RGB8)
	for z in slices.size():
		slices[z].convert(Image.FORMAT_RGB8)
		strip.blit_rect(slices[z], Rect2i(0, 0, slices.size(), slices.size()), Vector2i(0, z * slices.size()))
	strip.save_png("res://baked/grain.png")
	World.map_image().save_png("res://baked/valley_map.png")
	for part: String in ["paint", "line", "glass", "pane"]:
		var m := ShaderMaterial.new()
		m.shader = {"paint": Baker.PAINT_SHADER, "line": Baker.LINE_SHADER}.get(part, Baker.GLASS_SHADER)
		if part == "pane":
			m.set_shader_parameter("tint", Color("6fe6ee"))
			m.set_shader_parameter("body", 0.34)
		elif part == "glass":
			m.set_shader_parameter("tint", Color("7deaf0"))
		ResourceSaver.save(m, "res://baked/mat_%s.tres" % part)
	print("materials saved")


static func jobs() -> Array:
	var out := Props.ids()
	for p: String in PEOPLE:
		out.append("who_" + p)
	out.append("who_robot")
	out.append("who_robot_asleep")
	for t: String in DB.TOOLS:
		for tier in 4:
			out.append("tool_%s_%d" % [t, tier])
	for id: String in DB.ITEMS:
		if DB.ITEMS[id].k in ["forage", "junk", "fish", "crop", "find"]:
			out.append("item_" + id)
	return out


static func make(id: String) -> Node3D:
	var n := Node3D.new()
	n.name = id.to_pascal_case()
	var k := MeshKit.new(n, hash(id) % 9973)
	k.bare = true
	if id.begins_with("who_"):
		k.rig = true
		match id:
			"who_robot": Folk.old_robot(k, true)
			"who_robot_asleep":
				k.rig = false
				Folk._ground_dressing_asleep(k)
				Folk.old_robot(k.group(Vector3(0, 0, -0.10), Vector3(0, 20, 0), "Robot"), false)
			_: Folk.build(id.trim_prefix("who_"), k)
	elif id.begins_with("tool_"):
		Props.tool(k, id.trim_prefix("tool_").left(-2), int(id.right(1)))
	elif id.begins_with("item_"):
		Props.item(k, id.trim_prefix("item_"))
	else:
		Props.build(id, k)
	return n


func _models(args: Array) -> void:
	var part := 0
	var of := 1
	var only := []
	for a: String in args:
		if a.begins_with("--part="):
			part = int(a.trim_prefix("--part=").get_slice("/", 0))
			of = int(a.get_slice("/", 1))
		if a.begins_with("--only="):
			only = Array(a.trim_prefix("--only=").split(","))
	var mats := Baker.materials()
	var all := jobs()
	var n := 0
	for i in all.size():
		if i % of != part or only.size() > 0 and not only.any(func(o: String) -> bool: return (all[i] as String).begins_with(o)):
			continue
		var src := make(all[i])
		var out := Baker.bake(src, mats)
		var ps := PackedScene.new()
		ps.pack(out)
		var err := ResourceSaver.save(ps, "res://baked/%s.scn" % all[i], ResourceSaver.FLAG_COMPRESS)
		if err != OK:
			push_error("%s: %s" % [all[i], error_string(err)])
		src.free()
		out.free()
		n += 1
	print("baked %d models" % n)


func _viewport(size: Vector2i) -> SubViewport:
	var vp := SubViewport.new()
	vp.size = size
	vp.own_world_3d = true
	vp.transparent_bg = true
	vp.msaa_3d = Viewport.MSAA_4X
	vp.render_target_update_mode = SubViewport.UPDATE_DISABLED
	add_child(vp)
	return vp


func _shoot(vp: SubViewport) -> Image:
	vp.render_target_update_mode = SubViewport.UPDATE_ONCE
	await RenderingServer.frame_post_draw
	return vp.get_texture().get_image()


## Every item drawn at four times size on one sheet, then shrunk for clean edges.
func _icons() -> void:
	var ids: Array = DB.ITEMS.keys()
	ids.append_array(DB.TOOLS.keys())
	for c: String in DB.CROPS:
		if c != "sour_apple":
			ids.append(DB.seed_of(c))
	var rows := ceili(ids.size() / float(ICON_COLUMNS))
	var atlas := Image.create(ICON * ICON_COLUMNS, ICON * rows, false, Image.FORMAT_RGBA8)
	var index := {}
	var vp := _viewport(Vector2i.ONE * ICON * 3)
	vp.add_child(Stage.lights("portrait"))
	var cam := Camera3D.new()
	vp.add_child(cam)
	MeshKit.line_material().set_shader_parameter("width", 0.016)
	for i in ids.size():
		var n := Node3D.new()
		var k := MeshKit.new(n, 3)
		k.bare = true
		Props.item(k, ids[i])
		vp.add_child(n)
		Stage.frame(cam, n, 24.0, 26.0, 1.16)
		cam.current = true
		var img: Image = await _shoot(vp)
		img.convert(Image.FORMAT_RGBA8)
		img.resize(ICON, ICON, Image.INTERPOLATE_LANCZOS)
		var at := Vector2i(i % ICON_COLUMNS, i / ICON_COLUMNS) * ICON
		atlas.blit_rect(img, Rect2i(Vector2i.ZERO, Vector2i.ONE * ICON), at)
		index[ids[i]] = [at.x, at.y]
		n.free()
	atlas.save_png("res://baked/icons.png")
	var f := FileAccess.open("res://baked/icons.json", FileAccess.WRITE)
	f.store_string(JSON.stringify(index))
	MeshKit.line_material().set_shader_parameter("width", 0.0052)
	print("icons: ", ids.size())


func _portraits() -> void:
	var who := PEOPLE.duplicate()
	who.append("robot")
	who.append("bot")
	var vp := _viewport(Vector2i(480, 480))
	vp.add_child(Stage.lights("portrait"))
	var cam := Camera3D.new()
	cam.fov = 18
	vp.add_child(cam)
	for w: String in who:
		var n := Node3D.new()
		var k := MeshKit.new(n, 5)
		k.bare = true
		match w:
			"robot": Folk.old_robot(k, true)
			"bot": Folk.shopkeeper(k, false)
			_: Folk.build(w, k)
		vp.add_child(n)
		var look := Vector3(0, 1.50, 0) if not w in ["robot", "bot"] else Vector3(0, 1.38, 0)
		var high := 1.02 if not w in ["robot", "bot"] else 1.25
		var b := Basis.from_euler(Vector3(deg_to_rad(-6), deg_to_rad(20), 0))
		cam.transform = Transform3D(b, look + b.z * high * 0.5 / tan(deg_to_rad(9)))
		cam.current = true
		var img: Image = await _shoot(vp)
		img.resize(320, 320, Image.INTERPOLATE_LANCZOS)
		img.save_png("res://baked/face_%s.png" % w)
		n.free()
	print("portraits: ", who.size())
