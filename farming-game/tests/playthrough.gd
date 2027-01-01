extends SceneTree
## Plays the whole story by the real rules and reports how long it took.
## godot --headless --path . --script tests/playthrough.gd -- --seed=1
## Every action costs the energy the game charges, plus a fair guess at the minutes a person would need.

var G: Node
var log_lines := []
var slot := 900
var last_min := 0
var income := {}
var last_energy := 0


func _initialize() -> void:
	await process_frame
	G = root.get_node("Game")
	var sd := 1
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--seed="):
			sd = int(a.trim_prefix("--seed="))
	slot = 900 + sd
	G.new_game(slot, "Tester", "Test Farm", sd)
	G.coins(0)
	G.quest_event.connect(func(id: String, kind: String) -> void:
		if kind == "done":
			log_lines.append("day %3d  %s" % [G.S.day + 1, Story.QUESTS[id].t]))
	while G.S.day < 170 and not G.S.flags.has("finished"):
		play_day()
		last_min = int(G.S.min)
		last_energy = int(G.S.energy)
		var report: Dictionary = G.end_day()
		for x: Array in report.sold:
			income[x[0]] = income.get(x[0], 0) + x[2]
		if "--days" in OS.get_cmdline_user_args():
			var crops := {}
			for x: Dictionary in G.S.soil.values():
				crops[x.c] = crops.get(x.c, 0) + 1
			print("day %d min %d energy %d coins %d farm lvl %d soil %s objs %s seeds %s" % [G.S.day, last_min, last_energy, G.S.coins, G.level("farming"), crops, G.S.objs.values().map(func(o: Dictionary) -> String: return "%s:%s" % [o.id, o.get("in", "")]), G.S.bag.filter(func(b: Variant) -> bool: return b != null and DB.item(b.id).k in ["seed", "crop"]).map(func(b: Dictionary) -> String: return "%s %d" % [b.id, b.n])])
		roundtrip()
	for l: String in log_lines:
		print(l)
	var S: Dictionary = G.S
	print("seed %d: %s on day %d (year %d). coins %d, earned %d, lost varieties %d, river %d, floor %d, friends %s" % [sd, "FINISHED" if S.flags.has("finished") else "STUCK", S.day, G.year(), S.coins, S.earned, S.varieties.size(), int(S.river), S.works_max, S.npcs.keys().map(func(n: String) -> String: return "%s %d" % [n, G.hearts(n)])])
	var top := income.keys()
	top.sort_custom(func(a: String, b: String) -> bool: return income[a] > income[b])
	if "--income" in OS.get_cmdline_user_args():
		print("income: ", top.slice(0, 14).map(func(i: String) -> String: return "%s %d" % [i, income[i]]))
	if not S.flags.has("finished"):
		print("active: ", G.active_quests(), " bag: ", S.bag.filter(func(b: Variant) -> bool: return b != null).map(func(b: Dictionary) -> String: return "%s %d" % [b.id, b.n]))
	G.delete_save(slot)
	quit(0 if S.flags.has("finished") else 1)


## Saving and loading must give back exactly the same state.
func roundtrip() -> void:
	if G.S.day % 10 != 0:
		return
	var before := JSON.stringify(G.S)
	assert(G.load_game(slot), "load failed")
	G.rng.seed = slot * 1000 + G.S.day
	assert(JSON.stringify(G.S) == before, "save changed the state")


func t(minutes: float) -> bool:
	G.S.min += minutes
	return G.S.min < 1380


func tiles(kind: String) -> Array:
	var out := []
	for k: String in G.S.nodes:
		if G.S.nodes[k].t == kind:
			out.append(ValleyMap.unkey(k))
	return out


func snack(floor_level := 25.0) -> void:
	for i in G.S.bag.size():
		if G.S.energy > floor_level:
			return
		var s: Variant = G.S.bag[i]
		if s != null and DB.item(s.id).k in ["food", "forage", "fish", "crop"] and DB.item(s.id).get("e", 0) > 0 and not (DB.CROPS.has(s.id) and s.n < 4):
			while G.S.energy < floor_level + 20 and G.S.bag[i] != null and G.S.bag[i].n > 2:
				G.eat(i)


