class_name GameUI
extends CanvasLayer
## Everything drawn over the game: clock, hotbar, speech, and every menu.

signal advanced
signal closed

var main: Node
var root := Control.new()
var hud := Control.new()
var modal: Control
var modal_name := ""
var speech: Control
var speech_text: Label
var speech_busy := false
var typing: Tween
var curtain := ColorRect.new()
var curtain_text: Label
var cards_open := false
var picture: TextureRect
var scene_art: TextureRect
var slots: Array = []
var toasts := VBoxContainer.new()
var prompt: Label
var prompt_box: Control
var clock: Control
var energy: Control
var quest_box: VBoxContainer
var quest_sheet: Control
var touch_ui: Control
var guide: Control
var tab := "bag"
var picked := -1
var detail: VBoxContainer
var person := ""


func _ready() -> void:
	layer = 5
	process_mode = Node.PROCESS_MODE_ALWAYS
	root.set_anchors_preset(Control.PRESET_FULL_RECT)
	root.theme = UiKit.theme()
	root.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(root)
	hud.set_anchors_preset(Control.PRESET_FULL_RECT)
	hud.mouse_filter = Control.MOUSE_FILTER_IGNORE
	hud.visible = false
	root.add_child(hud)
	_build_hud()
	curtain.color = Color(0.05, 0.02, 0.10, 0.0)
	curtain.set_anchors_preset(Control.PRESET_FULL_RECT)
	curtain.mouse_filter = Control.MOUSE_FILTER_IGNORE
	curtain.z_index = 50
	root.add_child(curtain)
	curtain_text = UiKit.label("", 34, UiKit.CREAM, UiKit.title_font(), 760)
	curtain_text.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	curtain_text.set_anchors_preset(Control.PRESET_CENTER)
	curtain_text.grow_horizontal = Control.GROW_DIRECTION_BOTH
	curtain_text.grow_vertical = Control.GROW_DIRECTION_BOTH
	curtain_text.modulate.a = 0.0
	curtain.add_child(curtain_text)
	Game.toast.connect(toast)
	Game.changed.connect(_on_changed)
	Game.quest_event.connect(_on_quest)
	Game.level_up.connect(func(s: String, l: int) -> void:
		toast("%s is now level %d" % [DB.SKILLS[s], l], "")
		Sound.play("level"))


func busy() -> bool:
	return scene_art != null or modal != null or speech != null or cards_open or curtain.color.a > 0.05


# HUD --------------------------------------------------------------------------

func _build_hud() -> void:
	# Clock, top right.
	clock = Clock.new()
	clock.set_anchors_preset(Control.PRESET_TOP_RIGHT)
	clock.position = Vector2(-236, 14)
	clock.size = Vector2(222, 104)
	hud.add_child(clock)
	var menu_btn := UiKit.button("Menu", func() -> void: open_menu("bag"), 104)
	menu_btn.focus_mode = Control.FOCUS_NONE
	menu_btn.set_anchors_preset(Control.PRESET_TOP_RIGHT)
	menu_btn.position = Vector2(-118, 126)
	hud.add_child(menu_btn)
	# Current goals, top left.
	quest_sheet = UiKit.Torn.new()
	quest_sheet.calm = true
	quest_sheet.fill = Color(0.082, 0.043, 0.153, 0.80)
	quest_sheet.position = Vector2(14, 14)
	hud.add_child(quest_sheet)
	quest_box = VBoxContainer.new()
	quest_box.position = Vector2(18, 13)
	quest_box.add_theme_constant_override("separation", 1)
	quest_box.mouse_filter = Control.MOUSE_FILTER_IGNORE
	quest_sheet.add_child(quest_box)
	guide = Guide.new()
	guide.ui = self
	guide.set_anchors_preset(Control.PRESET_FULL_RECT)
	hud.add_child(guide)
	# Hotbar.
	var bar := HBoxContainer.new()
	bar.add_theme_constant_override("separation", 3)
	bar.set_anchors_preset(Control.PRESET_CENTER_BOTTOM)
	bar.grow_horizontal = Control.GROW_DIRECTION_BOTH
	bar.grow_vertical = Control.GROW_DIRECTION_BEGIN
	bar.position.y = -14
	hud.add_child(bar)
	for i in 10:
		var s := UiKit.Slot.new()
		s.key_hint = str((i + 1) % 10)
		s.focus_mode = Control.FOCUS_NONE
		s.pressed.connect(func() -> void: main.select(i))
		bar.add_child(s)
		slots.append(s)
	energy = EnergyBar.new()
	energy.set_anchors_preset(Control.PRESET_BOTTOM_RIGHT)
	energy.position = Vector2(-52, -226)
	energy.size = Vector2(34, 210)
	hud.add_child(energy)
	prompt_box = UiKit.Torn.new()
	prompt_box.calm = true
	prompt_box.visible = false
	hud.add_child(prompt_box)
	prompt = UiKit.label("", 21, UiKit.CREAM, UiKit.bold_font())
	prompt.position = Vector2(20, 10)
	prompt_box.add_child(prompt)
	toasts.set_anchors_preset(Control.PRESET_BOTTOM_LEFT)
	toasts.grow_vertical = Control.GROW_DIRECTION_BEGIN
	toasts.position = Vector2(16, -92)
	toasts.add_theme_constant_override("separation", 5)
	toasts.mouse_filter = Control.MOUSE_FILTER_IGNORE
	hud.add_child(toasts)


class Clock extends Control:
	func _ready() -> void:
		mouse_filter = Control.MOUSE_FILTER_IGNORE

	func _draw() -> void:
		if Game.S.is_empty():
			return
		var f := UiKit.bold_font()
		var pts := PackedVector2Array([Vector2(4, 3), Vector2(size.x - 2, 0), Vector2(size.x, size.y - 4), Vector2(0, size.y)])
		var sh := PackedVector2Array()
		for p in pts:
			sh.append(p + Vector2(4, 6))
		draw_colored_polygon(sh, Color(0.02, 0, 0.05, 0.4))
		draw_colored_polygon(pts, Color(0.082, 0.043, 0.153, 0.90))
		pts.append(pts[0])
		draw_polyline(pts, UiKit.GOLD_DIM, 2.0, true)
		var day := "%s %d, %s" % [DB.SEASONS[Game.season()], Game.day_of_season(), DB.WEEKDAYS[Game.S.day % 7]]
		draw_string(f, Vector2(16, 28), day, HORIZONTAL_ALIGNMENT_LEFT, -1, 20, UiKit.LILAC)
		draw_string(UiKit.title_font(), Vector2(16, 62), Game.clock_text(), HORIZONTAL_ALIGNMENT_LEFT, -1, 32, UiKit.CREAM if Game.S.min < 1380 else UiKit.RED)
		draw_string(f, Vector2(16, 90), "%s coins" % _commas(Game.S.coins), HORIZONTAL_ALIGNMENT_LEFT, -1, 21, UiKit.GOLD)
		_weather(Vector2(size.x - 40, 50))

	static func _commas(n: int) -> String:
		var s := str(n)
		var out := ""
		while s.length() > 3:
			out = "," + s.right(3) + out
			s = s.left(-3)
		return s + out

	func _weather(c: Vector2) -> void:
		var w: String = Game.S.weather
		if Game.is_dark() and w == "sun":
			draw_circle(c, 15, UiKit.CREAM)
			draw_circle(c + Vector2(7, -5), 13, Color(0.082, 0.043, 0.153))
			return
		if w == "sun":
			for i in 8:
				var d := Vector2.from_angle(TAU * i / 8 + 0.2)
				draw_line(c + d * 15, c + d * 21, UiKit.GOLD, 3.5)
			draw_circle(c, 11, UiKit.GOLD)
			return
		for p: Array in [[-9, 0, 9], [3, -5, 12], [12, 1, 8]]:
			draw_circle(c + Vector2(p[0], p[1] - 4), p[2], Color("b9c2ee"))
		for i in 3:
			var p := c + Vector2(-10 + i * 10, 11)
			if w == "snow":
				draw_circle(p + Vector2(0, 3), 2.8, Color.WHITE)
			else:
				draw_line(p, p + Vector2(-3, 9), Color("8fe4ff"), 2.5)


## A gold arrow: over the place you are heading for, or at the edge of the screen pointing that way.
class Guide extends Control:
	var ui: GameUI

	func _ready() -> void:
		mouse_filter = Control.MOUSE_FILTER_IGNORE

	func _process(_d: float) -> void:
		queue_redraw()

	func _draw() -> void:
		var m: Node = ui.main
		if not m.playing or m.works or m.world == null or ui.busy() or m.fishing:
			return
		var h: Hero = m.world.hero
		var t: Vector2i = Game.guide_spot(h.tile())
		if t.x < 0:
			return
		var to := Vector3(t.x + 0.5, 0, t.y + 0.5)
		var bob := sin(Time.get_ticks_msec() * 0.005) * 5.0
		var flat := Vector2(to.x - h.position.x, to.z - h.position.z)
		if flat.length() < 2.2:
			return
		var p: Vector2 = h.cam.unproject_position(to + Vector3(0, 2.4, 0))
		var room := Rect2(Vector2(70, 130), size - Vector2(140, 270))
		if room.has_point(p) and not h.cam.is_position_behind(to):
			_arrow(p + Vector2(0, bob), PI * 0.5, 1.0)
			return
		var y := deg_to_rad(Hero.YAW)
		var dir := Vector2(flat.x * cos(y) - flat.y * sin(y), (flat.x * sin(y) + flat.y * cos(y)) * 0.7).normalized()
		var c := size * 0.5
		var k := minf((size.x * 0.5 - 90.0) / maxf(0.01, absf(dir.x)), (size.y * 0.5 - 130.0) / maxf(0.01, absf(dir.y)))
		_arrow(c + dir * (k + bob), dir.angle(), 1.25)

	func _arrow(at: Vector2, angle: float, k: float) -> void:
		var shape := PackedVector2Array([Vector2(18, 0), Vector2(-10, -14), Vector2(-4, 0), Vector2(-10, 14)])
		for pass_n in 2:
			var pts := PackedVector2Array()
			for v in shape:
				pts.append(at + (v * k * (1.45 if pass_n == 0 else 1.0)).rotated(angle))
			draw_colored_polygon(pts, UiKit.INK if pass_n == 0 else UiKit.GOLD)


