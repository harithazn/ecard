extends Node
## Lays out the item sheet from data/items.json and renders/sprites, then saves renders/item_sheet.png.
## Pass -- --preview for a fast half-size draft.

const SIZE := Vector2i(3840, 2800)
const MARGIN := 110.0
const COL := (SIZE.x - MARGIN * 2.0) / 5.0
const CREAM := Color("fdeecb")
const GOLD := Color("ffc247")
const LILAC := Color("c3b4e6")

## Left to right, top to bottom. Each group is one farm job, and owns one colour.
const GROUPS := [
	{"id": "sow", "title": "Sow", "row": 0, "tone": "1f8a5c", "deep": "12504e"},
	{"id": "water", "title": "Water", "row": 0, "tone": "1e76b4", "deep": "1b3f86"},
	{"id": "soil", "title": "Work the soil", "row": 1, "tone": "b8472c", "deep": "6e2038"},
	{"id": "haul", "title": "Haul and light", "row": 1, "tone": "8a3a9c", "deep": "4a2278"},
]

var page: Control
var f_title: Font = load("res://fonts/Almendra-Bold.ttf")
var f_body: Font = load("res://fonts/AlegreyaSans-Medium.ttf")
var f_bold: Font = load("res://fonts/AlegreyaSans-Bold.ttf")


func _ready() -> void:
	var vp := SubViewport.new()
	var preview := "--preview" in OS.get_cmdline_user_args()
	vp.size = SIZE / 2 if preview else SIZE
	vp.size_2d_override = SIZE
	vp.size_2d_override_stretch = true
	vp.render_target_update_mode = SubViewport.UPDATE_DISABLED
	add_child(vp)
	page = Control.new()
	page.size = SIZE
	vp.add_child(page)
	var bg := ColorRect.new()
	bg.size = SIZE
	bg.material = _shader("paper", {"size": Vector2(SIZE)})
	page.add_child(bg)
	_header()
	var items := ItemData.load_all()
	var col := [0, 0]
	for g: Dictionary in GROUPS:
		var members := items.filter(func(i: Dictionary) -> bool: return i.group == g.id)
		_group(g, members, col[g.row])
		col[g.row] += members.size()
	# Everything is static, so draw the big page exactly once.
	await get_tree().process_frame
	vp.render_target_update_mode = SubViewport.UPDATE_ONCE
	await RenderingServer.frame_post_draw
	var path := "user://sheet_preview.png" if preview else "res://renders/item_sheet.png"
	var err := vp.get_texture().get_image().save_png(path)
	print("sheet saved to ", ProjectSettings.globalize_path(path), " ", error_string(err))
	get_tree().quit()


func _shader(id: String, params: Dictionary) -> ShaderMaterial:
	var m := ShaderMaterial.new()
	m.shader = load("res://shaders/%s.gdshader" % id)
	for k: String in params:
		m.set_shader_parameter(k, params[k])
	return m


func _text(t: String, pos: Vector2, w: float, font: Font, px: int, c: Color, align := HORIZONTAL_ALIGNMENT_LEFT) -> Label:
	var l := Label.new()
	l.text = t
	l.position = pos
	l.size.x = w
	l.custom_minimum_size.x = w
	l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	l.horizontal_alignment = align
	l.add_theme_font_override("font", font)
	l.add_theme_font_size_override("font_size", px)
	l.add_theme_color_override("font_color", c)
	l.add_theme_constant_override("line_spacing", -4)
	page.add_child(l)
	return l


func _header() -> void:
	_text("Farm Tools and Machines", Vector2(MARGIN, 70), 2100, f_title, 168, CREAM)
	_text("Built from what the automated city left behind. Each one helps, and none of them works without you.", Vector2(2290, 112), 1440, f_body, 54, LILAC)


func _group(g: Dictionary, members: Array, col: int) -> void:
	var x := MARGIN + col * COL
	var row: int = g.row
	var y := 330.0 + row * 1250.0
	var w := members.size() * COL
	var tone := Color(g.tone as String)
	var title := _text(g.title, Vector2(x + 24, y - 12), w, f_title, 74, tone.lightened(0.55))
	var tw := f_title.get_string_size(title.text, HORIZONTAL_ALIGNMENT_LEFT, -1, 74).x
	var rule := Polygon2D.new()
	var x0 := x + 24 + tw + 34
	var x1 := x + w - 30
	rule.polygon = PackedVector2Array([Vector2(x0, y + 42), Vector2(x0 + 60, y + 37), Vector2(x1, y + 42), Vector2(x0 + 60, y + 48)])
	rule.color = tone.lightened(0.2)
	page.add_child(rule)
	for i in members.size():
		_card(g, members[i], Vector2(x + i * COL, y + 70), col + i + row * 5)


func _card(g: Dictionary, item: Dictionary, p: Vector2, index: int) -> void:
	var splash := ColorRect.new()
	splash.position = p + Vector2(-50, -20)
	splash.size = Vector2(COL + 100, 760)
	splash.material = _shader("brush_splash", {"tone": Color(g.tone as String), "deep": Color(g.deep as String), "seed": index * 1.37 + 0.5})
	page.add_child(splash)

	var img := Image.load_from_file("res://renders/sprites/%s.png" % item.id)
	assert(img != null, "Run render_items.tscn first")
	img.generate_mipmaps()
	var s := TextureRect.new()
	s.texture = ImageTexture.create_from_image(img)
	s.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
	s.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	s.size = Vector2.ONE * (COL + 30)
	s.position = p + Vector2(-15, -2)
	s.material = _shader("sprite_ink", {"width": 7.0 * img.get_width() / s.size.x})
	page.add_child(s)

	var tx := p.x + 24
	var tw := COL - 54
	var y := p.y + 728
	_text(item.name, Vector2(tx, y), tw + 30, f_title, 70, CREAM)
	_text("%s, %s" % [item.tiles, "from the brief" if item.source == "brief" else "new idea"], Vector2(tx, y + 80), tw, f_body, 38, LILAC)
	y += 138
	for block: Array in [
		[item.does, f_body, 43, CREAM],
		["Made from: " + _lower_first(item.made_from), f_body, 38, LILAC],
		["You: " + _lower_first(item.you_do), f_bold, 43, GOLD],
	]:
		var font: Font = block[1]
		var px: int = block[2]
		_text(block[0], Vector2(tx, y), tw, font, px, block[3])
		y += font.get_multiline_string_size(block[0], HORIZONTAL_ALIGNMENT_LEFT, tw, px).y + 12.0


func _lower_first(t: String) -> String:
	return t.left(1).to_lower() + t.substr(1)
