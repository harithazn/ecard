extends Node
## Ties the game together: title, play, the old works, talking, sleeping and the ending.

var ui := GameUI.new()
var world: World
var works: WorksView
var playing := false
var fishing := false
var settings := {"gentle": false, "full": false, "slow": false}
var title_cam: Camera3D
var title_time := 0.0
var wind_down := 0.0


func _ready() -> void:
	_keys()
	load_settings()
	ui.main = self
	add_child(ui)
	Game.day_ended.connect(_on_day_ended)
	if DisplayServer.is_touchscreen_available():
		ui.use_touch()
	get_window().size_changed.connect(_fit)
	_fit()
	to_title()


## Small screens get bigger writing.
func _fit() -> void:
	var s := Vector2(DisplayServer.window_get_size()) / maxf(1.0, DisplayServer.screen_get_scale())
	get_window().content_scale_factor = 1.3 if minf(s.x, s.y) < 520.0 else 1.0


func _keys() -> void:
	var map := {
		"left": [KEY_A, KEY_LEFT], "right": [KEY_D, KEY_RIGHT], "up": [KEY_W, KEY_UP], "down": [KEY_S, KEY_DOWN],
		"use": [KEY_SPACE], "interact": [KEY_E, KEY_ENTER], "give": [KEY_G], "menu": [KEY_TAB, KEY_I], "journal": [KEY_J], "map": [KEY_M],
		"cancel": [KEY_ESCAPE], "zoom_in": [KEY_EQUAL, KEY_KP_ADD], "zoom_out": [KEY_MINUS, KEY_KP_SUBTRACT], "next": [], "prev": [],
	}
	var pad := {"use": JOY_BUTTON_X, "interact": JOY_BUTTON_A, "give": JOY_BUTTON_Y, "menu": JOY_BUTTON_START, "cancel": JOY_BUTTON_B, "journal": JOY_BUTTON_BACK, "next": JOY_BUTTON_RIGHT_SHOULDER, "prev": JOY_BUTTON_LEFT_SHOULDER}
	var stick_axes := {"left": [JOY_AXIS_LEFT_X, -1.0], "right": [JOY_AXIS_LEFT_X, 1.0], "up": [JOY_AXIS_LEFT_Y, -1.0], "down": [JOY_AXIS_LEFT_Y, 1.0]}
	for a: String in map:
		if not InputMap.has_action(a):
			InputMap.add_action(a, 0.25)
		for k: int in map[a]:
			var e := InputEventKey.new()
			e.physical_keycode = k
			InputMap.action_add_event(a, e)
		if pad.has(a):
			var b := InputEventJoypadButton.new()
			b.button_index = pad[a]
			InputMap.action_add_event(a, b)
		if stick_axes.has(a):
			var m := InputEventJoypadMotion.new()
			m.axis = stick_axes[a][0]
			m.axis_value = stick_axes[a][1]
			InputMap.action_add_event(a, m)


func load_settings() -> void:
	var c := ConfigFile.new()
	if c.load("user://settings.cfg") == OK:
		for k: String in settings:
			settings[k] = c.get_value("play", k, settings[k])
		Sound.music_volume = c.get_value("sound", "music", 0.7)
		Sound.sound_volume = c.get_value("sound", "effects", 0.8)
	apply_settings()


func save_settings() -> void:
	var c := ConfigFile.new()
	for k: String in settings:
		c.set_value("play", k, settings[k])
	c.set_value("sound", "music", Sound.music_volume)
	c.set_value("sound", "effects", Sound.sound_volume)
	c.save("user://settings.cfg")


func apply_settings() -> void:
	if DisplayServer.get_name() != "headless":
		var want := DisplayServer.WINDOW_MODE_FULLSCREEN if settings.full else DisplayServer.WINDOW_MODE_WINDOWED
		if DisplayServer.window_get_mode() != want and (settings.full or DisplayServer.window_get_mode() == DisplayServer.WINDOW_MODE_FULLSCREEN):
			DisplayServer.window_set_mode(want)


# Title, starting, leaving -----------------------------------------------------

func _clear_levels() -> void:
	if works:
		works.queue_free()
		works = null
	if world:
		world.queue_free()
		world = null


func _make_world() -> void:
	_clear_levels()
	await get_tree().process_frame
	world = World.new()
	world.main = self
	add_child(world)
	move_child(world, 0)


