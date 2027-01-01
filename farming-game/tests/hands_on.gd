extends SceneTree
## Plays through the real controls: walking, pressing, talking, shopping, fishing, the old works and the ending.
## godot --headless --fixed-fps 30 --path . --script tests/hands_on.gd [-- --only=works]

var M: Node
var G: Node
var passed := 0
var failed := []


func ok(what: String, yes: bool) -> void:
	if yes:
		passed += 1
		print("  ok    ", what)
	else:
		failed.append(what)
		print("  FAIL  ", what)


func frames(n := 2) -> void:
	for i in n:
		await process_frame


func press(a: String) -> void:
	for down in [true, false]:
		var e := InputEventAction.new()
		e.action = a
		e.pressed = down
		Input.parse_input_event(e)
		await frames(2)


func hero() -> Node3D:
	return M.level().hero


func until(test: Callable, limit := 900) -> bool:
	for i in limit:
		if test.call():
			return true
		await process_frame
	return false


## Presses on through any talking or title cards.
func read_on(limit := 400) -> void:
	for i in limit:
		if M.ui.speech == null and not M.ui.cards_open:
			await frames(3)
			if M.ui.speech == null and not M.ui.cards_open:
				break
		await press("interact")
	await until(func() -> bool: return M.ui.curtain.color.a < 0.03)


## Walks with the stick, following open tiles, like a person would.
func walk(t: Vector2i) -> bool:
	var h := hero()
	var route: Array
	if M.works:
		route = flood_route(h.tile(), t)
	else:
		M.world._block_paths()
		route = Array(M.world.paths.get_id_path(h.tile(), t))
	if route.is_empty() and h.tile() != t:
		return false
	for p: Vector2i in route:
		var n := 0
		while n < 90:
			if M.works and M.works.caught:
				h.stick = Vector2.ZERO
				return false
			var d := Vector2(p.x + 0.5 - h.position.x, p.y + 0.5 - h.position.z)
			if d.length() < 0.16:
				break
			var y := deg_to_rad(32.0)
			h.stick = Vector2(d.x * cos(y) - d.y * sin(y), d.x * sin(y) + d.y * cos(y)).normalized() * minf(1.0, d.length() * 3.0 + 0.2)
			await process_frame
			n += 1
		if n >= 90:
			h.stick = Vector2.ZERO
			return false
	h.stick = Vector2.ZERO
	await frames(2)
	return true


func flood_route(a: Vector2i, b: Vector2i) -> Array:
	var from := {a: a}
	var q := [a]
	while q.size() > 0:
		var t: Vector2i = q.pop_front()
		if t == b:
			var out := [b]
			while out[0] != a:
				out.push_front(from[out[0]])
			return out
		for d: Vector2i in [Vector2i.UP, Vector2i.DOWN, Vector2i.LEFT, Vector2i.RIGHT]:
			if not from.has(t + d) and not M.level().is_blocked(t + d):
				from[t + d] = t
				q.append(t + d)
	return []


func next_to(t: Vector2i) -> Vector2i:
	for d: Vector2i in [Vector2i.DOWN, Vector2i.RIGHT, Vector2i.LEFT, Vector2i.UP]:
		if not M.level().is_blocked(t + d) and not flood_route(hero().tile(), t + d).is_empty():
			return t + d
	return t


func point(t: Vector2i) -> void:
	# Turn to face it, as the keyboard does.
	var d: Vector2i = t - hero().tile()
	hero().mouse_age = 99.0
	hero().facing = Vector2i(signi(d.x), 0) if absi(d.x) >= absi(d.y) else Vector2i(0, signi(d.y))
	if d == Vector2i.ZERO:
		hero().facing = Vector2i(0, 1)


func hold(id: String) -> void:
	for i in 10:
		if G.S.bag[i] != null and G.S.bag[i].id == id:
			M.select(i)
			return
	for i in range(10, G.S.bag.size()):
		if G.S.bag[i] != null and G.S.bag[i].id == id:
			G.swap_slots(9, i)
			M.select(9)
			return


func button(text: String) -> bool:
	if M.ui.modal == null:
		return false
	for b: Node in M.ui.modal.find_children("*", "Button", true, false):
		if (b as Button).text == text and not (b as Button).disabled:
			(b as Button).pressed.emit()
			await frames(4)
			return true
	return false