class EnergyBar extends Control:
	func _ready() -> void:
		mouse_filter = Control.MOUSE_FILTER_PASS
		tooltip_text = "Energy"

	func _draw() -> void:
		if Game.S.is_empty():
			return
		var r := Rect2(Vector2.ZERO, size)
		draw_rect(Rect2(Vector2(4, 5), size), Color(0.02, 0, 0.05, 0.4))
		draw_rect(r, Color(0.082, 0.043, 0.153, 0.92))
		var k: float = Game.S.energy / Game.energy_max()
		var c := UiKit.GREEN if k > 0.5 else (UiKit.GOLD if k > 0.2 else UiKit.RED)
		var h := (size.y - 34) * k
		draw_rect(Rect2(6, size.y - 6 - h, size.x - 12, h), c)
		draw_rect(Rect2(6, size.y - 6 - h, 6, h), c.lightened(0.35))
		draw_rect(r, UiKit.GOLD_DIM, false, 2.0)
		# A little leaf on top, to say what it is without a label.
		var o := Vector2(size.x * 0.5, 15)
		draw_colored_polygon(PackedVector2Array([o + Vector2(0, -9), o + Vector2(7, -1), o + Vector2(0, 9), o + Vector2(-7, -1)]), UiKit.GREEN)
		draw_line(o + Vector2(0, -7), o + Vector2(0, 10), UiKit.INK, 1.5)


func _on_changed(what: String) -> void:
	match what:
		"clock", "coins": clock.queue_redraw()
		"energy", "skills": energy.queue_redraw()
		"bag", "tools", "water": refresh_bar()
		"quests": refresh_quests()


func refresh_all() -> void:
	clock.queue_redraw()
	energy.queue_redraw()
	refresh_bar()
	refresh_quests()


func refresh_bar() -> void:
	if Game.S.is_empty():
		return
	for i in 10:
		slots[i].on = i == Game.S.sel
		slots[i].show_item(Game.S.bag[i])


func refresh_quests() -> void:
	if Game.S.is_empty():
		return
	for c: Node in quest_box.get_children():
		c.free()
	var shown := 0
	var ids: Array = Game.active_quests()
	# Ready ones first, because those are good news.
	ids.sort_custom(func(a: String, b: String) -> bool: return int(Game.goals_met(a)) > int(Game.goals_met(b)))
	for id: String in ids:
		if shown >= 3:
			break
		shown += 1
		var q: Dictionary = Story.QUESTS[id]
		quest_box.add_child(UiKit.label(q.t, 19, UiKit.GOLD, UiKit.title_font()))
		if Game.goals_met(id) and q.turn_in != "":
			quest_box.add_child(UiKit.label("Speak to %s" % who_name(q.turn_in), 17, UiKit.GREEN, null, 268))
			continue
		for g: Dictionary in q.goals:
			var p := mini(Game.progress(g), g.n)
			if p >= g.n:
				continue
			quest_box.add_child(UiKit.label(g.label + ("  %d/%d" % [p, g.n] if g.n > 1 else ""), 17, UiKit.CREAM, null, 268))
			break
	if ids.size() > 3:
		quest_box.add_child(UiKit.label("%d more in the journal" % (ids.size() - 3), 15, UiKit.LILAC))
	quest_sheet.visible = shown > 0
	await get_tree().process_frame
	if is_instance_valid(quest_box):
		quest_sheet.size = quest_box.get_combined_minimum_size() + Vector2(36, 26)
		quest_sheet.queue_redraw()


static func who_name(who: String) -> String:
	return Story.ROBOT.n if who == "robot" else ("Shopkeeper Robot" if who == "bot" else Story.PEOPLE[who].n)


func set_prompt(text: String) -> void:
	prompt_box.visible = text != ""
	if text == "" or prompt.text == text:
		return
	prompt.text = text
	var s := prompt.get_minimum_size() + Vector2(40, 20)
	prompt_box.size = s
	prompt_box.position = Vector2((root.size.x - s.x) * 0.5, root.size.y - 92 - s.y)
	prompt_box.queue_redraw()


func toast(text: String, icon_id: String) -> void:
	if not main.playing:
		return
	var row := PanelContainer.new()
	row.add_theme_stylebox_override("panel", UiKit.box(Color(0.10, 0.055, 0.18, 0.92), Color("5c4488"), 1, 8))
	row.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var h := HBoxContainer.new()
	h.add_theme_constant_override("separation", 8)
	row.add_child(h)
	if icon_id != "" and Art.icon(icon_id):
		h.add_child(UiKit.icon(icon_id, 30))
	h.add_child(UiKit.label(text, 18))
	row.size_flags_horizontal = Control.SIZE_SHRINK_BEGIN
	toasts.add_child(row)
	while toasts.get_child_count() > 6:
		toasts.get_child(0).free()
	row.modulate.a = 0.0
	var tw := row.create_tween()
	tw.tween_property(row, "modulate:a", 1.0, 0.12)
	tw.tween_interval(3.2)
	tw.tween_property(row, "modulate:a", 0.0, 0.5)
	tw.tween_callback(row.queue_free)


func _on_quest(id: String, kind: String) -> void:
	if not main.playing:
		return
	var q: Dictionary = Story.QUESTS[id]
	match kind:
		"new": _banner("New in the journal", q.t)
		"ready": toast("%s: speak to %s" % [q.t, who_name(q.turn_in)], "")
		"done":
			_banner("Finished", q.t)
			Sound.play("quest")


var _banners := []
var _banner_on := false


func _banner(small: String, big: String) -> void:
	_banners.append([small, big])
	if _banner_on:
		return
	_banner_on = true
	while _banners.size() > 0:
		var b: Array = _banners.pop_front()
		var c := Control.new()
		c.mouse_filter = Control.MOUSE_FILTER_IGNORE
		c.size = Vector2(620, 96)
		c.position = Vector2((root.size.x - 620) * 0.5, 84)
		c.z_index = 20
		root.add_child(c)
		var s := UiKit.stroke(Color("7a3a8c") if b[0] != "Finished" else Color("2f7a4c"), randf() * 9.0)
		s.size = c.size
		c.add_child(s)
		for l: Array in [[b[0], 19, 12, UiKit.CREAM, UiKit.bold_font()], [b[1], 38, 33, UiKit.CREAM, UiKit.title_font()]]:
			var t := UiKit.label(l[0], l[1], l[3], l[4])
			t.size = Vector2(620, 40)
			t.position = Vector2(-22, l[2])
			t.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
			c.add_child(t)
		c.modulate.a = 0.0
		c.scale = Vector2(0.9, 1.0)
		c.pivot_offset = c.size * 0.5
		var tw := c.create_tween()
		tw.set_parallel()
		tw.tween_property(c, "modulate:a", 1.0, 0.2)
		tw.tween_property(c, "scale", Vector2.ONE, 0.25).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
		tw.chain().tween_interval(1.7)
		tw.chain().tween_property(c, "modulate:a", 0.0, 0.35)
		await tw.finished
		c.queue_free()
	_banner_on = false


# Speech -----------------------------------------------------------------------

func _input(e: InputEvent) -> void:
	if speech == null and not cards_open:
		return
	var go := e.is_action_pressed("use") or e.is_action_pressed("interact") or e.is_action_pressed("ui_accept") or e.is_action_pressed("cancel")
	if e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT:
		go = true
	if e is InputEventScreenTouch and e.pressed:
		go = true
	if go:
		get_viewport().set_input_as_handled()
		if typing and typing.is_running():
			typing.kill()
			if speech_text:
				speech_text.visible_ratio = 1.0
			if cards_open:
				curtain_text.modulate.a = 1.0
			typing = null
		else:
			advanced.emit()


## A picture that fills the screen behind a conversation. Pass "" to take it away.
func backdrop(id: String) -> void:
	if scene_art:
		var old := scene_art
		scene_art = null
		var tw := create_tween()
		tw.tween_property(old, "modulate:a", 0.0, 0.6)
		tw.tween_callback(old.queue_free)
	if id == "":
		return
	scene_art = TextureRect.new()
	scene_art.texture = load("res://pictures/%s.jpg" % id)
	scene_art.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	scene_art.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED
	scene_art.set_anchors_preset(Control.PRESET_FULL_RECT)
	scene_art.mouse_filter = Control.MOUSE_FILTER_IGNORE
	scene_art.modulate.a = 0.0
	root.add_child(scene_art)
	root.move_child(scene_art, hud.get_index() + 1)
	create_tween().tween_property(scene_art, "modulate:a", 1.0, 1.4)


## Shows lines one at a time. Lines starting with "@" are the player's.
const FACE_W := 312.0