## The title shows the village as it could be: mended, lit, at the end of a warm day.
func to_title() -> void:
	playing = false
	Game.paused = true
	ui._drop()
	await ui.dark()
	Game.new_game(0, "Newcomer", "Lantern Farm", 21)
	for b: String in DB.REBUILDS:
		Game.S.rebuilt[b] = 1
		Game.S.npcs[DB.REBUILDS[b].who] = {"h": 0, "talked": true, "gift": true, "scenes": {}, "met": true}
	Game.S.flags = {"robot_awake": true}
	Game.S.quests = {}
	Game.S.briefed = {}
	Game.S.river = 100.0
	Game.S.day = 18
	Game.S.min = 1146.0
	Game.S.pos = [57.5, 25.5]
	await _make_world()
	world.hero.visible = false
	world.hero.frozen = true
	world.hero.set_process(false)
	world.cursor.visible = false
	title_cam = Camera3D.new()
	title_cam.fov = 20
	world.add_child(title_cam)
	title_cam.current = true
	RenderingServer.global_shader_parameter_set("focus", Vector4(0, 0, 0, 0))
	Sound.music("title")
	Sound.wet(false)
	ui.title()
	ui.lift()


func begin(slot: int, player: String, farm: String) -> void:
	await ui.dark()
	Game.new_game(slot, player, farm)
	Sound.music("opening")
	await ui.cards(Story.OPENING, true)
	await _start_playing()
	_first_steps()


func _first_steps() -> void:
	var tips := ["Drag the circle to walk", "Use works with what you are holding. Talk opens things and speaks to people", "Follow the gold arrow"] if ui.touch_ui else ["Walk with WASD or the arrow keys", "Click or press Space to use what you are holding. E opens things and speaks to people", "Follow the gold arrow. Tab opens your bag"]
	for t: String in tips:
		ui.toast(t, "")
		await get_tree().create_timer(5.5).timeout


func continue_game(slot: int) -> void:
	ui._drop()
	await ui.dark()
	if not Game.load_game(slot):
		ui.toast("That farm could not be opened", "")
		ui.title()
		ui.lift()
		return
	await _start_playing()


func _start_playing() -> void:
	title_cam = null
	ui._drop()
	ui.modal_name = ""
	await _make_world()
	playing = true
	ui.refresh_all()
	_mood()
	await ui.lift()


func _mood() -> void:
	## Picks the music for where and when we are.
	if not playing:
		return
	if works:
		Sound.music("works")
	elif Game.is_dark():
		Sound.music("night")
	else:
		Sound.music(["spring", "summer", "autumn", "winter"][Game.season()])
	Sound.wet(Game.S.weather == "rain" and works == null)


# Every frame ------------------------------------------------------------------

func level() -> Node:
	return works if works else world


func _process(delta: float) -> void:
	if title_cam and is_instance_valid(title_cam):
		title_time += delta
		var c := Vector3(53.5 + sin(title_time * 0.05) * 5.0, 1.2, 24.5 + cos(title_time * 0.04) * 1.5)
		var b := Basis.from_euler(Vector3(deg_to_rad(-27), deg_to_rad(32), 0))
		title_cam.transform = Transform3D(b, c + b.z * 34.0)
	if not playing:
		return
	var hold: bool = ui.busy() or fishing
	Game.paused = hold
	var l := level()
	if l == null or l.hero == null:
		return
	if l.hero.frozen != hold and not (works and works.caught):
		l.hero.frozen = hold
	Game.tick(delta * (0.67 if settings.slow else 1.0))
	if world and world.hunt.has("left") and not hold:
		world.hunt.left -= delta
		ui.set_prompt("%d seconds. %d found" % [ceili(world.hunt.left), world.hunt.found])
		if world.hunt.left <= 0.0 or world.hunt.spots.is_empty():
			var n := world.end_hunt()
			Sound.play("bell")
			say("", [Game.finish_festival("hunt", n)])
		return
	if fishing:
		pass
	elif hold:
		ui.set_prompt("")
	else:
		var n: Dictionary = l.nearby()
		var text := ""
		if not n.is_empty():
			text = "%s   %s" % ["E" if ui.touch_ui == null else "Talk:", n.label]
			if n.kind == "talk" and can_give(n.who):
				text += "       G   Give %s" % DB.name_of(Game.held().id).to_lower()
		ui.set_prompt(text)
	if l.hero.riding and Input.is_action_pressed("use") and world and not works:
		world.plough()
	wind_down -= delta
	if wind_down <= 0.0:
		wind_down = 3.0
		_mood()


