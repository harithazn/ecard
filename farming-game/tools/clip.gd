extends SceneTree
## Films the trailer, one shot at a time, by playing the real game. tools/clip.py runs every shot and edits them together.
## godot --path . --fixed-fps 30 --resolution 1920x1080 --script tools/clip.gd -- shot folder

var M: Node
var G: Node
var out := ""
var rolling := false
var n := 0
var heard := []
var speaker := ""
var busy := false
var words: Control
var kit: GDScript


func _initialize() -> void:
	# Nothing is drawn until a shot is rolling. This counts on --fixed-fps.
	RenderingServer.render_loop_enabled = false
	var a := OS.get_cmdline_user_args()
	out = a[1]
	DirAccess.make_dir_recursive_absolute(out)
	await process_frame
	G = root.get_node("Game")
	kit = load("res://src/game/ui_kit.gd")
	root.get_node("Sound").played.connect(func(id: String, db: float, _p: float) -> void:
		if rolling:
			heard.append([n, id, db, _pitch() if id.begins_with("voice") else 1.0]))
	M = load("res://scenes/game.tscn").instantiate()
	root.add_child(M)
	while not M.title_cam:
		await process_frame
	while M.ui.curtain.color.a > 0.02:
		await process_frame
	await call("_" + a[0])
	var f := FileAccess.open(out + "/sound.json", FileAccess.WRITE)
	f.store_string(JSON.stringify({"frames": n, "heard": heard}))
	f.close()
	print("filmed ", a[0], " ", n)
	quit()


func _pitch() -> float:
	return M.ui.PITCH.get(speaker, 1.0)


# -- filming -------------------------------------------------------------------

func roll() -> void:
	rolling = true
	RenderingServer.render_loop_enabled = true


func cut() -> void:
	rolling = false
	RenderingServer.render_loop_enabled = false


## One frame of film.
func frame() -> void:
	await process_frame
	if rolling:
		await RenderingServer.frame_post_draw
		n += 1
		root.get_texture().get_image().save_jpg("%s/%04d.jpg" % [out, n], 0.94)


func frames(k: int) -> void:
	for i in k:
		await frame()


func press(a: String) -> void:
	for down in [true, false]:
		var e := InputEventAction.new()
		e.action = a
		e.pressed = down
		Input.parse_input_event(e)
		await frames(2)


func hero() -> Node3D:
	return M.level().hero


## Walks in a straight line with the stick until close enough.
func stroll(to: Vector2, most := 400, pace := 1.0) -> void:
	for i in most:
		var h := hero()
		var d := to - Vector2(h.position.x, h.position.z)
		if d.length() < 0.10:
			break
		var y := deg_to_rad(32.0)
		h.stick = Vector2(d.x * cos(y) - d.y * sin(y), d.x * sin(y) + d.y * cos(y)).normalized() * minf(pace, d.length() * 2.5 + 0.25)
		await frame()
	hero().stick = Vector2.ZERO


func face(t: Vector2i) -> void:
	var d: Vector2i = t - hero().tile()
	hero().mouse_age = 99.0
	hero().facing = Vector2i(signi(d.x), 0) if absi(d.x) >= absi(d.y) else Vector2i(0, signi(d.y))
	hero().face_target()


func hold(id: String) -> void:
	for i in G.S.bag.size():
		if G.S.bag[i] != null and G.S.bag[i].id == id:
			if i > 9:
				G.swap_slots(9, i)
				i = 9
			M.select(i)
			return


## A painted line of words across the bottom.
func say_over(text: String, tone := "3b2270") -> void:
	if words:
		words.queue_free()
	words = Control.new()
	words.set_anchors_preset(Control.PRESET_FULL_RECT)
	words.mouse_filter = Control.MOUSE_FILTER_IGNORE
	M.ui.root.add_child(words)
	var l: Label = kit.label(text, 40, kit.CREAM, kit.title_font())
	var wide: float = kit.title_font().get_string_size(text, HORIZONTAL_ALIGNMENT_LEFT, -1, 40).x
	var bar: ColorRect = kit.stroke(Color(tone), text.length() * 0.7)
	bar.size = Vector2(wide + 290, 92)
	bar.position = Vector2(-20, M.ui.root.size.y - 150)
	l.position = Vector2(56, M.ui.root.size.y - 132)
	words.add_child(bar)
	words.add_child(l)
	words.modulate.a = 0.0
	words.position.x = -60.0
	var tw := create_tween().set_parallel()
	tw.tween_property(words, "modulate:a", 1.0, 0.35)
	tw.tween_property(words, "position:x", 0.0, 0.5).set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_OUT)