func say(who: String, lines: Array) -> void:
	for raw: String in lines:
		var mine := raw.begins_with("@")
		var line: String = raw.trim_prefix("@")
		if speech:
			speech.queue_free()
		speech = Control.new()
		speech.set_anchors_preset(Control.PRESET_FULL_RECT)
		speech.mouse_filter = Control.MOUSE_FILTER_STOP
		root.add_child(speech)
		var w := minf(980.0, root.size.x - 40.0)
		var box := UiKit.Torn.new()
		box.size = Vector2(w, 176)
		box.position = Vector2((root.size.x - w) * 0.5, root.size.y - 200)
		box.seed_value = 7
		speech.add_child(box)
		var face_id := "newcomer" if mine else who
		var left := 26.0
		if face_id != "":
			var f := TextureRect.new()
			f.texture = Art.face(face_id)
			f.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
			f.size = Vector2(FACE_W, FACE_W * 630.0 / 532.0)
			f.position = Vector2(-6.0 if not mine else w - FACE_W + 6.0, 171.0 - f.size.y)
			f.flip_h = mine
			f.mouse_filter = Control.MOUSE_FILTER_IGNORE
			box.add_child(f)
			left = FACE_W + 8.0 if not mine else 30.0
			var name_bar := UiKit.stroke(Color("2f6a9c") if mine else Color("a8472c"), face_id.length() * 1.3)
			name_bar.size = Vector2(300, 52)
			name_bar.position = Vector2(left - 26, -28)
			box.add_child(name_bar)
			var nm := UiKit.label(Game.S.name if mine else who_name(who), 28, UiKit.CREAM, UiKit.title_font())
			nm.position = Vector2(left + 4, -23)
			box.add_child(nm)
		speech_text = UiKit.label(line, 24, UiKit.CREAM, null, w - left - (30.0 if not mine else FACE_W + 8.0))
		speech_text.position = Vector2(left, 32)
		speech_text.size = Vector2(w - left - (30.0 if not mine else FACE_W + 8.0), 120)
		box.add_child(speech_text)
		var more := Arrow.new()
		more.position = Vector2(w - 42, 142)
		box.add_child(more)
		speech_text.visible_ratio = 0.0
		typing = create_tween()
		typing.tween_property(speech_text, "visible_ratio", 1.0, line.length() * 0.018)
		_murmur(face_id, line.length())
		await advanced
	if speech:
		speech.queue_free()
		speech = null
		speech_text = null


class Arrow extends Control:
	func _process(_d: float) -> void:
		queue_redraw()

	func _draw() -> void:
		var y := sin(Time.get_ticks_msec() * 0.006) * 3.0
		draw_colored_polygon(PackedVector2Array([Vector2(0, y), Vector2(18, y), Vector2(9, 11 + y)]), UiKit.GOLD)


const PITCH := {"robot": 0.62, "bot": 1.5, "baker": 0.95, "carpenter": 1.08, "smith": 0.72, "cook": 1.15, "fisher": 0.66, "gardener": 1.22, "librarian": 1.18, "shopkeeper": 1.36, "newcomer": 1.05}


func _murmur(who: String, length: int) -> void:
	if who == "":
		return
	for i in clampi(int(length / 9.0), 1, 9):
		if speech == null or typing == null or not typing.is_running():
			return
		Sound.play("voice_bot" if who in ["robot", "bot"] else "voice", -14.0, 0.0)
		for p: AudioStreamPlayer in Sound.players:
			if p.playing and p.stream == Sound._stream("voice_bot" if who in ["robot", "bot"] else "voice"):
				p.pitch_scale = PITCH.get(who, 1.0) + randf_range(-0.08, 0.08)
		await get_tree().create_timer(randf_range(0.10, 0.17)).timeout


## Full-screen lines over black, for the opening and the ending.
func cards(lines: Array, keep_dark := false) -> void:
	cards_open = true
	hud.visible = false
	curtain.mouse_filter = Control.MOUSE_FILTER_STOP
	var tw := create_tween()
	tw.tween_property(curtain, "color:a", 1.0, 0.6)
	await tw.finished
	var showing := ""
	for l: Variant in lines:
		var art: String = "" if l is String else l[0]
		if art != showing:
			showing = art
			await _picture(art)
		curtain_text.text = Game.fill(l if l is String else l[1])
		curtain_text.modulate.a = 0.0
		await get_tree().process_frame
		curtain_text.position.y = (root.size.y - curtain_text.size.y) * 0.5 if art == "" else root.size.y * 0.735
		typing = create_tween()
		typing.tween_property(curtain_text, "modulate:a", 1.0, 0.7)
		await advanced
		if typing:
			typing.kill()
		var out := create_tween()
		out.tween_property(curtain_text, "modulate:a", 0.0, 0.3)
		await out.finished
	await _picture("")
	curtain_text.modulate.a = 0.0
	cards_open = false
	if not keep_dark:
		await lift()


func _picture(id: String) -> void:
	if picture:
		var old := picture
		picture = null
		var tw := create_tween()
		tw.tween_property(old, "modulate:a", 0.0, 0.35)
		await tw.finished
		old.queue_free()
	if id == "":
		return
	picture = TextureRect.new()
	picture.texture = load("res://pictures/%s.jpg" % id)
	picture.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	picture.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	var h := root.size.y * 0.62
	picture.size = Vector2(h * 1.6, h)
	picture.position = Vector2((root.size.x - h * 1.6) * 0.5, root.size.y * 0.07)
	picture.pivot_offset = picture.size * 0.5
	picture.mouse_filter = Control.MOUSE_FILTER_IGNORE
	picture.modulate.a = 0.0
	curtain.add_child(picture)
	curtain.move_child(picture, 0)
	create_tween().tween_property(picture, "modulate:a", 1.0, 0.8)
	picture.create_tween().tween_property(picture, "scale", Vector2(1.04, 1.04), 14.0)


func lift() -> void:
	curtain.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var tw := create_tween()
	tw.tween_property(curtain, "color:a", 0.0, 0.7)
	await tw.finished
	hud.visible = main.playing


func dark() -> void:
	curtain.mouse_filter = Control.MOUSE_FILTER_STOP
	curtain_text.modulate.a = 0.0
	var tw := create_tween()
	tw.tween_property(curtain, "color:a", 1.0, 0.45)
	await tw.finished


## Quick fade with one line on it. Returns while still dark, then lifts by itself.
func blink(text: String) -> void:
	curtain_text.text = text
	var tw := create_tween().set_parallel()
	tw.tween_property(curtain, "color:a", 1.0, 0.3)
	tw.tween_property(curtain_text, "modulate:a", 1.0, 0.3)
	tw.chain().tween_interval(0.9)
	await tw.finished
	var out := create_tween().set_parallel()
	out.tween_property(curtain, "color:a", 0.0, 0.4)
	out.tween_property(curtain_text, "modulate:a", 0.0, 0.3)


# Menus: shared parts ----------------------------------------------------------

func open(title: String, tone: Color, size: Vector2, id := "") -> VBoxContainer:
	_drop()
	modal_name = id
	modal = Control.new()
	modal.set_anchors_preset(Control.PRESET_FULL_RECT)
	modal.mouse_filter = Control.MOUSE_FILTER_STOP
	root.add_child(modal)
	var shade := ColorRect.new()
	shade.color = Color(0.04, 0.01, 0.09, 0.55)
	shade.set_anchors_preset(Control.PRESET_FULL_RECT)
	shade.mouse_filter = Control.MOUSE_FILTER_IGNORE
	modal.add_child(shade)
	size = Vector2(minf(size.x, root.size.x - 24), minf(size.y, root.size.y - 56))
	var sheet := UiKit.Torn.new()
	sheet.size = size
	sheet.position = ((root.size - size) * 0.5 + Vector2(0, 14)).round()
	modal.add_child(sheet)
	var st := UiKit.stroke(tone, title.length() * 0.7 + 1.0)
	var tw := UiKit.title_font().get_string_size(title, HORIZONTAL_ALIGNMENT_LEFT, -1, 40).x
	st.size = Vector2(tw + 130, 70)
	st.position = Vector2(-16, -36)
	sheet.add_child(st)
	var tl := UiKit.label(title, 40, UiKit.CREAM, UiKit.title_font())
	tl.position = Vector2(24, -30)
	sheet.add_child(tl)
	var x := UiKit.button("Close", close, 92)
	x.position = Vector2(size.x - 112, -14)
	sheet.add_child(x)
	var body := VBoxContainer.new()
	body.add_theme_constant_override("separation", 10)
	body.position = Vector2(28, 50)
	body.size = size - Vector2(56, 76)
	sheet.add_child(body)
	sheet.scale = Vector2(0.97, 0.97)
	sheet.pivot_offset = size * 0.5
	create_tween().tween_property(sheet, "scale", Vector2.ONE, 0.12).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	return body


func _drop() -> void:
	if modal:
		modal.queue_free()
		modal = null


func close() -> void:
	if modal_name == "must":
		return
	_drop()
	Sound.play("click", -8.0)
	closed.emit()


func focus_first(n: Node) -> void:
	await get_tree().process_frame
	if not is_instance_valid(n):
		return
	for b: Node in n.find_children("*", "Button", true, false):
		if not (b as Button).disabled and (b as Button).focus_mode != Control.FOCUS_NONE and b.is_visible_in_tree():
			(b as Button).grab_focus()
			return


func scroller(parent: Node, height := 0.0) -> VBoxContainer:
	var s := ScrollContainer.new()
	s.size_flags_vertical = Control.SIZE_EXPAND_FILL
	s.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	s.custom_minimum_size.y = height
	s.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	s.follow_focus = true
	parent.add_child(s)
	var pad := MarginContainer.new()
	pad.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	pad.add_theme_constant_override("margin_right", 14)
	pad.add_theme_constant_override("margin_left", 4)
	pad.add_theme_constant_override("margin_top", 4)
	pad.add_theme_constant_override("margin_bottom", 4)
	s.add_child(pad)
	var v := VBoxContainer.new()
	v.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	v.add_theme_constant_override("separation", 6)
	pad.add_child(v)
	return v


