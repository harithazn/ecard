extends Node2D
# The World Fair in Godot: reads the same two lists as the raylib program (assets/park.tsv and assets/demo.tsv).
# Drag or arrow keys: move. Wheel or pinch: zoom. Click a ride: who is it. Tab: night. Space: stop the guests.
# For pictures without hands: godot --path godot -- --shot out.png X Y ZOOM SECONDS [night]
const TILE := 32
const WAYS := ["cobble", "slabs", "brick", "deck", "mosaic", "wave", "candy", "petal", "glow", "rubber", "crazy", "lava", "sand", "asphalt", "snow"]
var things := {}        # "ride/carousel" -> what the list says, with its picture
var rows: PackedStringArray = []
var streets: Array[Vector3] = []
var avenues: Array[Vector3] = []
var road := Vector2.ZERO
var gate := Vector2.ZERO
var ground_tex := {}
var grass: Texture2D
var moving: Array = []  # [sprite, thing, phase]
var placed: Array = []  # [thing, place]
var guests: Array = []
var cars: Array = []
var money := 5000
var clock := 0.0
var stopped := false
var cam := Camera2D.new()
var world := Node2D.new()
var hud := Label.new()
var card := Label.new()
var night := CanvasModulate.new()
var lights := Node2D.new()
var glow_tex: GradientTexture2D
var down := Vector2.ZERO
var shot := PackedStringArray()

func base() -> String:
	for d in ["res://assets", ProjectSettings.globalize_path("res://").path_join("../assets")]:
		if FileAccess.file_exists(d.path_join("park.tsv")): return d
	return "res://assets"

func picture(file: String) -> Texture2D:
	var path := base().path_join(file)
	if path.begins_with("res://") and ResourceLoader.exists(path): return load(path)
	return ImageTexture.create_from_image(Image.load_from_file(path))

func _ready() -> void:
	shot = OS.get_cmdline_user_args()
	RenderingServer.set_default_clear_color(Color("2c60c4"))
	for line in FileAccess.get_file_as_string(base().path_join("park.tsv")).split("\n"):
		var c := line.split("\t")
		if line.begins_with("#") or c.size() < 13: continue
		things[c[0] + "/" + c[1]] = {kind = c[0], id = c[1], file = c[2], w = int(c[3]), h = int(c[4]), cols = int(c[5]), frames = int(c[6]), fps = int(c[7]), foot = Vector2(int(c[8]), int(c[9])), name = c[12], place = c[13] if c.size() > 13 else "-", tex = null}
	for w in WAYS: ground_tex[w] = picture("ground/%s.png" % w)
	grass = picture("ground/grass.png")
	world.y_sort_enabled = true
	add_child(world)
	for line in FileAccess.get_file_as_string(base().path_join("demo.tsv")).split("\n"):
		var c := line.split("\t")
		match c[0]:
			"row": rows.append(c[1])
			"street": streets.append(Vector3(float(c[1]), float(c[2]), float(c[3])))
			"avenue": avenues.append(Vector3(float(c[1]), float(c[2]), float(c[3])))
			"gate": gate = Vector2(float(c[1]), float(c[2]))
			"road": road = Vector2(float(c[1]), float(c[2]))
			"put": put(c[1] + "/" + c[2], Vector2(float(c[3]), float(c[4])))
	var who: Array = things.keys().filter(func(k): return k.begins_with("guest/"))
	var helpers: Array = things.keys().filter(func(k): return k.begins_with("staff/") or k.begins_with("mascot/"))
	for i in 620:
		var t: Dictionary = things[helpers.pick_random() if i % 12 == 0 else who.pick_random()]
		var s: Vector3 = streets.pick_random()
		var g := {thing = t, sprite = sprite_of(t, Vector2(randf_range(s.y, s.z), s.x + randf_range(-32, 36))), to = Vector2.ZERO, speed = randf_range(26, 52), step = 0.0, dir = 0, cheer = 0.0}
		aim(g)
		guests.append(g)
	for i in 5:
		var t: Dictionary = things["car/" + ["bus1", "bus2", "bus3", "van", "truck"][i]]
		cars.append([sprite_of(t, Vector2(0, road.x if i % 2 == 0 else road.y)), t, i])
	add_child(cam)
	cam.position = gate - Vector2(0, 260)
	add_child(night)
	lights.visible = false
	var layer := CanvasLayer.new()
	add_child(layer)
	for l in [hud, card]:
		layer.add_child(l)
		var box := StyleBoxFlat.new()
		box.bg_color = Color("242c34e6")
		box.set_content_margin_all(12)
		l.add_theme_stylebox_override("normal", box)
		l.add_theme_font_size_override("font_size", 20)
	hud.position = Vector2(12, 12)
	hud.add_theme_color_override("font_color", Color("fdee9c"))
	card.visible = false
	add_child(lights)
	if shot.size() >= 6 and shot[0] == "--shot":
		cam.position = Vector2(float(shot[2]), float(shot[3]))
		cam.zoom = Vector2.ONE * float(shot[4])
		if shot.size() > 6: set_night(true)