func chop(kind: String, tool: String, n: int) -> void:
	for x: Vector2i in tiles(kind).slice(0, n):
		if G.S.energy < 18 or G.S.min > 1260:
			return
		while not G.node_at(x).is_empty() and G.S.energy > 4:
			G.use_tool(tool, x)
			t(1.2)
		t(9)


func play_day() -> void:
	var S: Dictionary = G.S
	make_room()
	G.collect_spill()
	make_room()
	talk_all()
	farm()
	story()
	gather()
	if S.quests.has("under_hill"):
		ruins()
	fish()
	gifts()
	talk_all()
	sell()
	if S.quests.get("walk", "") == "active":
		S.min = maxf(S.min, 1090)
		if G.spot_of("robot") == ValleyMap.HILL_SPOT:
			G.flag("farewell")
	G.build_monument()


func talk_all() -> void:
	if G.S.flags.has("found_robot") and not G.S.flags.has("farewell") and (not G.S.flags.has("robot_awake") or G.has_news("robot")):
		G.talk("robot")
		t(5)
	for who: String in G.S.npcs:
		if not G.S.npcs[who].talked or G.has_news(who):
			G.talk(who)
			t(18)


func wants() -> Array:
	## Which crops to grow now: the ones for the story first, then whatever pays.
	var s: int = G.season()
	var out := []
	for c: String in DB.lost():
		if s in DB.CROPS[c].seasons and not c in G.S.varieties:
			out.append(c)
	var best := DB.CROPS.keys().filter(func(c: String) -> bool: return s in DB.CROPS[c].seasons and not c in out and (DB.CROPS[c].buy > 0 or c in G.S.varieties))
	best.sort_custom(func(a: String, b: String) -> bool: return DB.ITEMS[a].p / float(DB.CROPS[a].days) > DB.ITEMS[b].p / float(DB.CROPS[b].days))
	out.append_array(best)
	return out


func farm() -> void:
	var S: Dictionary = G.S
	for k: String in S.soil.keys():
		var x := ValleyMap.unkey(k)
		if G.ripe(x):
			G.harvest(x)
			t(1)
		if G.soil(x).get("dead", false):
			G.use_tool("sickle", x)
	if not S.flags.has("robot_awake"):
		return
	for o: String in S.objs:
		if S.objs[o].id == "sprinkler":
			G.use_object(ValleyMap.unkey(o))
			t(2)
		elif S.objs[o].id == "composter" and G.total("fibre") > 25:
			G.use_object(ValleyMap.unkey(o))
	# Cross whatever pairs the robot hinted at.
	if S.quests.has("odd_one"):
		for key: String in DB.CROSSES:
			var p := key.split("+")
			var made: String = DB.CROSSES[key]
			if not made in S.varieties and G.count(DB.seed_of(made)) == 0 and not growing(made) and days_left() >= 0:
				for q in p:
					if G.count(q) == 0 and DB.CROPS[q].buy > 0 and G.season() in DB.CROPS[q].seasons:
						G.buy(q, DB.CROPS[q].buy)
				if G.count(p[0]) > 0 and G.count(p[1]) > 0:
					G.cross(p[0], p[1])
					t(8)
	# Seeds.
	var plots: int = clampi(8 + S.day, 8, 34)
	var planted: int = S.soil.values().filter(func(s: Dictionary) -> bool: return s.c != "").size()
	for c: String in wants():
		# Lost varieties always get a bed, even when the rest of the field is full.
		var cap := plots + (14 if DB.CROPS[c].get("lost", false) and not c in S.varieties else 0)
		if planted >= cap:
			continue
		var left: int = DB.SEASON_DAYS - G.day_of_season()
		var nxt: int = (G.season() + 1) % 4
		if DB.CROPS[c].days > left and not nxt in DB.CROPS[c].seasons:
			continue
		var sid := DB.seed_of(c)
		if G.count(sid) == 0 and G.count(c) > 0 and (DB.CROPS[c].buy > 0 or G.count(c) > 1):
			G.extract(c)
		if G.count(sid) == 0 and DB.CROPS[c].buy > 0 and S.coins > DB.CROPS[c].buy * 2 and S.quests.has("fruit"):
			if G.buy(c, DB.CROPS[c].buy, 1):
				G.extract(c)
				t(4)
		while G.count(sid) > 0 and planted < cap and S.energy > 12:
			var spot := plot()
			if spot.x < 0:
				break
			if G.soil(spot).is_empty():
				G.use_tool("hoe", spot)
				t(1.5)
			if G.soil(spot).is_empty():
				break
			if G.count("compost") > 4:
				G.spread_compost(spot)
			if not G.plant(spot, sid):
				break
			planted += 1
			t(1)
	# Water.
	for k: String in S.soil.keys():
		var x := ValleyMap.unkey(k)
		if G.soil(x).get("c", "") != "" and not G.soil(x).w and S.energy > 3:
			if S.water <= 0:
				G.use_tool("can", ValleyMap.FIXTURES.well)
				t(6)
			G.use_tool("can", x)
			t(1.3)