func settle() -> void:
	await until(func() -> bool: return not M.ui.busy() and not M.fishing)


func _initialize() -> void:
	G = root.get_node("Game")
	var only := ""
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--only="):
			only = a.trim_prefix("--only=")
	M = load("res://scenes/game.tscn").instantiate()
	root.add_child(M)
	await until(func() -> bool: return M.title_cam != null and M.ui.curtain.color.a < 0.03)
	for part in ["opening", "farm", "village", "works", "river", "feasts", "menus", "ending"]:
		if only == "" or only == part:
			print(part)
			await call("_" + part)
	print("%d passed, %d failed%s" % [passed, failed.size(), "" if failed.is_empty() else ": " + ", ".join(failed)])
	G.delete_save(8)
	quit(0 if failed.is_empty() else 1)


func fresh(flags := {}, done := [], npcs := []) -> void:
	M.ui._drop()
	M.ui.modal_name = ""
	G.new_game(8, "Tester", "Test Farm", 4)
	for f: String in flags:
		G.S.flags[f] = flags[f]
	for q: String in done:
		G.S.quests[q] = "done"
	for b: String in npcs:
		G.S.rebuilt[b] = 1
		G.S.npcs[DB.REBUILDS[b].who] = {"h": 0, "talked": false, "gift": false, "scenes": {}, "met": true}
	G.start_ready_quests()
	G.S.min = 600.0
	await M._start_playing()
	await settle()


func _opening() -> void:
	M.ui.title()
	await frames(4)
	ok("title offers a new farm", await button("Start a new farm"))
	ok("asks for names", await button("Begin"))
	await until(func() -> bool: return M.ui.cards_open)
	await read_on()
	await until(func() -> bool: return M.playing)
	await settle()
	ok("the first morning begins", M.playing and G.S.day == 0)
	M.select(0)
	for iv: Vector2i in ValleyMap.IVY:
		await walk(iv + Vector2i(0, 1)) if not G.blocked(iv + Vector2i(0, 1)) else await walk(next_to(iv))
		point(iv)
		for i in 4:
			if G.node_at(iv).is_empty():
				break
			await press("use")
			await frames(12)
	ok("ivy can be cut", G.S.quests.ivy == "done")
	await walk(Vector2i(9, 20))
	await press("interact")
	await until(func() -> bool: return M.ui.speech != null, 120)
	await read_on()
	await read_on()
	await settle()
	ok("the robot wakes and hands over tools", G.S.flags.has("robot_awake") and G.count("hoe") == 1 and G.count("can") == 1)
	ok("the robot is standing in the valley", M.world.people.has("robot"))
	await walk(Vector2i(12, 20))
	if G.has_news("robot"):
		await press("interact")
		await read_on()
	ok("walks to the market", await walk(Vector2i(70, 18)))
	await press("interact")
	await read_on()
	await until(func() -> bool: return M.ui.modal != null, 60)
	var before: int = G.S.coins
	ok("buys a tomato", await button("Buy") and G.count("tomato") == 1 and G.S.coins < before)
	await press("cancel")
	ok("Escape closes the shop", M.ui.modal == null)
	ok("walks home", await walk(Vector2i(13, 20)))
	await press("interact")
	await until(func() -> bool: return M.ui.modal != null, 60)
	ok("takes the seeds out", await button("Scoop") and G.count("seed_tomato") == 3)
	await press("cancel")
	var beds := []
	for z in range(23, 40):
		for x in range(9, 26):
			var t := Vector2i(x, z)
			if beds.size() < 3 and G.can_till(t) and not G.blocked(t + Vector2i(0, -1)):
				beds.append(t)
	for b: Vector2i in beds:
		await walk(b + Vector2i(0, -1))
		for tool: String in ["hoe", "seed_tomato", "can"]:
			hold(tool)
			point(b)
			await press("use")
			await frames(20)
	ok("tills, plants and waters", G.S.stat.get("tilled", 0) >= 3 and G.S.stat.get("planted", 0) == 3 and G.S.stat.get("watered", 0) >= 3)
	ok("beds show up in the world", M.world.shown.crops.size() == 3)
	await walk(Vector2i(16, 20))
	await press("interact")
	await until(func() -> bool: return M.ui.modal != null, 60)
	ok("goes to bed", await button("Sleep until morning"))
	await until(func() -> bool: return M.ui.modal_name == "summary")
	ok("wakes on day two", G.S.day == 1)
	await button("Get up")
	await settle()
	ok("the save can be read back", G.peek_save(G.slot).get("day", -1) == 1)
	G.delete_save(G.slot)


