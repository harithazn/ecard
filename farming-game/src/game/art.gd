class_name Art
extends RefCounted
## Loads baked models, icons and faces, and remembers them.

static var _scenes := {}
static var _icons := {}
static var _index := {}
static var _atlas: Texture2D
static var _ready_done := false
## Milliseconds of game time, for anything that sways. Follows the frames, so filmed footage moves as smoothly as play.
static var clock := 0.0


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


const PITCH := 43.0
static var _cast := {}
static var _cut := {}
static var _paper: Array[ShaderMaterial] = []


## How a drawn figure, animal or tool fits together.
static func cast(who: String) -> Dictionary:
	if _cast.is_empty():
		_cast = JSON.parse_string(FileAccess.get_file_as_string("res://baked/cast.json"))
	return _cast.cast[who]


static func foot() -> Vector2:
	cast("newcomer")
	return Vector2(_cast.foot[0], _cast.foot[1])


static func cutout(icons := false) -> ShaderMaterial:
	if _paper.is_empty():
		icon("egg")
		for t: Texture2D in [load("res://baked/cast.png"), _atlas]:
			var m := ShaderMaterial.new()
			m.shader = load("res://shaders/cutout.gdshader")
			m.set_shader_parameter("picture", t)
			m.set_shader_parameter("camera_yaw", deg_to_rad(Hero.YAW))
			m.set_shader_parameter("squash", cos(deg_to_rad(PITCH)))
			_paper.append(m)
	return _paper[1 if icons else 0]


## One piece of the picture as a flat card, placed so that its pin sits at the origin.
static func cutout_mesh(who: String, part: String, pin: String) -> Mesh:
	var key := who + "/" + part
	if not _cut.has(key):
		var d := cast(who)
		var q: Array = d.parts[part]
		var s := Vector2(_cast.size[0], _cast.size[1])
		var at := Vector2(q[4] - d.pins[pin][0], d.pins[pin][1] - q[5]) * Actor.PX
		_cut[key] = _card(at, Vector2(q[6], q[7]) * Actor.PX, Rect2(Vector2(q[0], q[1]) / s, Vector2(q[2], q[3]) / s))
	return _cut[key]


static func icon_mesh(id: String) -> Mesh:
	if not _cut.has("icon/" + id):
		var t := icon(id) as AtlasTexture
		var s := t.atlas.get_size()
		_cut["icon/" + id] = _card(Vector2(-0.24, 0.24), Vector2(0.48, 0.48), Rect2(t.region.position / s, t.region.size / s))
	return _cut["icon/" + id]


static func _card(at: Vector2, size: Vector2, uv: Rect2) -> ArrayMesh:
	var a := []
	a.resize(Mesh.ARRAY_MAX)
	a[Mesh.ARRAY_VERTEX] = PackedVector3Array([Vector3(at.x, at.y, 0), Vector3(at.x + size.x, at.y, 0), Vector3(at.x + size.x, at.y - size.y, 0), Vector3(at.x, at.y - size.y, 0)])
	a[Mesh.ARRAY_NORMAL] = PackedVector3Array([Vector3.BACK, Vector3.BACK, Vector3.BACK, Vector3.BACK])
	a[Mesh.ARRAY_TEX_UV] = PackedVector2Array([uv.position, Vector2(uv.end.x, uv.position.y), uv.end, Vector2(uv.position.x, uv.end.y)])
	a[Mesh.ARRAY_INDEX] = PackedInt32Array([0, 1, 2, 0, 2, 3])
	var m := ArrayMesh.new()
	m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, a)
	# Cards swing and turn towards the sun for their shadows, so never cull them by their own thin box.
	m.custom_aabb = AABB(Vector3(-1.6, -1.6, -1.6), Vector3(3.2, 3.2, 3.2))
	return m


## Just the head, for lists.
static func head(who: String) -> Texture2D:
	var t := AtlasTexture.new()
	t.atlas = face(who)
	t.region = Rect2(70, 78 if who == "smith" else 20, 400, 400)
	return t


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