func growing(c: String) -> bool:
	return G.S.soil.values().any(func(s: Dictionary) -> bool: return s.c == c)


func days_left() -> int:
	return DB.SEASON_DAYS - G.day_of_season()


func plot() -> Vector2i:
	for k: String in G.S.soil:
		if G.S.soil[k].c == "" and not G.S.soil[k].get("dead", false):
			return ValleyMap.unkey(k)
	for z in range(24, 40):
		for x in range(8, 30):
			if G.can_till(Vector2i(x, z)) and x % 4 != 0:
				return Vector2i(x, z)
	return Vector2i(-1, -1)


func need_for(id: String) -> int:
	var n := 0
	for r: String in DB.REBUILDS:
		if G.can_rebuild(r):
			n += DB.REBUILDS[r].need.get(id, 0)
	return n


func story() -> void:
	var S: Dictionary = G.S
	make_room()
	if S.quests.get("ivy", "") == "active":
		for x: Vector2i in ValleyMap.IVY:
			G.use_tool("sickle", x)
		t(20)
	if S.quests.get("wake", "") == "active":
		G.flag("found_robot")
		talk_all()
	if S.quests.get("fruit", "") == "active":
		G.buy("tomato", 20, 3)
		t(70)
	if S.quests.get("pulp", "") == "active":
		G.extract("tomato")
		G.extract("tomato")
		t(40)
		farm()
		talk_all()
	if S.quests.get("lumps", "") == "active" or S.quests.has("lumps"):
		for x: Vector2i in tiles("lump").slice(0, 4):
			if S.energy > 10:
				G.use_tool("hoe", x)
				t(12)
	if S.quests.get("humble", "") == "active":
		G.craft(DB.CRAFT.filter(func(r: Dictionary) -> bool: return r.id == "sprinkler")[0])
	for r: String in DB.REBUILDS:
		if G.can_rebuild(r):
			if r == "garden":
				if G.count("compost") < 4 and S.flags.has("lesson_soil") and G.count("composter") == 0 and not S.objs.values().any(func(o: Dictionary) -> bool: return o.id == "composter"):
					G.craft(DB.CRAFT.filter(func(c: Dictionary) -> bool: return c.id == "composter")[0])
				if G.count("composter") > 0:
					G.place(free_spot("composter"), "composter")
			if r == "market" and G.count("jam") < 2:
				jam()
			for m: String in ["steel", "gold"]:
				while G.total(m + "_bar") < DB.REBUILDS[r].need.get(m + "_bar", 0) and S.rebuilt.has("forge") and G.smelt(m):
					pass
			if G.rebuild(r):
				t(30)
				talk_all()
	if S.quests.get("better_edge", "") == "active":
		while G.total("copper_bar") < 3 and G.smelt("copper"):
			pass
		for tool in ["pick", "can", "hoe"]:
			if G.upgrade(tool):
				break
	if S.quests.get("stone_and_flowers", "") == "active":
		while G.total("copper_bar") < 4 and G.smelt("copper"):
			pass
	if S.rebuilt.has("forge") and S.coins > 900:
		for m in ["copper", "steel"]:
			if G.total(m + "_scrap") > 12:
				G.smelt(m)
		for tool in ["pick", "can", "hoe"]:
			G.upgrade(tool)
	if S.flags.has("museum_open"):
		for f: String in DB.FINDS:
			G.donate(f)
	if not S.board.is_empty():
		G.fulfil_request()