## One line in a list: icon, name, small text, what it costs, and a button.
func row(list: Node, icon_id: String, name_text: String, small: String, need: Dictionary, action_text: String, action: Callable, allowed := true) -> void:
	var p := PanelContainer.new()
	p.add_theme_stylebox_override("panel", UiKit.box(Color("24153f"), Color("3f2c66"), 1, 9))
	list.add_child(p)
	var h := HBoxContainer.new()
	h.add_theme_constant_override("separation", 12)
	p.add_child(h)
	if icon_id != "":
		h.add_child(UiKit.icon(icon_id, 52))
	var v := VBoxContainer.new()
	v.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	v.alignment = BoxContainer.ALIGNMENT_CENTER
	v.add_theme_constant_override("separation", -1)
	h.add_child(v)
	v.add_child(UiKit.label(name_text, 21, UiKit.CREAM, UiKit.bold_font()))
	if small != "":
		var s := UiKit.label(small, 17, UiKit.LILAC)
		s.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		v.add_child(s)
	if not need.is_empty():
		var c := HFlowContainer.new()
		c.add_theme_constant_override("h_separation", 12)
		v.add_child(c)
		for id: String in need:
			var have: int = Game.S.coins if id == "coins" else Game.total(id)
			var one := HBoxContainer.new()
			one.add_theme_constant_override("separation", 3)
			if id != "coins":
				one.add_child(UiKit.icon(id, 26))
			one.add_child(UiKit.label("%d coins" % need[id] if id == "coins" else ("%s x%d" % [DB.name_of(id), need[id]] if have >= need[id] else "%s %d of %d" % [DB.name_of(id), have, need[id]]), 16, UiKit.GREEN if have >= need[id] else UiKit.RED))
			c.add_child(one)
	if action_text != "":
		var b := UiKit.button(action_text, action, 112)
		b.disabled = not allowed
		b.size_flags_vertical = Control.SIZE_SHRINK_CENTER
		h.add_child(b)


func bag_grid(on_press: Callable, columns := 10, filter := Callable()) -> GridContainer:
	var g := GridContainer.new()
	g.columns = columns
	g.add_theme_constant_override("h_separation", 3)
	g.add_theme_constant_override("v_separation", 3)
	for i in Game.S.bag.size():
		var s := UiKit.Slot.new()
		s.show_item(Game.S.bag[i])
		s.key_hint = str((i + 1) % 10) if i < 10 else ""
		if filter.is_valid() and Game.S.bag[i] != null:
			s.dim = not filter.call(Game.S.bag[i])
		s.pressed.connect(on_press.bind(i))
		g.add_child(s)
	return g


func ask(title: String, text: String, options: Array) -> int:
	var body := open(title, Color("7a3a8c"), Vector2(620, 236), "must")
	body.add_child(UiKit.label(text, 22, UiKit.CREAM, null, 560))
	var h := HBoxContainer.new()
	h.add_theme_constant_override("separation", 12)
	h.size_flags_vertical = Control.SIZE_EXPAND | Control.SIZE_SHRINK_END
	body.add_child(h)
	for c: Node in modal.find_children("*", "Button", true, false):
		c.queue_free()
	var got := [-1]
	for i in options.size():
		h.add_child(UiKit.button(options[i], func() -> void:
			got[0] = i
			advanced.emit(), 150))
	focus_first(h)
	while got[0] < 0:
		await advanced
	modal_name = ""
	_drop()
	return got[0]


# The main menu ----------------------------------------------------------------

const TABS := [["bag", "Bag"], ["make", "Make"], ["journal", "Journal"], ["people", "People"], ["found", "Collection"], ["skills", "Skills"], ["map", "Map"], ["settings", "Settings"]]


func open_menu(which: String) -> void:
	if Game.S.is_empty():
		return
	tab = which
	picked = -1
	Sound.play("page", -6.0)
	var body := open(TABS.filter(func(t: Array) -> bool: return t[0] == which)[0][1], Color("7a3a8c"), Vector2(1090, 620), "menu")
	var tabs := HBoxContainer.new()
	tabs.add_theme_constant_override("separation", 4)
	body.add_child(tabs)
	for t: Array in TABS:
		var b := UiKit.button(t[1], open_menu.bind(t[0]), 108)
		if t[0] == which:
			b.add_theme_color_override("font_color", UiKit.GOLD)
			b.add_theme_stylebox_override("normal", UiKit.box(Color("4a2f7e"), UiKit.GOLD, 2))
		tabs.add_child(b)
	match which:
		"bag": _tab_bag(body)
		"make": _tab_make(body)
		"journal": _tab_journal(body)
		"people": _tab_people(body)
		"found": _tab_found(body)
		"skills": _tab_skills(body)
		"map": _tab_map(body)
		"settings": _tab_settings(body)
	for b: Node in tabs.get_children():
		if (b as Button).text == TABS.filter(func(t: Array) -> bool: return t[0] == which)[0][1]:
			(b as Button).grab_focus.call_deferred()


func _tab_bag(body: Node) -> void:
	var h := HBoxContainer.new()
	h.add_theme_constant_override("separation", 26)
	h.size_flags_vertical = Control.SIZE_EXPAND_FILL
	body.add_child(h)
	var left := VBoxContainer.new()
	left.add_theme_constant_override("separation", 12)
	h.add_child(left)
	left.add_child(bag_grid(_bag_press))
	var acts := HBoxContainer.new()
	acts.add_theme_constant_override("separation", 10)
	left.add_child(acts)
	acts.add_child(UiKit.button("Tidy the bag", func() -> void:
		Game.sort_bag()
		open_menu("bag"), 150))
	if Game.S.keys.size() > 0:
		left.add_child(UiKit.label("Keepsakes", 19, UiKit.LILAC, UiKit.bold_font()))
		var ks := HBoxContainer.new()
		left.add_child(ks)
		for k: String in Game.S.keys:
			var s := UiKit.Slot.new()
			s.show_item({"id": k, "n": 1})
			s.pressed.connect(func() -> void: _describe(k, 0, -1))
			ks.add_child(s)
	detail = VBoxContainer.new()
	detail.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	detail.add_theme_constant_override("separation", 6)
	h.add_child(detail)
	_describe("", 0, -1)


func _bag_press(i: int) -> void:
	if picked >= 0 and picked != i:
		Game.swap_slots(picked, i)
		picked = -1
		open_menu("bag")
		return
	picked = -1 if picked == i or Game.S.bag[i] == null else i
	for g: Node in modal.find_children("*", "GridContainer", true, false):
		for j in g.get_child_count():
			g.get_child(j).on = j == picked
			g.get_child(j).queue_redraw()
	var s: Variant = Game.S.bag[i]
	_describe(s.id if s != null else "", s.q if s != null else 0, i)


func _describe(id: String, q: int, i: int) -> void:
	for c: Node in detail.get_children():
		c.queue_free()
	if id == "":
		detail.add_child(UiKit.label("Choose something to see what it is. Choose a second pocket to swap the two.", 18, UiKit.LILAC, null, 300))
		return
	var it := DB.item(id)
	detail.add_child(UiKit.icon(id, 120))
	var nm: String = it.n
	if DB.TOOLS.has(id):
		nm = "%s %s" % [DB.TOOL_TIERS[Game.S.tools.get(id, 0)], it.n]
	elif q > 0:
		nm = "%s %s" % [DB.QUALITY[q], it.n.to_lower()]
	detail.add_child(UiKit.label(nm, 27, UiKit.CREAM, UiKit.title_font(), 310))
	detail.add_child(UiKit.label(it.d, 19, UiKit.LILAC, null, 310))
	if it.get("e", 0) > 0:
		detail.add_child(UiKit.label("Gives %d energy" % int(it.e * (1.0 + 0.15 * q)), 18, UiKit.GREEN))
	if it.p > 0 and it.k != "tool":
		detail.add_child(UiKit.label("Sells for %d" % Game.sell_price(id, q), 18, UiKit.GOLD))
	if id == "can":
		detail.add_child(UiKit.label("Water: %d of %d" % [Game.S.water, Game.can_capacity()], 18, Color("8fe4ff")))
	if it.get("e", 0) > 0 and i >= 0:
		detail.add_child(UiKit.button("Eat", func() -> void:
			if Game.eat(i):
				Sound.play("eat")
			open_menu("bag"), 120))


func _tab_make(body: Node) -> void:
	body.add_child(UiKit.label("Materials in your chests count too.", 18, UiKit.LILAC))
	var l := scroller(body)
	for r: Dictionary in DB.CRAFT:
		if not Game.unlocked(r.from):
			row(l, "", "Not learned yet", _how(r.from), {}, "", Callable(), false)
			continue
		var n := " x%d" % r.n if r.n > 1 else ""
		row(l, r.id, DB.name_of(r.id) + n, DB.item(r.id).d, r.need, "Make", func() -> void:
			if Game.craft(r):
				Sound.play("craft")
			open_menu("make"), Game.has_all(r.need))


func _how(from: String) -> String:
	if from.begins_with("lesson"):
		return "The old robot will teach you this."
	var p := from.split("_")
	if DB.SKILLS.has(p[0]):
		return "Reach level %s in %s." % [p[1], DB.SKILLS[p[0]].to_lower()]
	return "Reach %s hearts with %s." % [p[1], Story.PEOPLE[p[0]].n.to_lower()]


func _tab_journal(body: Node) -> void:
	var l := scroller(body)
	var fest := ""
	for k: String in Story.FESTIVALS:
		if k.begins_with("%d," % Game.season()):
			fest = "%s is on %s %s, from 2 pm." % [Story.FESTIVALS[k].n, DB.SEASONS[Game.season()], k.get_slice(",", 1)]
	l.add_child(UiKit.label(fest + "  Tomorrow looks %s." % {"sun": "clear", "rain": "wet", "snow": "snowy"}[Game.S.tomorrow], 19, UiKit.LILAC))
	for id: String in Game.active_quests():
		var q: Dictionary = Story.QUESTS[id]
		var top := HBoxContainer.new()
		top.add_theme_constant_override("separation", 16)
		l.add_child(top)
		top.add_child(UiKit.label(q.t, 26, UiKit.GOLD, UiKit.title_font()))
		if Game.followed() == id:
			if Game.guide_spot(Vector2i.ZERO).x >= 0:
				top.add_child(UiKit.label("The arrow is pointing here", 17, UiKit.GREEN))
		else:
			var fb := UiKit.button("Follow", func() -> void:
				Game.S.follow = id
				open_menu("journal"), 92)
			fb.custom_minimum_size.y = 36
			top.add_child(fb)
		l.add_child(UiKit.label(q.text, 19, UiKit.CREAM, null, 940))
		for g: Dictionary in q.goals:
			var p := mini(Game.progress(g), g.n)
			l.add_child(UiKit.label("%s  %s" % ["Done:" if p >= g.n else "To do:", g.label + ("  (%d of %d)" % [p, g.n] if g.n > 1 else "")], 18, UiKit.GREEN if p >= g.n else UiKit.LILAC, null, 940))
		if q.turn_in != "" and Game.goals_met(id):
			l.add_child(UiKit.label("Speak to %s." % who_name(q.turn_in), 18, UiKit.GREEN))
	var done: Array = Game.S.quests.keys().filter(func(i: String) -> bool: return Game.S.quests[i] == "done")
	if done.size() > 0:
		l.add_child(UiKit.label("Finished", 24, UiKit.LILAC, UiKit.title_font()))
		l.add_child(UiKit.label(", ".join(done.map(func(i: String) -> String: return Story.QUESTS[i].t)) + ".", 18, UiKit.LILAC, null, 940))


