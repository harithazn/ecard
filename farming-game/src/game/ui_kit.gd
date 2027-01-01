class_name UiKit
extends RefCounted
## Shared look for every menu: torn ink panels, a thin gold line, and a brush stroke behind each title.

const INK := Color("150b27")
const INK_2 := Color("231440")
const INK_3 := Color("35215c")
const GOLD := Color("ffc247")
const GOLD_DIM := Color("b9803a")
const CREAM := Color("fdeecb")
const LILAC := Color("c9bbea")
const RED := Color("ff8a72")
const GREEN := Color("a6e07a")

static var _theme: Theme


static func title_font() -> Font:
	return load("res://fonts/Almendra-Bold.ttf")


static func body_font() -> Font:
	return load("res://fonts/AlegreyaSans-Medium.ttf")


static func bold_font() -> Font:
	return load("res://fonts/AlegreyaSans-Bold.ttf")


static func box(bg: Color, border: Color, width := 2, pad := 10, radius := 3) -> StyleBoxFlat:
	var s := StyleBoxFlat.new()
	s.bg_color = bg
	s.border_color = border
	s.set_border_width_all(width)
	s.set_corner_radius_all(radius)
	s.content_margin_left = pad + 4
	s.content_margin_right = pad + 4
	s.content_margin_top = pad * 0.5
	s.content_margin_bottom = pad * 0.5
	return s


static func theme() -> Theme:
	if _theme:
		return _theme
	var t := Theme.new()
	t.default_font = body_font()
	t.default_font_size = 20
	t.set_color("font_color", "Label", CREAM)
	t.set_constant("line_spacing", "Label", 0)
	t.set_font("font", "Button", bold_font())
	t.set_color("font_color", "Button", CREAM)
	t.set_color("font_hover_color", "Button", Color.WHITE)
	t.set_color("font_pressed_color", "Button", GOLD)
	t.set_color("font_focus_color", "Button", Color.WHITE)
	t.set_color("font_disabled_color", "Button", Color("8f80b4"))
	t.set_stylebox("normal", "Button", box(INK_3, Color("6a4c9c")))
	t.set_stylebox("hover", "Button", box(Color("4a2f7e"), GOLD_DIM))
	t.set_stylebox("pressed", "Button", box(Color("2a1850"), GOLD))
	t.set_stylebox("disabled", "Button", box(Color("201338"), Color("3c2a60")))
	var f := box(Color(0, 0, 0, 0), GOLD, 3)
	f.set_expand_margin_all(3)
	t.set_stylebox("focus", "Button", f)
	t.set_stylebox("normal", "LineEdit", box(INK_2, Color("6a4c9c"), 2, 12))
	t.set_stylebox("focus", "LineEdit", box(INK_2, GOLD, 3, 12))
	t.set_color("font_color", "LineEdit", CREAM)
	t.set_color("caret_color", "LineEdit", GOLD)
	t.set_stylebox("panel", "ScrollContainer", StyleBoxEmpty.new())
	var track := StyleBoxFlat.new()
	track.bg_color = Color("2a1a4c")
	track.content_margin_left = 5
	track.content_margin_right = 5
	t.set_stylebox("scroll", "VScrollBar", track)
	for st: String in ["grabber", "grabber_highlight", "grabber_pressed"]:
		var g := StyleBoxFlat.new()
		g.bg_color = GOLD_DIM if st == "grabber" else GOLD
		g.content_margin_left = 5
		g.content_margin_right = 5
		t.set_stylebox(st, "VScrollBar", g)
	var slide := StyleBoxFlat.new()
	slide.bg_color = Color("3c2a60")
	slide.content_margin_top = 5
	slide.content_margin_bottom = 5
	t.set_stylebox("slider", "HSlider", slide)
	var fill := slide.duplicate() as StyleBoxFlat
	fill.bg_color = GOLD_DIM
	t.set_stylebox("grabber_area", "HSlider", fill)
	t.set_stylebox("grabber_area_highlight", "HSlider", fill)
	_theme = t
	return t


static func label(text: String, size := 20, colour := CREAM, font: Font = null, wrap := 0.0) -> Label:
	var l := Label.new()
	l.text = text
	l.add_theme_font_size_override("font_size", size)
	l.add_theme_color_override("font_color", colour)
	if font:
		l.add_theme_font_override("font", font)
	if wrap > 0.0:
		l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		l.custom_minimum_size.x = wrap
	l.mouse_filter = Control.MOUSE_FILTER_IGNORE
	return l


static func button(text: String, action: Callable, wide := 0.0) -> Button:
	var b := Button.new()
	b.text = text
	b.custom_minimum_size = Vector2(wide, 44)
	b.pressed.connect(func() -> void:
		Sound.play("click", -6.0)
		action.call())
	return b