func free_spot(id: String) -> Vector2i:
	for z in range(23, 41):
		for x in [31, 30, 32, 8, 12, 16, 20, 24, 28]:
			if G.can_place(Vector2i(x, z), id):
				return Vector2i(x, z)
	return Vector2i(-1, -1)


func jam() -> void:
	if not G.S.objs.values().any(func(o: Dictionary) -> bool: return o.id == "jam_pot"):
		if G.count("jam_pot") == 0:
			G.craft(DB.CRAFT.filter(func(c: Dictionary) -> bool: return c.id == "jam_pot")[0])
		G.place(free_spot("jam_pot"), "jam_pot")
	for k: String in G.S.objs:
		if G.S.objs[k].id == "jam_pot":
			if G.S.objs[k].in == "":
				for i in G.S.bag.size():
					if G.S.bag[i] != null and DB.item(G.S.bag[i].id).k in ["crop", "forage"] and not wanted_flower(G.S.bag[i].id):
						G.S.sel = i
						break
			G.use_object(ValleyMap.unkey(k))
	G.S.sel = 0


func gather() -> void:
	for x: Vector2i in tiles("forage").slice(0, 6):
		G.forage(x)
		t(15)
	snack()
	if G.total("wood") < 50 + need_for("wood"):
		chop("tree", "axe", 4)
	if G.total("stone") < 40 + need_for("stone"):
		chop("rock", "pick", 4)
	chop("scrap", "pick", 2)
	if G.total("fibre") < 400:
		chop("weed", "sickle", 8)


func ruins() -> void:
	var S: Dictionary = G.S
	var depth: int = maxi(1, int(S.works_max / 5.0) * 5)
	depth = mini(depth, G.works_limit() - 4)
	t(60)
	while S.min < 1260 and S.energy > 30 and depth <= G.works_limit():
		S.works_max = maxi(S.works_max, depth)
		G.check_quests()
		var f := Works.new(depth, G.rng.randi())
		var answer := f.solve()
		assert(answer.size() > 0, "floor %d has no answer" % depth)
		if f.special.x > 0 and not S.flags.has("works_%d" % depth):
			f.open_special(G)
		for x: Vector2i in f.nodes.keys().slice(0, 5):
			while f.nodes.has(x) and G.spend(3.2, "salvage"):
				f.hit(x, G)
				t(1.2)
			t(4)
		for i: int in answer:
			f.pull(i)
			t(8)
		assert(f.open, "pulling the answer did not open floor %d" % depth)
		t(55)
		snack()
		depth += 1


func fish() -> void:
	if not G.S.tools.has("rod"):
		return
	var casts := 9 if G.S.river < 60 else 5
	for i in casts:
		if G.S.min > 1230 or not G.spend(3.0, "fishing"):
			return
		var c: Dictionary = G.roll_catch()
		if c.junk or G.rng.randf() > c.hard * 0.06:
			G.land(c)
		t(11)


