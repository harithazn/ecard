class_name Art
extends RefCounted
## Loads baked models, icons and faces, and remembers them.

static var _scenes := {}
static var _icons := {}
static var _index := {}
static var _atlas: Texture2D
static var _ready_done := false


## The browser renderer adds light together after gamma, so the sun needs turning down a little.
## Measured against the desktop renderer with tests/compare_light.gd.
static var sun_scale := 1.0
static var shade_scale := 1.0
static var exposure := 1.0


static func setup() -> void:
	if RenderingServer.get_current_rendering_method() == "gl_compatibility" and sun_scale == 1.0:
		sun_scale = 0.55
		shade_scale = 1.0
	if not _ready_done:
		_ready_done = true
		Baker.ready_materials()


static func model(id: String) -> Node3D:
	if not _scenes.has(id):
		_scenes[id] = load("res://baked/%s.scn" % id)
	return (_scenes[id] as PackedScene).instantiate()


static func mesh(id: String) -> Mesh:
	var n := model(id)
	var m := (n.get_node("Mesh") as MeshInstance3D).mesh
	n.free()
	return m


static func has_model(id: String) -> bool:
	return ResourceLoader.exists("res://baked/%s.scn" % id)


static func icon(id: String) -> Texture2D:
	if _index.is_empty():
		_index = JSON.parse_string(FileAccess.get_file_as_string("res://baked/icons.json"))
		_atlas = load("res://baked/icons.png")
	if not _icons.has(id):
		if not _index.has(id):
			return null
		var t := AtlasTexture.new()
		t.atlas = _atlas
		t.region = Rect2(_index[id][0], _index[id][1], 96, 96)
		_icons[id] = t
	return _icons[id]


static func face(who: String) -> Texture2D:
	return load("res://baked/face_%s.png" % who)