func stick(v: Vector2) -> void:
	if level():
		level().hero.stick = v


func select(i: int) -> void:
	if not playing:
		return
	Game.S.sel = i
	Sound.play("click", -12.0)
	ui.refresh_bar()
	Game.changed.emit("bag")


func touch_action(a: String) -> void:
	if not playing or ui.busy() or fishing:
		return
	match a:
		"use": level().use()
		"interact": level().interact()
		"give": level().give()


func _unhandled_input(e: InputEvent) -> void:
	if e is InputEventScreenTouch:
		ui.use_touch()
	if e.is_action_pressed("cancel"):
		if ui.modal and ui.modal_name != "must":
			ui.close()
		elif playing and not ui.busy() and not fishing:
			ui.open_menu("settings")
		get_viewport().set_input_as_handled()
		return
	if not playing or fishing:
		return
	for a: Array in [["menu", "bag"], ["journal", "journal"], ["map", "map"]]:
		if e.is_action_pressed(a[0]):
			get_viewport().set_input_as_handled()
			if ui.modal and ui.modal_name == "menu" and ui.tab == a[1]:
				ui.close()
			elif ui.modal == null and not ui.busy() or ui.modal_name == "menu":
				ui.open_menu(a[1])
			return
	if ui.busy():
		return
	var h: Hero = level().hero
	if e is InputEventMouseMotion:
		h.mouse_to_tile(e.position)
	elif e is InputEventMouseButton and e.pressed:
		h.mouse_to_tile(e.position)
		match e.button_index:
			MOUSE_BUTTON_LEFT: level().use()
			MOUSE_BUTTON_RIGHT: level().interact()
			MOUSE_BUTTON_WHEEL_UP: select(posmod(Game.S.sel - 1, 10))
			MOUSE_BUTTON_WHEEL_DOWN: select(posmod(Game.S.sel + 1, 10))
	elif e.is_action_pressed("use"):
		h.mouse_age = 99.0
		level().use()
	elif e.is_action_pressed("interact"):
		level().interact()
	elif e.is_action_pressed("give"):
		level().give()
	elif e.is_action_pressed("next"):
		select(posmod(Game.S.sel + 1, 10))
	elif e.is_action_pressed("prev"):
		select(posmod(Game.S.sel - 1, 10))
	elif e.is_action_pressed("zoom_in"):
		h.zoom = maxf(7.5, h.zoom - 1.0)
	elif e.is_action_pressed("zoom_out"):
		h.zoom = minf(15.0, h.zoom + 1.0)
	elif e is InputEventKey and e.pressed and not e.echo and e.physical_keycode >= KEY_0 and e.physical_keycode <= KEY_9:
		select(posmod(e.physical_keycode - KEY_0 - 1, 10))


# Talking ----------------------------------------------------------------------

func say(who: String, lines: Array) -> void:
	await ui.say(who, lines.map(Game.fill))


func talk(who: String) -> void:
	await ui.say(who, Game.talk(who))
	world.sync_people(false)
	if Game.S.flags.has("finished") and not Game.S.flags.has("credits"):
		Game.flag("credits")
		Sound.music("title")
		await ui.cards(Story.CREDITS)


func can_give(who: String) -> bool:
	var h := Game.held()
	if h.is_empty() or DB.item(h.id).k in ["tool", "key", "seed", "place"]:
		return false
	return h.id in Story.ROBOT.love if who == "robot" else not Game.S.npcs[who].gift


func give_to(who: String) -> void:
	if not can_give(who):
		return
	var id: String = Game.held().id
	var line: String = Game.gift(who)
	if line != "":
		Game.S.touched["gift_" + id] = true
		Sound.play("gift")
		world.burst(world.people[who].node.position + Vector3(0, 1.8, 0), Color("ff7a9c"), 9, 1.8)
		await say(who, [line])


func ask_eat(i: int) -> void:
	var s: Variant = Game.S.bag[i]
	if s == null:
		return
	if await ui.ask("Eat it?", "%s gives %d energy." % [DB.name_of(s.id), DB.item(s.id).e], ["Eat", "Keep it"]) == 0 and Game.eat(i):
		Sound.play("eat")


# Places -----------------------------------------------------------------------