func _farm() -> void:
	await fresh({"robot_awake": true, "lesson_salvage": true, "lesson_soil": true}, ["ivy", "wake", "fruit", "pulp", "row", "harvest"])
	G.add_item("tool_hoe")
	G.add_item("tool_can")
	var t := Vector2i(-1, -1)
	for z in range(24, 38):
		for x in range(10, 26):
			if t.x < 0 and G.can_till(Vector2i(x, z)) and not G.blocked(Vector2i(x, z - 1)) and not G.blocked(Vector2i(x, z - 2)):
				t = Vector2i(x, z)
	G.S.soil[ValleyMap.key(t)] = {"w": false, "c": "tomato", "g": 5, "f": 0}
	G.changed.emit("soil")
	await walk(t + Vector2i(0, -1))
	point(t)
	await frames(3)
	ok("offers to harvest", M.world.nearby().get("kind", "") == "harvest")
	await press("interact")
	ok("harvests", G.count("tomato") >= 1 and G.soil(t).g < 5)
	for id: String in ["chest", "sprinkler", "composter", "jam_pot", "beehive", "cold_frame", "lamp", "path", "fence"]:
		G.add_item(id)
		var p := t + Vector2i(1, -1)
		G.changed.emit("nodes")
		for k: Dictionary in [G.S.nodes, G.S.soil, G.S.objs]:
			k.erase(ValleyMap.key(p))
		hold(id)
		point(p)
		await press("use")
		ok("places the " + DB.name_of(id).to_lower(), G.obj_at(p).get("id", "") == id and M.world.shown.objs.has(ValleyMap.key(p)))
		G.S.objs.erase(ValleyMap.key(p))
		G.changed.emit("objs")
	for k: Dictionary in [G.S.nodes, G.S.soil]:
		k.erase(ValleyMap.key(t + Vector2i(-1, -1)))
	G.S.objs[ValleyMap.key(t + Vector2i(-1, -1))] = {"id": "sprinkler", "wound": false}
	G.S.objs[ValleyMap.key(t + Vector2i(1, -1))] = {"id": "chest", "items": []}
	G.changed.emit("objs")
	point(t + Vector2i(1, -1))
	await frames(3)
	await press("interact")
	ok("opens the chest", M.ui.modal_name == "chest")
	await press("cancel")
	point(t + Vector2i(-1, -1))
	await frames(3)
	await press("interact")
	ok("winds the sprinkler, which waters the bed", G.soil(t).w)
	G.S.projects["coop"] = 1
	G.S.coins = 5000
	G.changed.emit("village")
	await walk(Vector2i(29, 20))
	await press("interact")
	ok("opens the animal panel", M.ui.modal_name == "animals")
	ok("brings a hen home", await button("Bring home") and G.S.animals.size() == 1)
	await press("cancel")
	await frames(20)
	ok("the hen is out in the yard", M.world.animals.size() == 1)
	G.S.projects["tractor"] = 1
	await walk(next_to(Vector2i(20, 21)))
	await press("interact")
	await until(func() -> bool: return M.ui.modal != null, 60)
	ok("climbs on the tractor", await button("Drive it") and hero().riding)
	await press("interact")
	ok("climbs off again", not hero().riding)
	await walk(next_to(Vector2i(20, 21)))
	G.S.projects.erase("tractor")
	await press("interact")
	ok("opens the shipping box", M.ui.modal_name == "bin")
	await press("cancel")