static func icon(id: String, size := 40) -> TextureRect:
	var t := TextureRect.new()
	t.texture = Art.icon(id)
	t.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	t.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	t.custom_minimum_size = Vector2.ONE * size
	t.mouse_filter = Control.MOUSE_FILTER_IGNORE
	return t


## Panel with a slightly torn outline, drawn by hand rather than with rounded corners.
class Torn extends Control:
	var tone := Color("b9803a")
	var fill := Color(0.082, 0.043, 0.153, 0.965)
	var seed_value := 3
	var calm := false

	func _ready() -> void:
		mouse_filter = Control.MOUSE_FILTER_STOP if not calm else Control.MOUSE_FILTER_IGNORE
		resized.connect(queue_redraw)

	func _edge(inset: float) -> PackedVector2Array:
		var r := RandomNumberGenerator.new()
		r.seed = seed_value
		var p := PackedVector2Array()
		var c := [Vector2(inset, inset), Vector2(size.x - inset, inset), Vector2(size.x - inset, size.y - inset), Vector2(inset, size.y - inset)]
		for s in 4:
			var a: Vector2 = c[s]
			var b: Vector2 = c[(s + 1) % 4]
			var n := maxi(3, int(a.distance_to(b) / 70.0))
			var out := (b - a).normalized().orthogonal()
			for i in n:
				p.append(a.lerp(b, float(i) / n) + out * r.randf_range(-2.6, 2.6) * (0.0 if i == 0 else 1.0))
		return p

	func _draw() -> void:
		var shadow := _edge(0)
		for i in shadow.size():
			shadow[i] += Vector2(5, 7)
		draw_colored_polygon(shadow, Color(0.02, 0.0, 0.05, 0.45))
		draw_colored_polygon(_edge(0), fill)
		var line := _edge(7)
		line.append(line[0])
		draw_polyline(line, tone, 2.0, true)


## A brush stroke in the section's colour, used behind titles.
static func stroke(tone: Color, seed_value := 1.0) -> ColorRect:
	var c := ColorRect.new()
	var m := ShaderMaterial.new()
	m.shader = load("res://shaders/ribbon.gdshader")
	m.set_shader_parameter("tone", tone)
	m.set_shader_parameter("seed", seed_value)
	c.material = m
	c.mouse_filter = Control.MOUSE_FILTER_IGNORE
	return c


## One pocket of a bag, chest or shop.
class Slot extends Button:
	var id := ""
	var n := 0
	var q := 0
	var on := false
	var key_hint := ""
	var dim := false

	func _init() -> void:
		custom_minimum_size = Vector2(60, 60)
		for s: String in ["normal", "hover", "pressed", "disabled"]:
			add_theme_stylebox_override(s, StyleBoxEmpty.new())

	func show_item(s: Variant) -> Slot:
		id = s.id if s != null else ""
		n = s.n if s != null else 0
		q = s.get("q", 0) if s != null else 0
		tooltip_text = ""
		queue_redraw()
		return self

	func _draw() -> void:
		var r := Rect2(Vector2(2, 2), size - Vector2(4, 4))
		draw_rect(r, Color("2d1b50") if not is_hovered() else Color("46307a"))
		draw_rect(r, UiKit.GOLD if on else Color("5c4488"), false, 3.0 if on else 1.5)
		if key_hint != "":
			draw_string(UiKit.bold_font(), Vector2(7, 17), key_hint, HORIZONTAL_ALIGNMENT_LEFT, -1, 14, UiKit.LILAC)
		if id == "":
			return
		var t := Art.icon(id)
		if t:
			draw_texture_rect(t, Rect2(Vector2(6, 5), size - Vector2(12, 12)), false, Color(1, 1, 1, 0.35 if dim else 1.0))
		if n > 1:
			var w := UiKit.bold_font().get_string_size(str(n), HORIZONTAL_ALIGNMENT_LEFT, -1, 17).x
			draw_string_outline(UiKit.bold_font(), Vector2(size.x - w - 6, size.y - 7), str(n), HORIZONTAL_ALIGNMENT_LEFT, -1, 17, 6, UiKit.INK)
			draw_string(UiKit.bold_font(), Vector2(size.x - w - 6, size.y - 7), str(n), HORIZONTAL_ALIGNMENT_LEFT, -1, 17, UiKit.CREAM)
		for i in q:
			var c := Vector2(11 + i * 11, size.y - 12)
			draw_colored_polygon(PackedVector2Array([c + Vector2(0, -6), c + Vector2(5, 0), c + Vector2(0, 6), c + Vector2(-5, 0)]), UiKit.INK)
			draw_colored_polygon(PackedVector2Array([c + Vector2(0, -4), c + Vector2(3.4, 0), c + Vector2(0, 4), c + Vector2(-3.4, 0)]), UiKit.GOLD)