func _tab_people(body: Node) -> void:
	var l := scroller(body)
	if Game.S.npcs.is_empty():
		l.add_child(UiKit.label("Nobody lives here yet, apart from the old robot. Rebuild something and see who turns up.", 21, UiKit.LILAC, null, 900))
	for who: String in Game.S.npcs:
		var n: Dictionary = Game.S.npcs[who]
		var p: Dictionary = Story.PEOPLE[who]
		var pc := PanelContainer.new()
		pc.add_theme_stylebox_override("panel", UiKit.box(Color("24153f"), Color("3f2c66"), 1, 8))
		l.add_child(pc)
		var h := HBoxContainer.new()
		h.add_theme_constant_override("separation", 14)
		pc.add_child(h)
		var f := TextureRect.new()
		f.texture = Art.head(who)
		f.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		f.custom_minimum_size = Vector2(92, 92)
		h.add_child(f)
		var v := VBoxContainer.new()
		v.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		h.add_child(v)
		v.add_child(UiKit.label(p.n, 25, UiKit.CREAM, UiKit.title_font()))
		var hs := Hearts.new()
		hs.n = Game.hearts(who)
		hs.part = (n.h % 100) / 100.0
		v.add_child(hs)
		var known: Array = (p.love + p.like).filter(func(i: String) -> bool: return S_has(i))
		var hint := HBoxContainer.new()
		v.add_child(hint)
		hint.add_child(UiKit.label("Likes" if known.size() > 0 else "You have not found out what they like yet.", 17, UiKit.LILAC))
		for i: String in known.slice(0, 11):
			hint.add_child(UiKit.icon(i, 30))
		var st := VBoxContainer.new()
		st.alignment = BoxContainer.ALIGNMENT_CENTER
		h.add_child(st)
		st.add_child(UiKit.label("Spoken to today" if n.talked else "Not spoken to yet", 17, UiKit.GREEN if n.talked else UiKit.LILAC))
		st.add_child(UiKit.label("Gift given" if n.gift else "No gift today", 17, UiKit.GREEN if n.gift else UiKit.LILAC))


func S_has(i: String) -> bool:
	return Game.S.touched.has("gift_" + i)


class Hearts extends Control:
	var n := 0
	var part := 0.0

	func _init() -> void:
		custom_minimum_size = Vector2(8 * 25, 24)

	func _draw() -> void:
		for i in 8:
			var c := Vector2(11 + i * 25, 12)
			_heart(c, 1.0, Color("45306e"))
			if i < n:
				_heart(c, 1.0, Color("ff6a86"))
			elif i == n and part > 0.05:
				_heart(c, 0.35 + part * 0.6, Color("a8506c"))

	func _heart(c: Vector2, k: float, col: Color) -> void:
		var p := PackedVector2Array()
		for i in 22:
			var t := TAU * i / 22
			p.append(c + Vector2(16 * pow(sin(t), 3), -(13 * cos(t) - 5 * cos(2 * t) - 2 * cos(3 * t) - cos(4 * t))) * 0.60 * k)
		draw_colored_polygon(p, col)


func _tab_found(body: Node) -> void:
	var l := scroller(body)
	for sec: Array in [["Lost varieties", DB.lost(), func(i: String) -> bool: return i in Game.S.varieties], ["Fish", DB.FISH.keys(), func(i: String) -> bool: return Game.S.caught.has(i)], ["Museum finds", DB.FINDS, func(i: String) -> bool: return Game.S.had.has(i)], ["Crops", DB.CROPS.keys().filter(func(c: String) -> bool: return DB.CROPS[c].buy > 0), func(i: String) -> bool: return Game.S.had.has(i)], ["Cooking", DB.COOK.map(func(r: Dictionary) -> String: return r.id), func(i: String) -> bool: return Game.S.had.has(i)]]:
		var got: int = sec[1].filter(sec[2]).size()
		l.add_child(UiKit.label("%s  %d of %d" % [sec[0], got, sec[1].size()], 23, UiKit.GOLD, UiKit.title_font()))
		var f := HFlowContainer.new()
		l.add_child(f)
		for i: String in sec[1]:
			var s := UiKit.Slot.new()
			s.focus_mode = Control.FOCUS_NONE
			if sec[2].call(i):
				s.show_item({"id": i, "n": 1})
				s.tooltip_text = DB.name_of(i)
			else:
				s.key_hint = "?"
			f.add_child(s)


func _tab_skills(body: Node) -> void:
	var l := scroller(body)
	var about := {"farming": "Better crops, less effort with hoe and can, more seed from each fruit.", "foraging": "Finer wild food, more wood, less effort with axe and sickle.", "salvage": "More finds in barrels, less effort with the pick.", "fishing": "A longer bar and better fish.", "exploring": "Earned under the hill. Adds to your energy like the rest."}
	for s: String in DB.SKILLS:
		var lv: int = Game.level(s)
		var v := VBoxContainer.new()
		v.add_theme_constant_override("separation", 2)
		l.add_child(v)
		v.add_child(UiKit.label("%s  level %d" % [DB.SKILLS[s], lv], 24, UiKit.CREAM, UiKit.title_font()))
		v.add_child(UiKit.label(about[s], 18, UiKit.LILAC))
		var b := Bar.new()
		b.k = 1.0 if lv >= 10 else float(Game.S.xp[s] - DB.SKILL_XP[lv]) / (DB.SKILL_XP[lv + 1] - DB.SKILL_XP[lv])
		v.add_child(b)
	l.add_child(UiKit.label("Energy: %d. The river is %d%% of the way back. %d coins earned in all." % [Game.energy_max(), int(Game.S.river), Game.S.earned], 19, UiKit.GOLD))


class Bar extends Control:
	var k := 0.0

	func _init() -> void:
		custom_minimum_size = Vector2(700, 18)

	func _draw() -> void:
		draw_rect(Rect2(0, 3, 700, 12), Color("2d1b50"))
		draw_rect(Rect2(0, 3, 700 * clampf(k, 0, 1), 12), UiKit.GOLD)
		draw_rect(Rect2(0, 3, 700, 12), Color("5c4488"), false, 1.5)


func _tab_map(body: Node) -> void:
	var m := MapView.new()
	m.hero = main.world.hero.position if main.world else Vector3.ZERO
	m.people = {}
	for who: String in main.world.people:
		if main.world.people[who].node.visible:
			m.people[who] = main.world.people[who].node.position
	m.size_flags_vertical = Control.SIZE_EXPAND_FILL
	m.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	body.add_child(m)


class MapView extends Control:
	var hero := Vector3.ZERO
	var people := {}

	func _draw() -> void:
		var k := minf(size.x / ValleyMap.W, size.y / 56.0)
		var o := Vector2((size.x - ValleyMap.W * k) * 0.5, 0)
		var at := func(x: float, z: float) -> Vector2: return o + Vector2(x, z) * k
		draw_rect(Rect2(o, Vector2(ValleyMap.W, 56) * k), Color("3c7a4c"))
		for r: Rect2i in [ValleyMap.WOODS, Rect2i(4, 42, 30, 6), Rect2i(50, 36, 30, 10)]:
			draw_rect(Rect2(at.call(r.position.x, r.position.y), Vector2(r.size) * k), Color("2a5c4c"))
		draw_rect(Rect2(at.call(ValleyMap.FARM.position.x, ValleyMap.FARM.position.y), Vector2(ValleyMap.FARM.size) * k), Color("7a5244"))
		for r: Rect2i in ValleyMap.PATHS:
			draw_rect(Rect2(at.call(r.position.x, r.position.y), Vector2(r.size) * k), Color("c0926e"))
		var river := PackedVector2Array()
		for x in range(0, ValleyMap.W + 1, 3):
			river.append(at.call(x, ValleyMap.RIVER_TOP + 0.7 * sin(x * 0.21)))
		river.append(at.call(ValleyMap.W, 56))
		river.append(at.call(0, 56))
		draw_colored_polygon(river, Color("6a5a64").lerp(Color("2c8cc0"), clampf(Game.S.river / 85.0, 0, 1)))
		var f := UiKit.bold_font()
		var names := {"cottage": "Home", "old_shed": "Old shed", "coop": "Animals", "bakery": "Bakery", "workshop": "Workshop", "forge": "Forge", "market": "Market", "kitchen": "Kitchen", "library": "Library", "garden": "Garden", "boathouse": "Boathouse", "works": "Old works"}
		for id: String in ValleyMap.BUILDINGS:
			if id == "coop" and not Game.S.projects.has("coop"):
				continue
			var r: Rect2i = ValleyMap.BUILDINGS[id].rect
			var alive: bool = Game.S.rebuilt.has(id) or id in ["cottage", "old_shed", "market", "works", "coop"]
			draw_rect(Rect2(at.call(r.position.x, r.position.y), Vector2(r.size) * k), Color("e0563a") if alive else Color("5a4a6a"))
			draw_rect(Rect2(at.call(r.position.x, r.position.y), Vector2(r.size) * k), UiKit.INK, false, 2)
			_tag(f, at.call(r.position.x + r.size.x * 0.5, r.position.y - 0.4), names[id])
		_tag(f, at.call(ValleyMap.HILL_SPOT.x, 4.4), "The hill")
		_tag(f, at.call(45, 53.5), "River")
		for who: String in people:
			var p: Vector2 = at.call(people[who].x, people[who].z)
			draw_circle(p, 6, UiKit.INK)
			draw_circle(p, 4.5, Color("8fe4ff"))
		var h: Vector2 = at.call(hero.x, hero.z)
		draw_circle(h, 9, UiKit.INK)
		draw_circle(h, 7, UiKit.GOLD)

	func _tag(f: Font, p: Vector2, t: String) -> void:
		var w := f.get_string_size(t, HORIZONTAL_ALIGNMENT_LEFT, -1, 16).x
		draw_string_outline(f, p - Vector2(w * 0.5, 0), t, HORIZONTAL_ALIGNMENT_LEFT, -1, 16, 7, UiKit.INK)
		draw_string(f, p - Vector2(w * 0.5, 0), t, HORIZONTAL_ALIGNMENT_LEFT, -1, 16, UiKit.CREAM)