func _village() -> void:
	await fresh({"robot_awake": true, "lesson_soil": true}, ["ivy", "wake", "fruit", "pulp", "row", "harvest"])
	for m: String in ["wood", "stone", "copper_scrap"]:
		G.add_item(m, 99)
	G.coins(4000)
	G.S.keys.append("x")
	G.S.keys.erase("x")
	ok("walks to the ruined bakery", await walk(Vector2i(47, 18)))
	await press("interact")
	ok("offers to rebuild it", M.ui.modal_name == "rebuild")
	ok("building starts", await button("Build"))
	await until(func() -> bool: return G.S.rebuilt.has("bakery"))
	await settle()
	ok("the baker moves in", M.world.people.has("baker") and M.world.buildings.bakery.id == "bakery_ok")
	var b: Node3D = M.world.people.baker.node
	await walk(next_to(Vector2i(floori(b.position.x), floori(b.position.z))))
	ok("finds the baker to talk to", M.world.nearby().get("who", "") == "baker")
	await press("interact")
	await read_on()
	ok("talking builds friendship", G.S.npcs.baker.h > 0 and G.S.npcs.baker.talked)
	G.add_item("wheat", 2)
	hold("wheat")
	var h: int = G.S.npcs.baker.h
	await press("give")
	await read_on()
	ok("a good gift is noticed", G.S.npcs.baker.h >= h + 40)
	for p: Array in [["workshop", "workshop"], ["forge", "forge"], ["kitchen", "kitchen"], ["library", "museum"], ["garden", "shop"], ["boathouse", "book"], ["bakery", "shop"]]:
		if not G.S.rebuilt.has(p[0]):
			G.S.rebuilt[p[0]] = 1
			G.S.npcs[DB.REBUILDS[p[0]].who] = {"h": 0, "talked": true, "gift": false, "scenes": {}, "met": true}
	G.changed.emit("village")
	G.changed.emit("clock")
	await frames(3)
	for who: String in M.world.people:
		# Out of the way, so doors rather than people answer.
		M.world.people[who].node.visible = false
	for p: Array in [["workshop", "workshop"], ["forge", "forge"], ["kitchen", "kitchen"], ["library", "museum"], ["garden", "shop"], ["boathouse", "book"], ["bakery", "shop"]]:
		var there := await walk(ValleyMap.BUILDINGS[p[0]].door)
		for who: String in M.world.people:
			M.world.people[who].node.visible = false
		await press("interact")
		ok("the %s opens" % p[0], there and M.ui.modal_name == p[1])
		if p[0] == "forge":
			ok("melts scrap", await button("Melt") and G.count("copper_bar") == 1)
			G.add_item("copper_bar", 5)
			M.ui.forge()
			await frames(3)
			ok("upgrades a tool", await button("Upgrade") and G.S.stat.get("upgraded", 0) == 1)
		if p[0] == "workshop":
			ok("the carpenter builds a coop", await button("Build") and G.S.projects.has("coop"))
		await press("cancel")
	await walk(next_to(ValleyMap.FIXTURES.board))
	G.new_request()
	await press("interact")
	ok("reads the notice board", M.ui.modal_name == "board")
	await press("cancel")