func sprite_of(t: Dictionary, at: Vector2) -> Sprite2D:
	if t.tex == null: t.tex = picture(t.file)
	var s := Sprite2D.new()
	s.texture = t.tex
	s.centered = false
	s.hframes = t.cols
	s.vframes = ceili(float(t.frames) / t.cols)
	s.offset = -t.foot
	s.position = at
	world.add_child(s)
	return s

func put(key: String, at: Vector2) -> void:
	if not things.has(key): return
	var t: Dictionary = things[key]
	var s := sprite_of(t, at)
	placed.append([t, at])
	if t.frames > 1: moving.append([s, t, randf() * 10.0])

func set_night(on: bool) -> void:
	night.color = Color("5c54a4") if on else Color.WHITE
	lights.visible = on
	if on and lights.get_child_count() == 0:
		glow_tex = GradientTexture2D.new()
		glow_tex.fill = GradientTexture2D.FILL_RADIAL
		glow_tex.fill_from = Vector2(.5, .5)
		glow_tex.fill_to = Vector2(1, .5)
		glow_tex.gradient = Gradient.new()
		glow_tex.gradient.set_color(0, Color(1, .74, .36, .62))
		glow_tex.gradient.set_color(1, Color(0, 0, 0, 0))
		var add := CanvasItemMaterial.new()
		add.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
		for p in placed:
			var t: Dictionary = p[0]
			var lamp: bool = t.id.begins_with("lamp")
			if not lamp and t.kind not in ["ride", "shop", "game", "house"]: continue
			var s := Sprite2D.new()
			s.texture = glow_tex
			s.material = add
			s.position = p[1] - Vector2(0, t.h * (.75 if lamp else .45))
			s.scale = Vector2.ONE * (2.8 if lamp else minf(t.w, t.h) * 1.7 / 64.0)
			lights.add_child(s)

func way(x: int, y: int) -> String:
	return "." if y < 0 or y >= rows.size() or x < 0 or x >= rows[0].length() else rows[y][x]

func _draw() -> void:  # the ground is painted once and stays
	for y in rows.size():
		for x in rows[0].length():
			var g := (x * 7 + y * 13 + x * y) % 11
			var at := Rect2(x * TILE, y * TILE, TILE, TILE)
			draw_texture_rect_region(grass, at, Rect2((0 if g > 4 else g) * TILE, 0, TILE, TILE))
			var c := way(x, y)
			if c == ".": continue
			var bits := int(way(x, y - 1) != ".") | int(way(x + 1, y) != ".") << 1 | int(way(x, y + 1) != ".") << 2 | int(way(x - 1, y) != ".") << 3
			draw_texture_rect_region(ground_tex[WAYS[c.unicode_at(0) - 97]], at, Rect2(bits * TILE, 0, TILE, TILE))

func aim(g: Dictionary) -> void:
	var at: Vector2 = g.sprite.position
	var s := 0
	for i in streets.size():
		if absf(streets[i].x - at.y) < absf(streets[s].x - at.y): s = i
	for a in avenues:
		if absf(a.x - at.x) < 20 and randf() < .6:
			var n := clampi(s + [-1, 1].pick_random(), 0, streets.size() - 1)
			g.to = Vector2(a.x + randf_range(-34, 34), streets[n].x + randf_range(-30, 34))
			return
	if randf() < .3: g.to = Vector2(avenues.pick_random().x, at.y)
	else: g.to = Vector2(clampf(at.x + randf_range(-420, 420), streets[s].y, streets[s].z), streets[s].x + randf_range(-32, 36))