func open_chest(o: Dictionary) -> void:
	Sound.play("open", -6.0)
	ui.chest(o)


func use_fixture(f: String) -> void:
	match f:
		"bin":
			if Game.S.projects.has("tractor") and not world.hero.riding:
				var i: int = await ui.ask("Shipping box", "The tractor is parked beside it.", ["Ship things", "Drive it", "Nothing"])
				if i == 1:
					world.hero.ride(true)
					ui.toast("Hold Space to plough as you drive. E to get off", "")
				if i != 0:
					return
			ui.shipping()
		"table": ui.seedling_table()
		"well", "fountain":
			if Game.count("can") > 0 and Game.S.water < Game.can_capacity():
				Game.use_tool("can", ValleyMap.FIXTURES[f])
				Sound.play("refill")
				ui.toast("The can is full", "can")
			else:
				say("", ["Cold, clear, and older than anything else here." if f == "well" else "Somebody has thrown in a coin. You decide not to ask what they wished for."])
		"board":
			if world.festival_open():
				festival()
			else:
				ui.notice()
		_:
			Game.S.min += 30
			Game.S.energy = minf(Game.energy_max(), Game.S.energy + 8)
			Game.changed.emit("energy")
			Game.changed.emit("clock")
			ui.toast("You sit, and half an hour goes by on its own", "")


func use_door(id: String) -> void:
	match id:
		"cottage":
			if Game.S.spill.size() > 0 and Game.collect_spill():
				return
			var opts := ["Sleep until morning"]
			if Game.can_cook():
				opts.append("Cook")
			opts.append("Not yet")
			var i: int = await ui.ask(Game.S.farm, "The bed is made. The kettle is on." if Game.S.min < 1200 else "It is late, and the bed is warm.", opts)
			if i == 0:
				sleep()
			elif i == 1 and Game.can_cook():
				ui.kitchen(true)
		"old_shed":
			if Game.S.quests.get("wake", "") == "active":
				Game.flag("found_robot")
				Sound.play("open")
				await ui.say("", ["Something large is sitting in the corner with a notebook on its lap. It has been here long enough for the ivy to find it.", "You find a switch behind one ear. It is stiff. Then it is not."])
				Sound.play("wake")
				await ui.blink("Two lights come on in the dark.")
				await ui.say("robot", Game.talk("robot"))
				world.refresh_all.call_deferred()
		"works":
			if not Game.S.quests.has("under_hill"):
				Sound.play("no", -6.0)
				say("", ["A round steel door, taller than you. It does not move. There is warm air coming from under it."])
				return
			choose_floor()
		"market":
			if not Game.S.rebuilt.has("market"):
				if Game.can_rebuild("market") and await ui.ask("The Market", "The shopkeeper robot waits for you to buy something. The villagers have left a plan on the counter.", ["Shop", "See the plan"]) == 1:
					ui.rebuild_panel("market")
					return
				if not Game.S.touched.has("met_bot"):
					Game.S.touched["met_bot"] = true
					await ui.say("bot", Story.BOT_LINES)
				ui.shop()
			elif Game.market_open():
				ui.shop()
			else:
				say("", ["A handwritten sign: BACK SOON. In smaller letters: 8 until 8, sorry, I live upstairs."])
		"coop": ui.animal_panel()
		_:
			if Game.can_rebuild(id):
				ui.rebuild_panel(id)
			elif not Game.S.rebuilt.has(id):
				say("", [{"bakery": "Boarded up. There is an oven in there. You can see its door through the gap.", "workshop": "The workbench is still inside, with a mug on it.", "forge": "An anvil sits on the floor. It looks as if people have tried to move it.", "kitchen": "One very long table, upside down.", "library": "Shelves, and a smell of paper that has given up.", "garden": "Half the glass is gone. The plants inside have not noticed.", "boathouse": "A rowing boat hangs from the rafters with a bird's nest in it."}[id]])
			else:
				match id:
					"bakery": ui.small_shop("The Bakery", Color("a8472c"), [["loaf", 110], ["toast", 75]], "Baked this morning.")
					"workshop": ui.workshop()
					"forge": ui.forge()
					"kitchen": ui.kitchen(false)
					"library": ui.museum()
					"garden": ui.small_shop("The Garden House", Color("2f7a4c"), [["compost", 28], ["apple_sapling", 220], ["hay", 7]], "The gardener is pretending not to watch what you choose.")
					"boathouse": ui.river_book()