func _tab_settings(body: Node) -> void:
	settings_rows(body)
	var h := HBoxContainer.new()
	h.add_theme_constant_override("separation", 12)
	body.add_child(h)
	h.add_child(UiKit.button("Leave to the title screen", func() -> void:
		var i := await ask("Leave?", "The game saves when you sleep. Anything since this morning will be lost.", ["Leave", "Stay"])
		if i == 0:
			main.to_title(), 260))


func settings_rows(body: Node) -> void:
	for s: Array in [["Music", "music_volume"], ["Sounds", "sound_volume"]]:
		var h := HBoxContainer.new()
		body.add_child(h)
		var l := UiKit.label(s[0], 21)
		l.custom_minimum_size.x = 190
		h.add_child(l)
		var sl := HSlider.new()
		sl.custom_minimum_size = Vector2(360, 34)
		sl.max_value = 1.0
		sl.step = 0.05
		sl.value = Sound.get(s[1])
		sl.value_changed.connect(func(v: float) -> void:
			Sound.set(s[1], v)
			main.save_settings())
		h.add_child(sl)
	for s: Array in [["Gentle fishing", "gentle", "A much bigger bar when you reel something in"], ["Full screen", "full", ""], ["Slower days", "slow", "Each day lasts half as long again"]]:
		var h := HBoxContainer.new()
		body.add_child(h)
		var l := UiKit.label(s[0], 21)
		l.custom_minimum_size.x = 190
		h.add_child(l)
		var b := UiKit.button("On" if main.settings[s[1]] else "Off", func() -> void: pass, 92)
		b.pressed.connect(func() -> void:
			main.settings[s[1]] = not main.settings[s[1]]
			b.text = "On" if main.settings[s[1]] else "Off"
			main.apply_settings()
			main.save_settings())
		h.add_child(b)
		h.add_child(UiKit.label("   " + s[2], 18, UiKit.LILAC))
	body.add_child(UiKit.label("Move: WASD, arrows or left stick.   Use what you hold: click, Space or X.   Talk and open: right-click, E or A.", 18, UiKit.LILAC, null, 980))
	body.add_child(UiKit.label("Give a gift: G or Y.   Hotbar: 1 to 0, mouse wheel or shoulder buttons.   Bag: Tab.   Journal: J.   Map: M.   Zoom: + and -.", 18, UiKit.LILAC, null, 980))


# Places that open a panel -----------------------------------------------------

func shop() -> void:
	var person_runs: bool = Game.S.rebuilt.has("market")
	var body := open("The Market" if person_runs else "Autopilot Market", Color("2f6a9c"), Vector2(900, 620), "shop")
	body.add_child(UiKit.label("You have %d coins." % Game.S.coins, 20, UiKit.GOLD))
	var l := scroller(body)
	for s: Array in Game.stock():
		var id: String = s[0]
		var it := DB.item(id)
		var small: String = it.d
		if DB.CROPS.has(id):
			small = "%s  Three seeds inside. Ripe in %d days." % [it.d, DB.CROPS[id].days]
		var p := PanelContainer.new()
		row(l, id, "%s   %d coins" % [it.n, s[1]], small, {}, "Buy", func() -> void:
			if Game.buy(id, s[1]):
				Sound.play("coin")
			_keep_place(shop), Game.S.coins >= s[1])
		p.free()
	focus_first(l)


## Reopens a panel without losing the scroll position or the button under the cursor.
func _keep_place(again: Callable) -> void:
	var old := modal.find_children("*", "ScrollContainer", true, false)
	var y: int = old[0].scroll_vertical if old.size() > 0 else 0
	var btns := modal.find_children("*", "Button", true, false)
	var at := btns.find(get_viewport().gui_get_focus_owner())
	again.call()
	await get_tree().process_frame
	await get_tree().process_frame
	if modal == null:
		return
	var new := modal.find_children("*", "ScrollContainer", true, false)
	if new.size() > 0:
		new[0].scroll_vertical = y
	btns = modal.find_children("*", "Button", true, false)
	if at >= 0 and at < btns.size() and not btns[at].disabled:
		btns[at].grab_focus()


func seedling_table() -> void:
	var body := open("Seedling Table", Color("2f7a4c"), Vector2(980, 620), "table")
	var h := HBoxContainer.new()
	h.add_theme_constant_override("separation", 30)
	h.size_flags_vertical = Control.SIZE_EXPAND_FILL
	body.add_child(h)
	var a := VBoxContainer.new()
	a.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	h.add_child(a)
	a.add_child(UiKit.label("Take the seeds out", 25, UiKit.CREAM, UiKit.title_font()))
	var l := scroller(a)
	var mine := {}
	for s: Variant in Game.S.bag:
		if s != null and DB.CROPS.has(s.id):
			mine[s.id] = Game.count(s.id)
	if mine.is_empty():
		l.add_child(UiKit.label("Bring fruit or vegetables here. The market sells plenty, and nobody there has wondered what is inside them.", 19, UiKit.LILAC, null, 380))
	for c: String in mine:
		row(l, c, "%s  x%d" % [DB.name_of(c), mine[c]], "Gives %s." % ("one cutting" if c == "sour_apple" else "%d seeds" % (3 + int(Game.level("farming") / 5.0))), {}, "Scoop", func() -> void:
			if Game.extract(c):
				Sound.play("plant")
			_keep_place(seedling_table))
	var b := VBoxContainer.new()
	b.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	b.add_theme_constant_override("separation", 8)
	h.add_child(b)
	b.add_child(UiKit.label("Cross two crops", 25, UiKit.CREAM, UiKit.title_font()))
	if not Game.S.quests.has("odd_one"):
		b.add_child(UiKit.label("The old robot has a lesson about this, but he wants you to learn the ordinary way first.", 19, UiKit.LILAC, null, 380))
		focus_first(l)
		return
	b.add_child(UiKit.label("Uses one of each. Most pairs come to nothing but compost.", 18, UiKit.LILAC, null, 400))
	var g := HFlowContainer.new()
	b.add_child(g)
	var pair := []
	var go := UiKit.button("Cross them", func() -> void:
		var r: String = Game.cross(pair[0], pair[1])
		Sound.play("quest" if r != "" else "plant")
		if r != "":
			toast("Something new: %s seeds" % DB.name_of(r), DB.seed_of(r))
		else:
			toast("Nothing took. It will make good compost", "compost")
		seedling_table(), 160)
	go.disabled = true
	for c: String in mine:
		var s := UiKit.Slot.new()
		s.show_item({"id": c, "n": mine[c]})
		s.pressed.connect(func() -> void:
			if c in pair:
				pair.erase(c)
			elif pair.size() < 2:
				pair.append(c)
			for k: Node in g.get_children():
				k.on = k.id in pair
				k.queue_redraw()
			go.disabled = pair.size() != 2)
		g.add_child(s)
	b.add_child(go)
	b.add_child(UiKit.label("Tried so far", 21, UiKit.LILAC, UiKit.title_font()))
	var t := scroller(b)
	for c: String in Game.S.crossed:
		var p := c.split("+")
		var got: String = DB.CROSSES.get(c, "")
		t.add_child(UiKit.label("%s and %s: %s" % [DB.name_of(p[0]), DB.name_of(p[1]).to_lower(), DB.name_of(got) if got != "" else "nothing"], 17, UiKit.GREEN if got != "" else UiKit.LILAC))
	focus_first(l)


func shipping() -> void:
	var body := open("Shipping Box", Color("a8472c"), Vector2(760, 520), "bin")
	body.add_child(UiKit.label("Choose what to send. The money comes in the morning.", 19, UiKit.LILAC))
	body.add_child(bag_grid(func(i: int) -> void:
		if Game.S.bag[i] != null and Game.sell_price(Game.S.bag[i].id) > 0 and not DB.item(Game.S.bag[i].id).k in ["tool", "key"]:
			Game.ship(i, 999)
			Sound.play("place", -4.0)
			_keep_place(shipping), 10, func(s: Dictionary) -> bool: return Game.sell_price(s.id) > 0 and DB.item(s.id).k != "tool"))
	var sum := 0
	for s: Dictionary in Game.S.shipped:
		sum += Game.sell_price(s.id, s.q) * s.n
	body.add_child(UiKit.label("In the box: %d coins" % sum, 24, UiKit.GOLD, UiKit.title_font()))
	var f := HFlowContainer.new()
	body.add_child(f)
	for s: Dictionary in Game.S.shipped.slice(-12):
		var x := UiKit.Slot.new()
		x.focus_mode = Control.FOCUS_NONE
		f.add_child(x.show_item(s))
	if Game.S.shipped.size() > 0:
		body.add_child(UiKit.button("Take the last one back", func() -> void:
			Game.unship()
			shipping(), 230))