func gifts() -> void:
	for who: String in G.S.npcs:
		if G.S.npcs[who].gift or G.hearts(who) >= 5:
			continue
		var p: Dictionary = Story.PEOPLE[who]
		for i in G.S.bag.size():
			var s: Variant = G.S.bag[i]
			if s != null and (s.id in p.love or s.id in p.like) and s.n > (3 if DB.CROPS.has(s.id) else 0) and not s.id.ends_with("_bar") and s.id != "jam":
				G.S.sel = i
				G.gift(who)
				t(4)
				break
	G.S.sel = 0


## Nobody sells the flowers they have been asked to bring up the hill.
func wanted_flower(id: String) -> bool:
	return id in DB.FLOWERS and G.S.quests.get("stone_and_flowers", "") == "active"


func make_room(want := 5) -> void:
	## What a tidy player does: keep a few pockets free by selling the least useful things.
	var order := ["junk", "fish", "forage", "seed", "animal", "crop", "material", "part", "find", "place", "food"]
	for kind: String in order:
		for i in range(G.S.bag.size() - 1, -1, -1):
			if G.S.bag.count(null) >= want:
				return
			var s: Variant = G.S.bag[i]
			if s == null or DB.item(s.id).k != kind or s.id in ["jam", "sprinkler", "jam_pot", "composter", "chest", "compost"]:
				continue
			if kind in ["material", "part"] and G.count(s.id) == s.n and s.n < 90:
				continue
			if kind == "crop" and G.S.quests.get("bread", "") == "active":
				continue
			if wanted_flower(s.id):
				continue
			if kind == "seed" and not DB.crop_of(s.id) in G.S.varieties and DB.CROPS[DB.crop_of(s.id)].get("lost", false):
				continue
			G.ship(i, s.n)


func stash() -> void:
	## Put a chest down once there is wood for it, and keep materials there.
	var S: Dictionary = G.S
	var chests: Array = S.objs.values().filter(func(o: Dictionary) -> bool: return o.id == "chest")
	if chests.size() < 2 and S.rebuilt.has("bakery"):
		G.craft(DB.CRAFT.filter(func(r: Dictionary) -> bool: return r.id == "chest")[0])
		if G.count("chest") > 0:
			G.place(free_spot("chest"), "chest")
	for c: Dictionary in chests:
		for i in range(3, S.bag.size()):
			if S.bag[i] != null and DB.item(S.bag[i].id).k in ["material", "part", "find"] and not S.bag[i].id in ["compost", "hay"]:
				G.chest_put(c, i)
	if not S.projects.has("bag") and S.rebuilt.has("workshop"):
		G.build_project("bag")


func sell() -> void:
	stash()
	var keep := {"compost": 8, "jam": 2, "gear": 4, "glass": 8, "spring": 3, "timer": 2, "battery": 3, "wire": 3, "fan": 2}
	var hold := 6 if G.S.quests.get("bread", "") == "active" else 3
	for i in G.S.bag.size():
		var s: Variant = G.S.bag[i]
		if s == null:
			continue
		var k: String = DB.item(s.id).k
		if k in ["crop"]:
			G.ship(i, clampi(G.count(s.id) - hold, 0, s.n))
		elif k == "junk":
			G.ship(i, s.n)
		elif k in ["fish", "food"] and s.id != "jam":
			G.ship(i, maxi(0, s.n - 1))
		elif k == "forage" and not wanted_flower(s.id):
			G.ship(i, clampi(G.count(s.id) - 4, 0, s.n))
		elif k == "part" or s.id in keep:
			G.ship(i, maxi(0, s.n - keep.get(s.id, 1)))
		elif k == "seed" and not G.season() in DB.CROPS[DB.crop_of(s.id)].seasons and DB.CROPS[DB.crop_of(s.id)].buy > 0:
			G.ship(i, s.n)
		elif k == "seed":
			G.ship(i, maxi(0, s.n - 8))
		elif k == "animal" or s.id in ["moon_sorbet", "beehive", "cold_frame"]:
			G.ship(i, maxi(0, s.n - 1))
		elif k == "find" and (s.id in G.S.donated or s.n > 1):
			G.ship(i, s.n)