func do_rebuild(id: String) -> void:
	await ui.dark()
	if not Game.rebuild(id):
		await ui.lift()
		return
	Sound.play("build")
	Game.S.min = minf(1200.0, Game.S.min + 120)
	ui.curtain_text.text = "Two hours of hammering later"
	ui.curtain_text.modulate.a = 1.0
	world.sync_people(true)
	await get_tree().create_timer(1.8).timeout
	ui.curtain_text.modulate.a = 0.0
	await ui.lift()
	ui.toast("%s has moved in" % Story.PEOPLE[DB.REBUILDS[id].who].n, "")


func give_monument() -> void:
	if Game.build_monument():
		await ui.dark()
		Sound.play("build")
		await ui.cards(["The carpenter built the frame. The smith poured the bronze and asked everyone to look away for the face.", "The gardener planted the flowers in a ring and told the bees.", "The baker brought something in a cloth, and for once nobody was told to wait until it cooled."])
	else:
		say("", ["Forty stone, four copper bars and six wild flowers. Chests on the farm count."])


# Sleeping ---------------------------------------------------------------------

func sleep() -> void:
	await ui.dark()
	Game.end_day()


func _on_day_ended(report: Dictionary) -> void:
	if not playing:
		return
	if ui.curtain.color.a < 0.9:
		await ui.dark()
	if works:
		works.queue_free()
		works = null
		world.set_shown(true)
	world.hunt = {}
	world.hero.ride(false)
	world.hero.cam.current = true
	world.refresh_all()
	_mood()
	await ui.lift()
	ui.summary(report)
	Sound.play("morning")


# The old works ----------------------------------------------------------------

func choose_floor() -> void:
	var opts := ["Floor 1"]
	var deep := [1]
	for f: int in [6, 11]:
		if Game.S.works_max >= f - 1 and Game.works_limit() >= f:
			opts.append("Floor %d" % f)
			deep.append(f)
	opts.append("Stay up here")
	var i: int = await ui.ask("The Old Works", "Warm air, a hum, and stairs going down." if Game.S.works_max == 0 else "You have been as far as floor %d." % Game.S.works_max, opts)
	if i < deep.size():
		enter_works(deep[i])


func enter_works(depth: int) -> void:
	await ui.dark()
	world.hero.ride(false)
	world.set_shown(false)
	_open_floor(depth)
	_mood()
	await ui.lift()
	if depth == 1 and not Game.S.touched.has("works_hint"):
		Game.S.touched["works_hint"] = true
		ui.toast("Light every lamp to open the hatch. Levers flip some of them", "")
		ui.toast("Throw junk to send a tidy-up robot the other way", "bottle")


func _open_floor(depth: int) -> void:
	if works:
		works.queue_free()
	works = WorksView.new()
	add_child(works)
	works.open(depth, self)
	Game.S.works_max = maxi(Game.S.works_max, depth)
	Game.check_quests()
	ui.toast("Floor %d" % depth, "")


func go_deeper() -> void:
	var d: int = works.plan.depth
	if d >= Works.LAST:
		leave_works()
		return
	if d + 1 > Game.works_limit():
		Sound.play("no", -6.0)
		say("", ["Rusted solid. You would need a %s pick to shift this." % ("copper" if d == 5 else "steel")])
		return
	Sound.play("stairs")
	await ui.dark()
	_open_floor(d + 1)
	await ui.lift()


func leave_works() -> void:
	Sound.play("stairs")
	await ui.dark()
	works.queue_free()
	works = null
	world.set_shown(true)
	var d: Vector2i = ValleyMap.BUILDINGS.works.door
	world.hero.place_at(Vector2(d.x + 0.5, d.y + 1.4))
	world.sync_people(true)
	world.show_held()
	_mood()
	await ui.lift()


# Fishing ----------------------------------------------------------------------