func chest(o: Dictionary) -> void:
	var body := open("Chest", Color("b57a1e"), Vector2(760, 620), "chest")
	body.add_child(UiKit.label("In the chest", 21, UiKit.LILAC, UiKit.bold_font()))
	var g := GridContainer.new()
	g.columns = 10
	g.add_theme_constant_override("h_separation", 3)
	g.add_theme_constant_override("v_separation", 3)
	body.add_child(g)
	for j in Game.CHEST_SLOTS:
		var s := UiKit.Slot.new()
		s.show_item(o.items[j] if j < o.items.size() else null)
		if j < o.items.size():
			s.pressed.connect(func() -> void:
				Game.chest_take(o, j)
				Sound.play("pop", -6.0)
				_keep_place(chest.bind(o)))
		g.add_child(s)
	body.add_child(UiKit.label("In your bag", 21, UiKit.LILAC, UiKit.bold_font()))
	body.add_child(bag_grid(func(i: int) -> void:
		Game.chest_put(o, i)
		Sound.play("place", -6.0)
		_keep_place(chest.bind(o))))


func rebuild_panel(id: String) -> void:
	var r: Dictionary = DB.REBUILDS[id]
	var body := open("Rebuild " + r.n.replace("The ", "the "), Color("a8472c"), Vector2(700, 360), "rebuild")
	body.add_child(UiKit.label(Story.QUESTS[r.quest].text, 21, UiKit.CREAM, null, 640))
	row(body, "", "What it needs", "Chests on the farm count.", Game.rebuild_cost(id), "Build", func() -> void:
		close()
		main.do_rebuild(id), Game.has_all(Game.rebuild_cost(id)))
	focus_first(body)


func workshop() -> void:
	var body := open("The Workshop", Color("2f7a4c"), Vector2(860, 480), "workshop")
	for p: String in DB.PROJECTS:
		if DB.PROJECTS[p].by == "carpenter":
			_project(body, p, workshop)
	focus_first(body)


func _project(body: Node, p: String, again: Callable) -> void:
	var d: Dictionary = DB.PROJECTS[p]
	var cost: Dictionary = d.need.duplicate()
	cost["coins"] = d.coins
	if Game.S.projects.has(p):
		row(body, "", d.n, "Built.", {}, "", Callable(), false)
	else:
		row(body, "", d.n, d.d, cost, "Build", func() -> void:
			if Game.build_project(p):
				Sound.play("craft")
			again.call(), Game.has_all(cost))


func forge() -> void:
	var body := open("The Forge", Color("a8472c"), Vector2(900, 620), "forge")
	var l := scroller(body)
	l.add_child(UiKit.label("Melt scrap into bars", 24, UiKit.CREAM, UiKit.title_font()))
	for m: String in ["copper", "steel", "gold"]:
		if Game.S.had.has(m + "_scrap"):
			row(l, m + "_bar", DB.name_of(m + "_bar"), "", {m + "_scrap": 5, "coins": 15}, "Melt", func() -> void:
				if Game.smelt(m):
					Sound.play("craft")
				_keep_place(forge), Game.has_all({m + "_scrap": 5, "coins": 15}))
	l.add_child(UiKit.label("Better edges", 24, UiKit.CREAM, UiKit.title_font()))
	for t: String in Game.S.tools:
		var c := Game.upgrade_cost(t)
		if c.is_empty():
			row(l, t, "Gold %s" % DB.TOOLS[t].n.to_lower(), "As good as it gets.", {}, "", Callable(), false)
			continue
		var what := {"hoe": "Turns more soil at once.", "can": "Holds more, and waters more at once.", "sickle": "A wider swing.", "axe": "Fewer swings.", "pick": "Fewer swings, and opens deeper hatches in the old works.", "rod": "Rarer fish take the bait."}
		row(l, t, "%s %s" % [DB.TOOL_TIERS[Game.S.tools[t] + 1], DB.TOOLS[t].n.to_lower()], what[t], c, "Upgrade", func() -> void:
			if Game.upgrade(t):
				Sound.play("craft")
			_keep_place(forge), Game.has_all(c))
	l.add_child(UiKit.label("Bigger jobs", 24, UiKit.CREAM, UiKit.title_font()))
	_project(l, "tractor", forge)
	if Game.S.projects.has("tractor"):
		l.add_child(UiKit.label("The tractor is parked by your shipping box. Climb on from there.", 18, UiKit.LILAC))
	focus_first(l)


func kitchen(at_home: bool) -> void:
	var body := open("Your Kitchen" if at_home else "The Kitchen", Color("b57a1e"), Vector2(880, 620), "kitchen")
	var l := scroller(body)
	for r: Dictionary in DB.COOK:
		if not Game.unlocked(r.from):
			row(l, "", "A recipe you do not know yet", _how(r.from), {}, "", Callable(), false)
			continue
		row(l, r.id, DB.name_of(r.id), "%s  Gives %d energy." % [DB.item(r.id).d, DB.item(r.id).e], r.need, "Cook", func() -> void:
			if Game.cook(r):
				Sound.play("craft")
			_keep_place(kitchen.bind(at_home)), Game.has_all(r.need))
	focus_first(l)


func small_shop(title: String, tone: Color, stock: Array, note := "") -> void:
	var body := open(title, tone, Vector2(780, 480), "shop")
	body.add_child(UiKit.label("You have %d coins. %s" % [Game.S.coins, note], 20, UiKit.GOLD))
	var l := scroller(body)
	for s: Array in stock:
		row(l, s[0], "%s   %d coins" % [DB.name_of(s[0]), s[1]], DB.item(s[0]).d, {}, "Buy", func() -> void:
			if Game.buy(s[0], s[1]):
				Sound.play("coin")
			_keep_place(small_shop.bind(title, tone, stock, note)), Game.S.coins >= s[1])
	focus_first(l)


func museum() -> void:
	var body := open("The Museum", Color("7a3a8c"), Vector2(960, 620), "museum")
	var open_now: bool = Game.S.flags.has("museum_open")
	body.add_child(UiKit.label("%d of %d finds on the shelves. Gifts from the librarian at 3, 6, 10 and 14." % [Game.S.donated.size(), DB.FINDS.size()] if open_now else "The shelves are going up. The librarian would like a word first.", 20, UiKit.LILAC))
	var l := scroller(body)
	for f: String in DB.FINDS:
		if f in Game.S.donated:
			row(l, f, DB.name_of(f), DB.item(f).d, {}, "", Callable(), false)
		elif Game.total(f) > 0:
			row(l, f, DB.name_of(f), DB.item(f).d, {}, "Donate", func() -> void:
				if Game.donate(f):
					Sound.play("quest")
				_keep_place(museum), open_now)
	focus_first(l)


func river_book() -> void:
	var body := open("What Came Back", Color("2f6a9c"), Vector2(820, 600), "book")
	body.add_child(UiKit.label("The river is %d%% of the way back. Pull out junk, and keep the village mended." % int(Game.S.river), 20, UiKit.LILAC))
	var l := scroller(body)
	for f: String in DB.FISH:
		if Game.S.caught.has(f):
			row(l, f, "%s  x%d" % [DB.name_of(f), Game.S.caught[f]], DB.item(f).d, {}, "", Callable(), false)
		else:
			row(l, "", "A blank line in the book", "Needs the river at %d%%. Seen in %s%s." % [DB.FISH[f].health, " and ".join(DB.FISH[f].seasons.map(func(s: int) -> String: return DB.SEASONS[s].to_lower())), ", after dark" if DB.FISH[f].get("night", false) else ""], {}, "", Callable(), false)


func notice() -> void:
	var body := open("Notice Board", Color("b57a1e"), Vector2(700, 380), "board")
	var b: Dictionary = Game.S.board
	if b.is_empty():
		body.add_child(UiKit.label("Nothing pinned up today. Come back tomorrow, or make the village bigger.", 21, UiKit.LILAC, null, 620))
		return
	body.add_child(UiKit.label(Story.PEOPLE[b.who].n, 28, UiKit.CREAM, UiKit.title_font()))
	body.add_child(UiKit.label(b.say, 22, UiKit.CREAM, null, 620))
	row(body, b.id, "%s x%d" % [DB.name_of(b.id), b.n], "Pays %d coins." % b.pay, {b.id: b.n}, "Hand over", func() -> void:
		if Game.fulfil_request():
			Sound.play("coin")
		close(), Game.total(b.id) >= b.n)
	focus_first(body)


func animal_panel() -> void:
	var body := open("Hens and Goats", Color("a8472c"), Vector2(820, 560), "animals")
	var l := scroller(body)
	var hungry: int = Game.S.animals.filter(func(a: Dictionary) -> bool: return not a.fed).size()
	if Game.S.animals.size() > 0:
		row(l, "hay", "Fill the trough", "One hay each. %s" % ("Everyone has eaten." if hungry == 0 else "%d still hungry." % hungry), {"hay": hungry} if hungry > 0 else {}, "Feed", func() -> void:
			if Game.fill_trough():
				Sound.play("place")
			animal_panel(), hungry > 0 and Game.count("hay") > 0)
	for k: String in DB.ANIMALS:
		var a: Dictionary = DB.ANIMALS[k]
		var n: int = Game.S.animals.filter(func(x: Dictionary) -> bool: return x.kind == k).size()
		row(l, a.gives, "%s   %d of %d" % [a.n, n, a.max], "Gives %s every %s, if fed." % [DB.name_of(a.gives).to_lower(), "day" if a.every == 1 else "%d days" % a.every], {"coins": a.coins}, "Bring home", func() -> void:
			if Game.buy_animal(k):
				Sound.play(k)
			animal_panel(), n < a.max and Game.S.coins >= a.coins)
	focus_first(l)