func scene(day: int, minute: float, weather := "sun", built := [], awake := true) -> void:
	M.ui._drop()
	M.ui.modal_name = ""
	G.new_game(8, "Newcomer", "Lantern Farm", 4)
	if awake:
		G.S.flags = {"robot_awake": true, "found_robot": true}
	for q: String in Story.QUESTS:
		G.S.quests[q] = "done"
	for b: String in built:
		G.S.rebuilt[b] = 1
		G.S.npcs[DB.REBUILDS[b].who] = {"h": 420, "talked": true, "gift": true, "scenes": {}, "met": true}
	G.S.day = day
	G.S.min = minute
	G.S.weather = weather
	G.S.river = 90.0
	G.S.coins = 640
	G.S.festival = G.festival_today().get("game", "")
	if awake:
		for k: String in G.S.nodes.keys():
			if G.S.nodes[k].t == "ivy":
				G.S.nodes.erase(k)
	await M._start_playing()
	while M.ui.curtain.color.a > 0.01:
		await process_frame
	for i in 30:
		await process_frame
	M.ui.guide.visible = false


## Moves trees and rocks out of the way of the camera.
func clear(r: Rect2i) -> void:
	for k: String in G.S.nodes.keys():
		if r.has_point(ValleyMap.unkey(k)) and G.S.nodes[k].t != "ivy":
			G.S.nodes.erase(k)
	M.world.sync_nodes()


func lens(z: float) -> void:
	hero().zoom = z
	hero().shown_zoom = z
	hero()._aim_camera(1.0)


func drift(to: float, secs: float) -> void:
	create_tween().tween_property(hero(), "zoom", to, secs).set_trans(Tween.TRANS_SINE)


# -- the shots -----------------------------------------------------------------

func _arrive() -> void:
	await scene(0, 400.0, "sun", [], false)
	M.ui.hud.visible = false
	hero().place_at(Vector2(42.5, 23.5))
	lens(12.0)
	drift(8.0, 4.5)
	roll()
	say_over("You left the city for the farm in an old photograph.")
	await stroll(Vector2(33.0, 23.3), 126, 0.55)
	cut()


func _ivy() -> void:
	await scene(0, 470.0, "sun", [], false)
	M.ui.hud.visible = false
	hold("sickle")
	clear(Rect2i(5, 21, 13, 7))
	hero().place_at(Vector2(11.5, 21.45))
	lens(6.5)
	for i in 10:
		await process_frame
	roll()
	for x in [11, 10, 9, 8]:
		await stroll(Vector2(x + 0.5, 21.45), 30)
		face(Vector2i(x, 20))
		await press("use")
		await frames(7)
	await frames(10)
	cut()


func _robot() -> void:
	await scene(0, 500.0)
	clear(Rect2i(7, 21, 12, 9))
	hero().place_at(Vector2(10.0, 22.5))
	lens(6.5)
	hero().actor.look_towards(Vector2(1.2, -0.7))
	M.world.people.robot.node.look_towards(Vector2(-1.2, 0.75))
	M.ui.hud.visible = false
	speaker = "robot"
	roll()
	M.ui.say("robot", ["Ah. Someone finally came back.", "@Who are you?", "The first one. They trained all the clever ones on me."])
	await frames(62)
	speaker = "newcomer"
	M.ui.advanced.emit()
	await frames(34)
	speaker = "robot"
	M.ui.advanced.emit()
	await frames(78)
	cut()


func _row() -> void:
	await scene(19, 620.0)
	var crops := ["tomato", "corn", "purple_tomato", "tomato", "corn", "purple_tomato", "tomato", "corn"]
	for k: String in G.S.nodes.keys():
		if Rect2i(10, 23, 18, 9).has_point(ValleyMap.unkey(k)):
			G.S.nodes.erase(k)
	for i in crops.size():
		for z in [26, 27]:
			G.S.soil[ValleyMap.key(Vector2i(13 + i, z))] = {"w": z == 27, "c": crops[(i + z) % 8], "g": 99 if z == 26 else 2 + i % 3, "f": 0}
	M.world.refresh_all()
	M.ui.hud.visible = false
	hero().place_at(Vector2(12.6, 25.5))
	lens(6.5)
	for i in 10:
		await process_frame
	roll()
	say_over("Grow the varieties the shops gave up on.", "1f6a4a")
	for i in 6:
		await stroll(Vector2(13.5 + i, 25.5), 30)
		face(Vector2i(13 + i, 26))
		await press("interact")
		await frames(6)
	await frames(14)
	cut()


func _ruin() -> void:
	await scene(8, 560.0)
	M.ui.hud.visible = false
	hero().place_at(Vector2(46.9, 20.5))
	hero().actor.look_towards(Vector2(1.2, -0.7))
	lens(7.0)
	for i in 8:
		await process_frame
	roll()
	say_over("Mend a building,", "a8472c")
	await frames(44)
	cut()


func _mended() -> void:
	await scene(8, 560.0, "sun", ["bakery"])
	M.ui.hud.visible = false
	hero().place_at(Vector2(46.9, 20.5))
	hero().actor.look_towards(Vector2(1.2, -0.7))
	lens(7.0)
	for i in 8:
		await process_frame
	roll()
	root.get_node("Sound").play("build")
	for i in 5:
		M.world.burst(Vector3(46.0 + i, 0.6, 18.3), Color("f3dcb0"), 12, 3.0)
	say_over("and somebody moves in.", "a8472c")
	await frames(70)
	cut()