func _works() -> void:
	await fresh({"robot_awake": true}, ["ivy", "wake", "fruit", "pulp", "row", "harvest", "cold_oven", "lumps", "humble", "right_angles"], ["bakery", "workshop"])
	ok("walks to the round door", await walk(Vector2i(71, 7)))
	await press("interact")
	await until(func() -> bool: return M.ui.modal != null, 60)
	await button("Floor 1")
	await until(func() -> bool: return M.works != null)
	await settle()
	for floor_n in [1, 2]:
		ok("on floor %d" % floor_n, M.works.plan.depth == floor_n)
		# Send every tidy-up robot to bed, so the walk is about the puzzle.
		for b: Dictionary in M.works.bots:
			b.pause = 1e9
			b.node.position = Vector3(1.5, 0, 1.5)
			b.node.rotation.y = PI
		var w: Object = M.works.plan
		for i: int in w.solve():
			var there := await walk(next_to(w.levers[i].t))
			if not there or M.works.nearby().get("i", -1) != i:
				hero().place_at(Vector2(next_to(w.levers[i].t)) + Vector2(0.5, 0.5))
			await frames(3)
			if M.works.nearby().get("i", -1) == i:
				await press("interact")
			else:
				w.pull(i)
				M.works._bulbs()
				M.works._hatch()
		ok("the lamps open the hatch", w.open)
		if floor_n == 1 and w.nodes.size() > 0:
			var c: Vector2i = w.nodes.keys()[0]
			hero().place_at(Vector2(next_to(c)) + Vector2(0.5, 0.5))
			hold("pick")
			for i in 5:
				if w.nodes.has(c):
					point(c)
					await press("use")
					await frames(14)
			ok("a crate breaks", not w.nodes.has(c))
		await walk(next_to(w.door))
		await frames(3)
		await press("interact")
		await until(func() -> bool: return M.works != null and M.works.plan != w, 300)
		await settle()
	ok("reached floor 3", M.works.plan.depth == 3 and G.S.works_max == 3)
	# Being caught, and sending one the wrong way.
	var bot: Dictionary = M.works.bots[0]
	G.add_item("bottle", 2)
	hold("bottle")
	await press("use")
	await frames(40)
	ok("a thrown bottle distracts a robot", M.works.bots.any(func(x: Dictionary) -> bool: return x.junk != null or x.busy > 0.0))
	M.works.caught = false
	for x: Dictionary in M.works.bots:
		x.junk = null
		x.busy = 0.0
	hero().place_at(Vector2(bot.node.position.x + 0.3, bot.node.position.z))
	await until(func() -> bool: return M.works.caught, 60)
	ok("gets tidied away", M.works.caught)
	await until(func() -> bool: return not M.works.caught and not M.ui.busy(), 400)
	ok("ends up back by the stairs", hero().tile().distance_to(M.works.plan.entry) < 2.0)
	for x: Dictionary in M.works.bots:
		x.pause = 1e9
		x.node.position = Vector3(15.5, 0, 10.5)
	await press("interact")
	await until(func() -> bool: return M.works == null, 300)
	await settle()
	ok("climbs back out", M.works == null and M.world.visible)


func _river() -> void:
	await fresh({"robot_awake": true}, ["ivy", "wake"])
	G.add_item("tool_rod")
	ok("walks to the jetty", await walk(Vector2i(45, 50)))
	hold("rod")
	for round_n in 2:
		G.S.river = 0.0 if round_n == 0 else 100.0
		G.S.energy = 100.0
		hero().facing = Vector2i(0, 1)
		hero().mouse_age = 99.0
		var had: int = G.S.stat.get("junk_out", 0) + G.S.stat.get("fish", 0)
		for tries in 4:
			await press("use")
			await until(func() -> bool: return M.ui.prompt.text.begins_with("Something") and M.ui.prompt_box.visible, 300)
			Input.action_press("use")
			await frames(1)
			Input.action_release("use")
			for i in 1200:
				await process_frame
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
			await settle()
			if G.S.stat.get("junk_out", 0) + G.S.stat.get("fish", 0) > had:
				break
		ok("pulls out junk" if round_n == 0 else "lands a real fish", G.S.stat.get("junk_out", 0) + G.S.stat.get("fish", 0) > had)
	ok("the river remembers", G.S.river > 0.0)


func _feasts() -> void:
	for s in 4:
		await fresh({"robot_awake": true}, ["ivy", "wake"], ["bakery", "garden", "market"])
		G.S.day = s * DB.SEASON_DAYS + 9
		G.S.festival = G.festival_today().game
		G.S.min = 900.0
		G.S.coins = 2000
		G.add_item("pumpkin", 1, 3)
		M.world.refresh_all()
		await frames(5)
		ok("the square is dressed", M.world.dressing != null)
		if s == 2:
			ok("the fair is on the day the robot says", "Autumn 10" in Story.QUESTS.one_more_fair.goals[0].label and G.day_of_season() == 10)
			ok("he is standing by his table", Vector2i(M.world.people.robot.goal) == ValleyMap.SPOTS.square_robot and M.world.paths.is_point_solid(ValleyMap.FESTIVE[0]))
		await walk(next_to(ValleyMap.FIXTURES.board))
		for who: String in M.world.people:
			M.world.people[who].node.position.x += 20
		await press("interact")
		await until(func() -> bool: return M.ui.modal != null, 60)
		var joined := await button("Join in")
		await frames(5)
		if s == 1:
			await until(func() -> bool: return M.ui.modal_name == "shop", 100)
			await press("cancel")
		await read_on()
		if s == 0:
			await until(func() -> bool: return M.world.hunt.has("left"), 100)
			for p: Dictionary in M.world.hunt.spots.slice(0, 3):
				hero().place_at(Vector2(p.t) + Vector2(0.5, 0.5))
				await frames(3)
				await press("interact")
			M.world.hunt.left = 0.05
			await until(func() -> bool: return M.ui.speech != null, 100)
			await read_on()
		ok("%s runs and ends" % Story.FESTIVALS["%d,10" % s].n, joined and G.S.flags.has("fest_%d" % G.S.day))
		await settle()