func walk(g: Dictionary, dt: float) -> void:
	var s: Sprite2D = g.sprite
	if g.cheer > 0:
		g.cheer -= dt
		s.frame = 4 + int(g.cheer * 6) % 2
		return
	var way_: Vector2 = g.to - s.position
	if way_.length() < 3:
		if randf() < .2: g.cheer = 1.6
		if randf() < .3: coin(s.position)
		aim(g)
		return
	var v: Vector2 = way_.normalized() * g.speed * dt
	s.position += v
	g.step += v.length() / 7.0
	g.dir = (1 if way_.x < 0 else 2) if absf(way_.x) > absf(way_.y) else (3 if way_.y < 0 else 0)
	s.frame = g.dir * 6 + int(g.step) % 4

func coin(at: Vector2) -> void:
	var n := randi_range(2, 9)
	money += n
	var l := Label.new()
	l.text = "+$%d" % n
	l.position = at - Vector2(10, 62)
	l.add_theme_color_override("font_color", Color("ffec78"))
	l.add_theme_color_override("font_outline_color", Color("40200c"))
	l.add_theme_constant_override("outline_size", 4)
	l.add_theme_font_size_override("font_size", 12)
	add_child(l)
	var tw := create_tween()
	tw.tween_property(l, "position:y", l.position.y - 22, 1.2)
	tw.tween_callback(l.queue_free)

func _process(real: float) -> void:
	var dt := 1 / 30.0 if shot.size() else minf(real, .05)
	clock += dt
	for m in moving: m[0].frame = int((clock + m[2]) * m[1].fps) % m[1].frames
	if not stopped:
		for g in guests: walk(g, dt)
	var far: float = rows[0].length() * TILE + 500.0
	for c in cars:
		var x := fmod(clock * (70 + 14 * c[2]) + c[2] * 900, far)
		c[0].position.x = x - 250 if c[2] % 2 == 0 else far - 250 - x
		c[0].flip_h = c[2] % 2 == 1
		c[0].frame = int(clock * 8) % c[1].frames
	var k := Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	cam.position = (cam.position + k * 700 * dt / cam.zoom.x).clamp(Vector2.ZERO, Vector2(rows[0].length(), rows.size()) * TILE)
	hud.text = "$ %d     %d guests     %d rides" % [money, guests.size(), placed.filter(func(p): return p[0].kind == "ride").size()] if Engine.get_process_frames() % 15 == 0 or hud.text == "" else hud.text
	if shot.size() >= 6 and clock >= float(shot[5]):
		await RenderingServer.frame_post_draw
		get_viewport().get_texture().get_image().save_png(shot[1])
		get_tree().quit()

func _unhandled_input(e: InputEvent) -> void:
	if e is InputEventMouseMotion and e.button_mask & MOUSE_BUTTON_MASK_LEFT: cam.position -= e.relative / cam.zoom
	if e is InputEventMagnifyGesture: cam.zoom = (cam.zoom * e.factor).clamp(Vector2.ONE * .25, Vector2.ONE * 4)
	if e is InputEventMouseButton:
		if e.pressed and e.button_index in [MOUSE_BUTTON_WHEEL_UP, MOUSE_BUTTON_WHEEL_DOWN]:
			var z := [.25, .5, 1.0, 2.0, 3.0, 4.0]
			var i: int = clampi(z.bsearch(cam.zoom.x) + (1 if e.button_index == MOUSE_BUTTON_WHEEL_UP else -1), 0, 5)
			var m := get_global_mouse_position()
			cam.position = m + (cam.position - m) * cam.zoom.x / z[i]
			cam.zoom = Vector2.ONE * z[i]
		if e.button_index == MOUSE_BUTTON_LEFT:
			if e.pressed: down = e.position
			elif down.distance_to(e.position) < 5: tell(get_global_mouse_position())
	if e is InputEventKey and e.pressed and not e.echo:
		if e.keycode == KEY_TAB: set_night(not lights.visible)
		if e.keycode == KEY_SPACE: stopped = not stopped

func tell(m: Vector2) -> void:
	card.visible = false
	var front := -1.0
	for p in placed:
		var t: Dictionary = p[0]
		if t.kind in ["deco", "tree"] or p[1].y < front: continue
		if Rect2(p[1] - t.foot, Vector2(t.w, t.h)).has_point(m):
			front = p[1].y
			card.text = "%s\n%s" % [t.name, t.place]
			card.visible = true
			card.position = Vector2(12, get_viewport_rect().size.y - 92)