func summary(r: Dictionary) -> void:
	var body := open("%s %d" % [DB.SEASONS[Game.season()], Game.day_of_season()], Color("b57a1e"), Vector2(720, 520), "summary")
	if r.get("collapsed", false):
		body.add_child(UiKit.label("You fell asleep where you stood. Somebody carried you home and took your boots off.", 20, UiKit.LILAC, null, 640))
	if r.sold.is_empty():
		body.add_child(UiKit.label("Nothing was in the shipping box last night.", 20, UiKit.LILAC))
	else:
		var l := scroller(body)
		for s: Array in r.sold:
			var h := HBoxContainer.new()
			l.add_child(h)
			h.add_child(UiKit.icon(s[0], 38))
			var nm := UiKit.label("%s x%d" % [DB.name_of(s[0]), s[1]], 20)
			nm.size_flags_horizontal = Control.SIZE_EXPAND_FILL
			h.add_child(nm)
			h.add_child(UiKit.label(str(s[2]), 20, UiKit.GOLD, UiKit.bold_font()))
		body.add_child(UiKit.label("Earned %d coins" % r.total, 28, UiKit.GOLD, UiKit.title_font()))
	var f: Dictionary = Game.festival_today()
	if not f.is_empty():
		body.add_child(UiKit.label("Today: %s. Meet at the notice board from 2 pm." % f.n, 22, UiKit.GREEN, UiKit.bold_font()))
	body.add_child(UiKit.button("Get up", close, 150))
	focus_first(body)


# Title ------------------------------------------------------------------------

func title() -> void:
	hud.visible = false
	_drop()
	modal_name = "must"
	modal = Control.new()
	modal.set_anchors_preset(Control.PRESET_FULL_RECT)
	root.add_child(modal)
	var st := UiKit.stroke(Color("150b27"), 2.0)
	st.position = Vector2(-90, 64)
	st.size = Vector2(1180, 200)
	modal.add_child(st)
	var t := UiKit.label("Come When You Can", 84, UiKit.CREAM, UiKit.title_font())
	t.position = Vector2(64, 106)
	modal.add_child(t)
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 10)
	v.position = Vector2(72, 290)
	modal.add_child(v)
	var free := 0
	for n in range(1, 4):
		var s: Dictionary = Game.peek_save(n)
		if s.is_empty():
			free = n if free == 0 else free
		elif s.has("broken"):
			v.add_child(UiKit.label("Farm %d could not be read" % n, 20, UiKit.RED))
		else:
			var h := HBoxContainer.new()
			v.add_child(h)
			h.add_child(UiKit.button("%s, %s %d, year %d" % [s.farm, DB.SEASONS[int(s.day / DB.SEASON_DAYS) % 4], int(s.day) % DB.SEASON_DAYS + 1, int(s.day / (DB.SEASON_DAYS * 4)) + 1], main.continue_game.bind(n), 360))
			h.add_child(UiKit.button("Delete", func() -> void:
				if await ask("Delete this farm?", "%s will be gone for good." % s.farm, ["Delete it", "Keep it"]) == 0:
					Game.delete_save(n)
				title(), 96))
	if free > 0:
		v.add_child(UiKit.button("Start a new farm", name_farm.bind(free), 360))
	v.add_child(UiKit.button("Settings", func() -> void:
		var b := open("Settings", Color("7a3a8c"), Vector2(1060, 480), "title_settings")
		settings_rows(b)
		if not closed.is_connected(title):
			closed.connect(title, CONNECT_ONE_SHOT), 360))
	if not OS.has_feature("web"):
		v.add_child(UiKit.button("Quit", func() -> void: get_tree().quit(), 360))
	focus_first(v)


func name_farm(n: int) -> void:
	var body := open("Who Is This?", Color("2f7a4c"), Vector2(600, 380), "name")
	closed.connect(title, CONNECT_ONE_SHOT)
	body.add_child(UiKit.label("Your name", 20, UiKit.LILAC))
	var a := LineEdit.new()
	a.text = "Newcomer"
	a.max_length = 14
	a.custom_minimum_size.y = 46
	body.add_child(a)
	body.add_child(UiKit.label("The farm in the photograph", 20, UiKit.LILAC))
	var b := LineEdit.new()
	b.text = "Lantern Farm"
	b.max_length = 20
	b.custom_minimum_size.y = 46
	body.add_child(b)
	body.add_child(UiKit.button("Begin", func() -> void:
		if closed.is_connected(title):
			closed.disconnect(title)
		modal_name = ""
		_drop()
		main.begin(n, a.text.strip_edges() if a.text.strip_edges() != "" else "Newcomer", b.text.strip_edges() if b.text.strip_edges() != "" else "Lantern Farm"), 180))
	a.grab_focus.call_deferred()
	a.select_all.call_deferred()


# Fishing ----------------------------------------------------------------------

class Reel extends Control:
	signal finished(won: bool, perfect: bool)
	var hard := 1.0
	var band := 0.28
	var at := 0.3
	var speed := 0.0
	var fish := 0.4
	var fish_to := 0.4
	var fish_wait := 0.0
	var got := 0.35
	var perfect := true
	var over := false

	func _ready() -> void:
		set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
		mouse_filter = Control.MOUSE_FILTER_IGNORE

	func _process(d: float) -> void:
		if over:
			return
		var pull := Input.is_action_pressed("use") or Input.is_action_pressed("interact") or Input.is_mouse_button_pressed(MOUSE_BUTTON_LEFT)
		speed += (2.9 if pull else -2.5) * d
		speed = clampf(speed * (1.0 - 1.4 * d), -1.3, 1.3)
		at += speed * d
		if at < 0.0 or at > 1.0 - band:
			at = clampf(at, 0.0, 1.0 - band)
			speed *= -0.25
		fish_wait -= d
		if fish_wait <= 0.0:
			fish_wait = randf_range(0.5, 2.0) / (0.7 + hard * 0.11)
			fish_to = clampf(fish + randf_range(-1, 1) * (0.14 + hard * 0.055), 0.03, 0.97)
		fish = move_toward(fish, fish_to, d * (0.16 + hard * 0.062))
		var inside := fish > at - 0.015 and fish < at + band + 0.015
		if not inside:
			perfect = false
		got += (0.24 if inside else -0.13 - hard * 0.007) * d
		queue_redraw()
		if got >= 1.0 or got <= 0.0:
			over = true
			finished.emit(got >= 1.0, perfect)

	func _draw() -> void:
		var h := 340.0
		var o := Vector2(size.x * 0.5 + 150, size.y * 0.5 - h * 0.5 - 20)
		var back := PackedVector2Array([o + Vector2(-16, -18), o + Vector2(104, -14), o + Vector2(100, h + 18), o + Vector2(-12, h + 15)])
		draw_colored_polygon(back, Color(0.082, 0.043, 0.153, 0.95))
		back.append(back[0])
		draw_polyline(back, UiKit.GOLD_DIM, 2.0, true)
		draw_rect(Rect2(o, Vector2(48, h)), Color("1c3f86"))
		draw_rect(Rect2(o + Vector2(0, h * (1.0 - at - band)), Vector2(48, h * band)), Color("7fd66a"))
		draw_rect(Rect2(o + Vector2(0, h * (1.0 - at - band)), Vector2(48, 5)), Color("e8ffb0"))
		draw_texture_rect(Art.icon("minnow"), Rect2(o + Vector2(2, h * (1.0 - fish) - 22), Vector2(44, 44)), false)
		draw_rect(Rect2(o + Vector2(64, 0), Vector2(18, h)), Color("2d1b50"))
		draw_rect(Rect2(o + Vector2(64, h * (1.0 - got)), Vector2(18, h * got)), UiKit.GOLD if got > 0.3 else UiKit.RED)


func reel(hard: int, gentle: bool) -> Array:
	var r := Reel.new()
	r.hard = hard
	r.band = clampf(0.25 + 0.012 * Game.level("fishing") - hard * 0.008, 0.15, 0.4) * (1.7 if gentle else 1.0)
	root.add_child(r)
	var out: Array = await r.finished
	r.queue_free()
	return out


# Touch ------------------------------------------------------------------------

func use_touch() -> void:
	if touch_ui:
		return
	touch_ui = Control.new()
	touch_ui.set_anchors_preset(Control.PRESET_FULL_RECT)
	touch_ui.mouse_filter = Control.MOUSE_FILTER_IGNORE
	hud.add_child(touch_ui)
	hud.move_child(touch_ui, 0)
	var s := Stick.new()
	s.main = main
	s.set_anchors_preset(Control.PRESET_BOTTOM_LEFT)
	s.position = Vector2(24, -330)
	s.size = Vector2(210, 210)
	touch_ui.add_child(s)
	for b: Array in [["Use", "use", Vector2(-216, -330)], ["Talk", "interact", Vector2(-216, -232)], ["Give", "give", Vector2(-326, -282)]]:
		var t := Button.new()
		t.text = b[0]
		t.focus_mode = Control.FOCUS_NONE
		t.custom_minimum_size = Vector2(96, 88)
		t.set_anchors_preset(Control.PRESET_BOTTOM_RIGHT)
		t.position = b[2]
		t.button_down.connect(func() -> void:
			Input.action_press(b[1])
			main.touch_action(b[1]))
		t.button_up.connect(func() -> void: Input.action_release(b[1]))
		touch_ui.add_child(t)


class Stick extends Control:
	var main: Node
	var knob := Vector2.ZERO
	var finger := -1

	func _gui_input(e: InputEvent) -> void:
		if e is InputEventScreenTouch:
			finger = e.index if e.pressed else -1
			if not e.pressed:
				_nudge(Vector2.ZERO)
			else:
				_nudge(e.position - size * 0.5)
		elif e is InputEventScreenDrag and e.index == finger:
			_nudge(e.position - size * 0.5)

	func _nudge(v: Vector2) -> void:
		knob = v.limit_length(78)
		main.stick(knob / 78.0)
		queue_redraw()

	func _draw() -> void:
		draw_circle(size * 0.5, 92, Color(0.08, 0.04, 0.15, 0.45))
		draw_arc(size * 0.5, 92, 0, TAU, 48, Color("b9803a"), 2.0, true)
		draw_circle(size * 0.5 + knob, 38, Color(1.0, 0.76, 0.28, 0.75))
