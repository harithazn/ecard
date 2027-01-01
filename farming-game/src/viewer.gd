extends Node3D
## Live viewer. Left/right changes item, 1 2 3 changes the light, drag or A/D turns the item.

var items: Array
var index := 0
var mood := "dusk"
var spin := 0.0
var auto_spin := true
var model: Node3D
var lights: Node3D
var cam := Camera3D.new()
var title := Label.new()
var body := Label.new()


func _ready() -> void:
	items = ItemData.load_all()
	add_child(cam)
	_build_ui()
	_set_mood("dusk")
	_show_item(0)


func _build_ui() -> void:
	var ui := CanvasLayer.new()
	add_child(ui)
	var box := VBoxContainer.new()
	box.set_anchors_and_offsets_preset(Control.PRESET_BOTTOM_LEFT, Control.PRESET_MODE_MINSIZE, 32)
	box.grow_vertical = Control.GROW_DIRECTION_BEGIN
	box.add_theme_constant_override("separation", 8)
	ui.add_child(box)
	title.add_theme_font_override("font", load("res://fonts/Almendra-Bold.ttf"))
	title.add_theme_font_size_override("font_size", 48)
	title.add_theme_color_override("font_color", Color("fdeecb"))
	body.add_theme_font_override("font", load("res://fonts/AlegreyaSans-Medium.ttf"))
	body.add_theme_font_size_override("font_size", 22)
	body.add_theme_color_override("font_color", Color("ffc247"))
	box.add_child(title)
	box.add_child(body)
	var row := HBoxContainer.new()
	box.add_child(row)
	_button(row, "Previous", func() -> void: _show_item(index - 1))
	_button(row, "Next", func() -> void: _show_item(index + 1))
	for m: String in ["day", "dusk", "night"]:
		_button(row, m.capitalize(), _set_mood.bind(m))


func _button(row: Node, label: String, action: Callable) -> void:
	var b := Button.new()
	b.text = label
	b.custom_minimum_size = Vector2(96, 44)
	b.pressed.connect(action)
	row.add_child(b)


func _set_mood(m: String) -> void:
	mood = m
	if lights:
		lights.queue_free()
	lights = Stage.lights(m)
	add_child(lights)


func _show_item(i: int) -> void:
	index = wrapi(i, 0, items.size())
	if model:
		model.queue_free()
	var item: Dictionary = items[index]
	model = FarmItems.build(item.id)
	add_child(model)
	Stage.frame(cam, model, 32.0, 30.0, 1.5)
	cam.current = true
	cam.v_offset = -cam.transform.origin.length() * 0.018
	title.text = item.name
	body.text = "%s\nYou: %s" % [item.does, item.you_do]


func _process(delta: float) -> void:
	var turn := Input.get_axis("ui_page_up", "ui_page_down")
	if Input.is_key_pressed(KEY_A):
		turn -= 1.0
	if Input.is_key_pressed(KEY_D):
		turn += 1.0
	if turn != 0.0:
		auto_spin = false
	spin += delta * (turn * 1.6 + (0.25 if auto_spin else 0.0))
	model.rotation.y = spin
	for n: Node in model.find_children("Fan*", "Node3D", true, false):
		(n as Node3D).rotate_object_local(Vector3.BACK, delta * 2.4)


func _unhandled_input(e: InputEvent) -> void:
	if e is InputEventMouseMotion and e.button_mask & MOUSE_BUTTON_MASK_LEFT:
		auto_spin = false
		spin += e.relative.x * 0.01
	elif e is InputEventKey and e.pressed and not e.echo:
		match e.keycode:
			KEY_LEFT: _show_item(index - 1)
			KEY_RIGHT: _show_item(index + 1)
			KEY_1: _set_mood("day")
			KEY_2: _set_mood("dusk")
			KEY_3: _set_mood("night")