func _baker() -> void:
	await scene(8, 560.0, "sun", ["bakery"])
	hero().place_at(Vector2(46.9, 20.5))
	hero().actor.look_towards(Vector2(1.2, -0.7))
	lens(6.5)
	M.ui.hud.visible = false
	speaker = "baker"
	roll()
	M.ui.say("baker", ["I've named the oven. I'm not telling you what. It's a private arrangement."])
	await frames(96)
	cut()


func _fish() -> void:
	await scene(18, 1080.0, "sun", ["boathouse"])
	G.add_item("tool_rod")
	hold("rod")
	G.S.touched["reel_hint"] = true
	hero().place_at(Vector2(45.0, 50.5))
	hero().facing = Vector2i(0, 1)
	hero().mouse_age = 99.0
	lens(8.5)
	for i in 10:
		await process_frame
	seed(5)
	M.ui.hud.visible = true
	roll()
	await press("use")
	await frames(30)
	cut()
	while not (M.ui.prompt_box.visible and M.ui.prompt.text.begins_with("Something")):
		await process_frame
	roll()
	await frames(12)
	await press("use")
	for i in 130:
		await frame()
		var r: Array = M.ui.root.get_children().filter(func(c: Node) -> bool: return c.has_signal("finished") and c.get("band") != null)
		if r.size() > 0:
			var reel: Control = r[0]
			if reel.fish > reel.at + reel.band * 0.5 + reel.speed * 0.30:
				Input.action_press("use")
			else:
				Input.action_release("use")
		elif not M.fishing:
			break
	Input.action_release("use")
	await frames(24)
	cut()


func _works() -> void:
	await scene(18, 900.0)
	G.S.tools.pick = 2
	M._open_floor(2)
	M.world.set_shown(false)
	M.ui.hud.visible = false
	for i in 20:
		await process_frame
	lens(9.5)
	drift(8.0, 4.0)
	roll()
	say_over("Mind the robots that never stopped tidying.", "2f4f9c")
	var route := _quiet_way()
	for t: Vector2i in route:
		await stroll(Vector2(t.x + 0.5, t.y + 0.5), 24)
		if M.works.caught or n > 110:
			break
	# They are very polite about it.
	words.visible = false
	while M.ui.curtain.color.a < 0.9 and n < 130:
		await frame()
	await frames(26)
	cut()


## The way from the stairs to the lift, by open floor.
func _quiet_way() -> Array:
	var from := {hero().tile(): hero().tile()}
	var q := [hero().tile()]
	var far: Vector2i = hero().tile()
	while q.size() > 0:
		var t: Vector2i = q.pop_front()
		far = t
		for d: Vector2i in [Vector2i.RIGHT, Vector2i.DOWN, Vector2i.UP, Vector2i.LEFT]:
			if not from.has(t + d) and not M.works.is_blocked(t + d):
				from[t + d] = t
				q.append(t + d)
	var way := [far]
	while way[0] != hero().tile():
		way.push_front(from[way[0]])
	return way


func _fair() -> void:
	await scene(37, 1095.0, "sun", DB.REBUILDS.keys())
	M.world.sync_people(true)
	M.ui.hud.visible = false
	hero().place_at(Vector2(57.5, 33.2))
	lens(7.0)
	drift(12.5, 4.5)
	for i in 10:
		await process_frame
	roll()
	say_over("Carry the tables out for the Harvest Fair.", "8a3d4e")
	await stroll(Vector2(57.6, 28.4), 80)
	await stroll(Vector2(55.9, 25.2), 70)
	while n < 132:
		await frame()
	cut()


func _snow() -> void:
	await scene(51, 1230.0, "snow", DB.REBUILDS.keys())
	M.world.sync_people(true)
	M.ui.hud.visible = false
	hero().place_at(Vector2(47.0, 25.5))
	lens(9.5)
	for i in 60:
		await process_frame
	roll()
	await stroll(Vector2(54.4, 25.5), 105, 0.55)
	cut()


func _hill() -> void:
	await scene(38, 1110.0, "sun", DB.REBUILDS.keys())
	M.ui.hud.visible = false
	M.ui.backdrop("hill")
	for i in 50:
		await process_frame
	speaker = "robot"
	roll()
	M.ui.say("robot", ["Look at that. Somebody has left a light on in the bakery. I used to have to remind people to turn them off."])
	await frames(138)
	cut()


func _end() -> void:
	M.ui._drop()
	M.ui.modal_name = ""
	for i in 20:
		await process_frame
	var bar: ColorRect = kit.stroke(Color("170c2b"), 3.0)
	bar.size = Vector2(1000, 190)
	bar.position = Vector2(-20, 250)
	var l: Label = kit.label("Come When You Can", 92, kit.CREAM, kit.title_font())
	l.position = Vector2(66, 282)
	for c: Control in [bar, l]:
		c.modulate.a = 0.0
		M.ui.root.add_child(c)
		create_tween().tween_property(c, "modulate:a", 1.0, 0.7).set_delay(0.3)
	roll()
	await frames(126)
	cut()