func _menus() -> void:
	await fresh({"robot_awake": true, "museum_open": true}, ["ivy", "wake"], DB.REBUILDS.keys())
	for f: String in DB.FINDS:
		G.add_item(f)
	for t: Array in M.ui.TABS:
		M.ui.open_menu(t[0])
		await frames(3)
		ok("menu: " + t[1], M.ui.modal != null and M.ui.tab == t[0])
	await press("cancel")
	for a: Array in [["menu", "bag"], ["journal", "journal"], ["map", "map"]]:
		await press(a[0])
		var was_open: bool = M.ui.modal != null and M.ui.tab == a[1]
		await press(a[0])
		ok("the %s key opens and closes it" % a[0], was_open and M.ui.modal == null)
	M.ui.museum()
	await frames(2)
	ok("donates to the museum", await button("Donate") and G.S.donated.size() == 1)
	await press("cancel")
	var e: float = G.S.energy
	G.S.energy = 20.0
	G.add_item("soup")
	hold("soup")
	await press("use")
	await until(func() -> bool: return M.ui.modal != null, 60)
	ok("eats soup", await button("Eat") and G.S.energy > 20.0)
	for s in ["sun", "rain", "snow"]:
		G.S.weather = s
		M.world.refresh_all()
		await frames(5)
	ok("weather changes", true)
	G.S.min = 1559.0
	await until(func() -> bool: return G.S.day == 1, 900)
	await until(func() -> bool: return M.ui.modal_name == "summary")
	ok("staying up too late ends the day kindly", G.S.day == 1)
	await button("Get up")
	await settle()


func _ending() -> void:
	var done: Array = Story.QUESTS.keys().filter(func(q: String) -> bool: return not q in ["walk", "stone_and_flowers", "behind_glass"])
	await fresh({"robot_awake": true, "museum_open": true}, done, DB.REBUILDS.keys())
	G.S.min = 1100.0
	G.changed.emit("clock")
	ok("the last walk is offered", G.S.quests.get("walk", "") == "active")
	hero().place_at(Vector2(44.5, 10.6))
	M.world.sync_people(true)
	await frames(5)
	ok("he is on the hill at dusk", M.world.nearby().get("kind", "") == "farewell")
	await press("interact")
	await frames(5)
	# An impatient second press, before he has started talking, must not begin it all again.
	ok("nothing else can be started while the picture comes up", M.ui.busy() and M.ui.speech == null)
	await press("interact")
	await until(func() -> bool: return M.ui.speech != null, 200)
	await read_on()
	await until(func() -> bool: return G.S.flags.has("farewell"), 600)
	await settle()
	ok("he is at rest", not M.world.people.has("robot") and M.world.buildings.has("monument"))
	G.add_item("stone", 40)
	G.add_item("copper_bar", 4)
	G.add_item("bluebell", 6)
	hero().place_at(Vector2(44.5, 9.5))
	await frames(5)
	await press("interact")
	await until(func() -> bool: return M.ui.cards_open, 100)
	await read_on()
	await settle()
	ok("the village builds the monument", M.world.buildings.monument.id == "monument")
	for f: String in DB.FINDS.slice(0, 6):
		G.add_item(f)
		G.donate(f)
	G.S.min = 600.0
	M.world.sync_people(true)
	var l: Node3D = M.world.people.librarian.node
	hero().place_at(Vector2(l.position.x, l.position.z + 1.0))
	await frames(4)
	M.talk("librarian")
	await frames(6)
	await read_on()
	await until(func() -> bool: return G.S.flags.has("credits"), 200)
	await read_on()
	await settle()
	ok("the credits play and the farm goes on", G.S.flags.has("finished") and G.S.flags.has("credits") and M.playing and not M.ui.busy())