func start_fishing(t: Vector2i, hero: Hero) -> void:
	var spot := Vector2i(-999, 0)
	for i in range(1, 5):
		var x := hero.tile() + hero.aim_dir() * i
		if ValleyMap.is_water(x.x + 0.5, x.y + 0.5) and not ValleyMap.JETTY.has_point(x):
			spot = x + hero.aim_dir() * 1
			break
	if spot.x < -900:
		Sound.play("swish", -6.0)
		ui.toast("Cast towards the river", "rod")
		return
	if not Game.spend(3.0, "fishing"):
		return
	fishing = true
	Sound.play("cast")
	await get_tree().create_timer(0.35).timeout
	var bob := Art.model("float")
	bob.position = Vector3(spot.x + 0.5, -0.20, spot.y + 0.5)
	world.add_child(bob)
	world.burst(bob.position, Color("8fe4ff"), 8, 1.8)
	Sound.play("plop")
	var wait := randf_range(1.6, 4.2)
	var c: Dictionary = Game.roll_catch()
	var gone := false
	while wait > 0.0:
		await get_tree().process_frame
		wait -= get_process_delta_time()
		bob.position.y = -0.20 + sin(Time.get_ticks_msec() * 0.004) * 0.025
		if Input.is_action_just_pressed("cancel"):
			gone = true
			break
	if not gone:
		Sound.play("bite")
		ui.set_prompt("Something is pulling! Press now")
		hero.shake = 0.3
		var left := 1.15
		var struck := false
		while left > 0.0 and not struck:
			await get_tree().process_frame
			left -= get_process_delta_time()
			bob.position.y = -0.34 + sin(Time.get_ticks_msec() * 0.03) * 0.05
			struck = Input.is_action_just_pressed("use") or Input.is_action_just_pressed("interact") or Input.is_mouse_button_pressed(MOUSE_BUTTON_LEFT)
		ui.set_prompt("")
		if not struck:
			ui.toast("It got away", "")
		elif c.junk:
			Sound.play("splash")
			Game.land(c)
		else:
			if not Game.S.touched.has("reel_hint"):
				Game.S.touched["reel_hint"] = true
				ui.toast("Hold to lift the green bar. Keep the fish inside it", "rod")
			var r: Array = await ui.reel(c.hard, settings.gentle)
			if r[0]:
				Sound.play("splash")
				Game.land(c, r[1])
				if r[1]:
					ui.toast("Perfect catch", c.id)
			else:
				ui.toast("The line went slack", "")
	bob.queue_free()
	await get_tree().create_timer(0.25).timeout
	fishing = false


# Festivals --------------------------------------------------------------------

func festival() -> void:
	var f: Dictionary = Game.festival_today()
	if await ui.ask(f.n, f.text, ["Join in", "Later"]) != 0:
		return
	match f.game:
		"hunt":
			await say("gardener" if Game.S.npcs.has("gardener") else "", ["Fourteen packets, hidden about the village. Off you go. Mind my borders."])
			world.start_hunt()
			Sound.play("bell")
		"market":
			ui.shop()
			await ui.closed
			say("", [Game.finish_festival("market", 0)])
		"fair":
			var best := 0
			var what := ""
			for s: Variant in Game.S.bag:
				if s != null and DB.item(s.id).k in ["crop", "food", "animal"] and Game.sell_price(s.id, s.q) > best:
					best = Game.sell_price(s.id, s.q)
					what = s.id
			if what == "":
				say("", ["The gardener looks at your empty hands, then at you, then at your hands. Bring something you grew."])
				return
			await say("", ["You set down your %s. The gardener walks round it twice." % DB.name_of(what).to_lower(), Game.finish_festival("fair", best)])
			Sound.play("quest")
		"lantern":
			if Game.S.npcs.is_empty():
				say("", ["One lantern, and nobody to share it with yet. Next year."])
				return
			await say("", ["Everyone writes a name, folds it, and drops it in the smith's hat. Then everyone pretends not to have seen which one you drew.", Game.finish_festival("lantern", 0)])
	world.sync_people(false)


# The end of his story ---------------------------------------------------------

func farewell() -> void:
	Sound.music("farewell")
	var robot: Actor = world.people.robot.node
	world.hero.actor.look_towards(Vector2(robot.position.x - world.hero.position.x, robot.position.z - world.hero.position.z))
	# The village, as you both see it from up there.
	ui.backdrop("hill")
	await get_tree().create_timer(1.5).timeout
	await ui.say("robot", Story.ENDING_WALK.map(Game.fill))
	await ui.cards([["hill", "The lamps came on in the village, one at a time."], ["hill", "You could not say, afterwards, which of them was lit when his went out."], "In the morning everybody came up the hill. Nobody had arranged it."], true)
	ui.backdrop("")
	Game.flag("farewell")
	Game.S.min = 1290.0
	world.sync_people(true)
	await ui.lift()
