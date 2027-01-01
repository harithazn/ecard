extends Node
## All game rules and all saved state. Nothing here draws anything, so the whole game can be tested without a window.
## Everything worth saving lives in the dictionary S.

signal toast(text: String, icon: String)
signal changed(what: String)
signal quest_event(id: String, kind: String)
signal level_up(skill: String, level: int)
signal day_ended(report: Dictionary)

const SAVE_VERSION := 1
const MINUTES_PER_SECOND := 1.35
const TIER_ENERGY := 3.0

var S := {}
var rng := RandomNumberGenerator.new()
var slot := 1
var paused := true
var last_report := {}


# New game, saving, loading ----------------------------------------------------

func new_game(save_slot: int, player_name: String, farm_name: String, rng_seed := -1) -> void:
	slot = save_slot
	if rng_seed >= 0:
		rng.seed = rng_seed
	else:
		rng.randomize()
	S = {
		"v": SAVE_VERSION, "name": player_name, "farm": farm_name, "day": 0, "min": float(DB.DAY_START), "coins": 0, "energy": float(DB.ENERGY_BASE),
		"bag": [], "bag_size": 24, "keys": [], "sel": 0, "tools": {}, "water": 30, "soil": {}, "nodes": {}, "objs": {}, "stat": {}, "flags": {}, "had": {},
		"quests": {}, "briefed": {}, "rebuilt": {}, "projects": {}, "npcs": {}, "river": 0.0, "works_max": 0, "varieties": [], "caught": {}, "donated": [],
		"crossed": [], "xp": {}, "animals": [], "weather": "sun", "tomorrow": "sun", "shipped": [], "earned": 0, "board": {}, "festival": "",
		"pos": [ValleyMap.PLAYER_START.x + 0.5, ValleyMap.PLAYER_START.y + 0.5], "played": 0.0, "touched": {}, "spill": [], "follow": "",
	}
	for s: String in DB.SKILLS:
		S.xp[s] = 0
	S.bag.resize(S.bag_size)
	_scatter_first_day()
	add_item("sickle")
	add_item("axe")
	add_item("pick")
	add_item("photo")
	S.tools = {"sickle": 0, "axe": 0, "pick": 0}
	start_ready_quests()


func save_path(n: int) -> String:
	return "user://farm_%d.json" % n


func save_game() -> bool:
	S.erase("_")
	var f := FileAccess.open(save_path(slot) + ".new", FileAccess.WRITE)
	if f == null:
		toast.emit("Could not write the save file", "")
		return false
	f.store_string(JSON.stringify(S))
	f.close()
	# Write beside the old save, then swap, so a crash never leaves half a file.
	var d := DirAccess.open("user://")
	if d.file_exists(save_path(slot)):
		d.remove(save_path(slot))
	return d.rename(save_path(slot) + ".new", save_path(slot)) == OK


func peek_save(n: int) -> Dictionary:
	if not FileAccess.file_exists(save_path(n)):
		return {}
	var d: Variant = JSON.parse_string(FileAccess.get_file_as_string(save_path(n)))
	return d if d is Dictionary and d.has("v") else {"broken": true}


func load_game(n: int) -> bool:
	var d := peek_save(n)
	if d.is_empty() or d.has("broken"):
		return false
	slot = n
	S = _whole_numbers(d)
	S.min = float(S.min)
	S.energy = float(S.energy)
	S.river = float(S.river)
	S.played = float(S.played)
	S.pos = [float(S.pos[0]), float(S.pos[1])]
	rng.randomize()
	start_ready_quests()
	return true


func delete_save(n: int) -> void:
	if FileAccess.file_exists(save_path(n)):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(save_path(n)))


## JSON turns every number into a float. Turn the whole ones back.
func _whole_numbers(v: Variant) -> Variant:
	if v is float and v == floorf(v) and absf(v) < 1e9:
		return int(v)
	if v is Dictionary:
		for k: Variant in v:
			v[k] = _whole_numbers(v[k])
	elif v is Array:
		for i in v.size():
			v[i] = _whole_numbers(v[i])
	return v


# Calendar ---------------------------------------------------------------------

func season() -> int:
	return int(S.day / DB.SEASON_DAYS) % 4


func day_of_season() -> int:
	return S.day % DB.SEASON_DAYS + 1


func year() -> int:
	return int(S.day / (DB.SEASON_DAYS * 4)) + 1


func clock_text() -> String:
	var m := int(S.min / 10.0) * 10
	var h := int(m / 60.0) % 24
	return "%d:%02d %s" % [(h + 11) % 12 + 1, m % 60, "am" if h < 12 else "pm"]


func festival_today() -> Dictionary:
	return Story.FESTIVALS.get("%d,%d" % [season(), day_of_season()], {})


## Planting Day is all over the village, so it leaves the square clear.
func tables_out() -> bool:
	return festival_today().get("game", "hunt") != "hunt"


## The old robot stands by his table at the Harvest Fair.
func robot_at_fair() -> bool:
	return festival_today().get("game", "") == "fair" and S.min >= 780 and S.min < 1320 and S.flags.has("robot_awake") and not S.flags.has("farewell")


func is_dark() -> bool:
	return S.min >= 1140 or S.min < 340


func tick(delta: float) -> void:
	if paused or S.is_empty():
		return
	S.played += delta
	var before := int(S.min / 10.0)
	S.min += delta * MINUTES_PER_SECOND
	if int(S.min / 10.0) != before:
		changed.emit("clock")
	if S.min >= DB.DAY_END:
		S.min = float(DB.DAY_END)
		end_day(true)


# Bag --------------------------------------------------------------------------

func stack_limit(id: String) -> int:
	return 1 if DB.item(id).k in ["tool", "key"] else 99


func add_item(id: String, n := 1, q := 0) -> int:
	## Returns how many did not fit.
	if id.begins_with("tool_"):
		var t := id.trim_prefix("tool_")
		S.tools[t] = S.tools.get(t, 0)
		if count(t) > 0:
			return 0
		id = t
	if DB.item(id).k == "key":
		# Keepsakes never take up a pocket.
		if not id in S.keys:
			S.keys.append(id)
		S.had[id] = 1
		changed.emit("bag")
		check_quests()
		return 0
	var left := n
	for s: Variant in S.bag:
		if left <= 0:
			break
		if s != null and s.id == id and s.get("q", 0) == q and s.n < stack_limit(id):
			var take := mini(left, stack_limit(id) - s.n)
			s.n += take
			left -= take
	for i in S.bag.size():
		if left <= 0:
			break
		if S.bag[i] == null:
			var take := mini(left, stack_limit(id))
			S.bag[i] = {"id": id, "n": take, "q": q}
			left -= take
	var got := n - left
	if got > 0:
		S.had[id] = S.had.get(id, 0) + got
		changed.emit("bag")
		check_quests()
	return left


## Adds, and keeps anything that does not fit in a pile by the cottage door, so nothing is ever lost.
func give(id: String, n := 1, q := 0) -> void:
	var left := add_item(id, n, q)
	id = id.trim_prefix("tool_")
	if n - left > 0:
		toast.emit("%s%s" % [DB.name_of(id), " x%d" % (n - left) if n - left > 1 else ""], id)
	if left > 0:
		S.spill.append({"id": id, "n": left, "q": q})
		toast.emit("Bag full. %s will wait by your door" % DB.name_of(id), id)


## Picks up whatever is waiting by the door, as far as it fits.
func collect_spill() -> bool:
	var pile: Array = S.spill
	S.spill = []
	var got := false
	for s: Dictionary in pile:
		var left := add_item(s.id, s.n, s.q)
		got = got or left < s.n
		if left > 0:
			S.spill.append({"id": s.id, "n": left, "q": s.q})
	changed.emit("spill")
	return got


func count(id: String) -> int:
	var n := int(id in S.keys)
	for s: Variant in S.bag:
		if s != null and s.id == id:
			n += s.n
	return n


## Bag plus every chest on the farm. Crafting, building and cooking all draw on this.
func total(id: String) -> int:
	var n := count(id)
	for o: Dictionary in S.objs.values():
		if o.id == "chest":
			for s: Dictionary in o.items:
				if s.id == id:
					n += s.n
	return n


func take_any(id: String, n := 1) -> bool:
	if total(id) < n:
		return false
	var here := mini(n, count(id))
	if here > 0:
		take(id, here)
		n -= here
	for o: Dictionary in S.objs.values():
		if o.id == "chest":
			for s: Dictionary in o.items:
				if n > 0 and s.id == id:
					var t := mini(n, s.n)
					s.n -= t
					n -= t
			o.items = o.items.filter(func(s: Dictionary) -> bool: return s.n > 0)
	return true


const CHEST_SLOTS := 30


func chest_put(chest: Dictionary, i: int) -> void:
	var s: Variant = S.bag[i]
	if s == null or DB.item(s.id).k == "tool":
		return
	for c: Dictionary in chest.items:
		if c.id == s.id and c.q == s.q and stack_limit(s.id) > 1:
			c.n += s.n
			S.bag[i] = null
			changed.emit("bag")
			return
	if chest.items.size() < CHEST_SLOTS:
		chest.items.append(s)
		S.bag[i] = null
		changed.emit("bag")
	else:
		toast.emit("The chest is full", "chest")


func chest_take(chest: Dictionary, j: int) -> void:
	var c: Dictionary = chest.items[j]
	var left := add_item(c.id, c.n, c.q)
	if left > 0:
		c.n = left
	else:
		chest.items.remove_at(j)
	changed.emit("bag")


func count_kind(kind: String) -> int:
	var n := 0
	for s: Variant in S.bag:
		if s != null and DB.item(s.id).k == kind:
			n += s.n
	return n


func take(id: String, n := 1) -> bool:
	if count(id) < n:
		return false
	S.keys.erase(id)
	for i in range(S.bag.size() - 1, -1, -1):
		var s: Variant = S.bag[i]
		if n > 0 and s != null and s.id == id:
			var t := mini(n, s.n)
			s.n -= t
			n -= t
			if s.n <= 0:
				S.bag[i] = null
	changed.emit("bag")
	return true


func take_kind(kind: String, n: int) -> void:
	for i in S.bag.size():
		var s: Variant = S.bag[i]
		if n > 0 and s != null and DB.item(s.id).k == kind:
			var t := mini(n, s.n)
			s.n -= t
			n -= t
			if s.n <= 0:
				S.bag[i] = null
	changed.emit("bag")


func take_slot(i: int, n := 1) -> void:
	var s: Variant = S.bag[i]
	if s == null:
		return
	s.n -= n
	if s.n <= 0:
		S.bag[i] = null
	changed.emit("bag")


func swap_slots(a: int, b: int) -> void:
	var x: Variant = S.bag[a]
	var y: Variant = S.bag[b]
	if a != b and x != null and y != null and x.id == y.id and x.get("q", 0) == y.get("q", 0) and stack_limit(x.id) > 1:
		var t := mini(x.n, stack_limit(x.id) - y.n)
		y.n += t
		x.n -= t
		if x.n <= 0:
			S.bag[a] = null
	else:
		S.bag[a] = y
		S.bag[b] = x
	changed.emit("bag")


func sort_bag() -> void:
	## Leaves the hotbar alone and tidies the rest.
	var order := ["tool", "seed", "place", "crop", "forage", "animal", "fish", "food", "material", "part", "find", "junk", "key"]
	var rest: Array = S.bag.slice(10).filter(func(s: Variant) -> bool: return s != null)
	rest.sort_custom(func(a: Dictionary, b: Dictionary) -> bool:
		var ka := order.find(DB.item(a.id).k)
		var kb := order.find(DB.item(b.id).k)
		return ka < kb if ka != kb else (a.id < b.id if a.id != b.id else a.q > b.q))
	rest.resize(S.bag.size() - 10)
	for i in rest.size():
		S.bag[10 + i] = rest[i]
	changed.emit("bag")


func held() -> Dictionary:
	var s: Variant = S.bag[S.sel]
	return s if s != null else {}


func has_all(need: Dictionary) -> bool:
	for id: String in need:
		if id == "coins":
			if S.coins < need[id]:
				return false
		elif total(id) < need[id]:
			return false
	return true


func pay(need: Dictionary) -> bool:
	if not has_all(need):
		return false
	for id: String in need:
		if id == "coins":
			coins(-need[id])
		else:
			take_any(id, need[id])
	return true


func coins(n: int) -> void:
	S.coins = maxi(0, S.coins + n)
	if n > 0:
		S.earned += n
	changed.emit("coins")


func sell_price(id: String, q := 0) -> int:
	var it := DB.item(id)
	var p: float = it.p * DB.QUALITY_MULT[q]
	if it.k == "crop":
		p *= 1.0 + 0.02 * level("farming")
	elif it.k == "fish":
		p *= 1.0 + 0.03 * level("fishing")
	return maxi(1, int(round(p))) if it.p > 0 else 0


# Energy and skills ------------------------------------------------------------

func energy_max() -> int:
	return DB.ENERGY_BASE + 2 * level_total() + (20 if S.projects.has("home") else 0)


func spend(amount: float, skill := "") -> bool:
	if S.energy <= 0.0:
		toast.emit("Too tired. Eat something, or go to bed", "")
		return false
	S.energy = maxf(0.0, S.energy - maxf(0.8, amount - 0.18 * level(skill)))
	changed.emit("energy")
	return true


func eat(i: int) -> bool:
	var s: Variant = S.bag[i]
	if s == null or DB.item(s.id).get("e", 0) <= 0:
		return false
	if S.energy >= energy_max():
		toast.emit("You are not hungry", s.id)
		return false
	S.energy = minf(energy_max(), S.energy + DB.item(s.id).e * (1.0 + 0.15 * s.get("q", 0)))
	take_slot(i)
	bump("eaten")
	changed.emit("energy")
	return true


func xp(skill: String, n: int) -> void:
	var before := level(skill)
	S.xp[skill] += n
	if level(skill) > before:
		level_up.emit(skill, level(skill))
		changed.emit("skills")


func level(skill: String) -> int:
	if skill == "":
		return 0
	var l := 0
	for i in range(1, DB.SKILL_XP.size()):
		if S.xp.get(skill, 0) >= DB.SKILL_XP[i]:
			l = i
	return l


func level_total() -> int:
	var t := 0
	for s: String in DB.SKILLS:
		t += level(s)
	return t


func bump(stat: String, n := 1) -> void:
	S.stat[stat] = S.stat.get(stat, 0) + n
	check_quests()


func flag(f: String) -> void:
	if not S.flags.has(f):
		S.flags[f] = true
		changed.emit("flags")
		check_quests()


# Farming ----------------------------------------------------------------------

func soil(t: Vector2i) -> Dictionary:
	return S.soil.get(ValleyMap.key(t), {})


func node_at(t: Vector2i) -> Dictionary:
	return S.nodes.get(ValleyMap.key(t), {})


func obj_at(t: Vector2i) -> Dictionary:
	return S.objs.get(ValleyMap.key(t), {})


## Solid for walking: fixed things, trees and rocks, and placed objects.
func blocked(t: Vector2i) -> bool:
	if ValleyMap.solid(t, S.projects):
		return true
	if tables_out() and (t in ValleyMap.FESTIVE or t - Vector2i(1, 0) in ValleyMap.FESTIVE):
		return true
	var n := node_at(t)
	if n.get("t", "") in ["tree", "rock", "scrap", "ivy"]:
		return true
	var o := obj_at(t)
	if not o.is_empty() and o.id != "path":
		return true
	return soil(t).get("c", "") == "sour_apple" and soil(t).g >= 4


func can_till(t: Vector2i) -> bool:
	return ValleyMap.FARM.has_point(t) and not ValleyMap.on_path(t) and not ValleyMap.solid(t, S.projects) and node_at(t).is_empty() and obj_at(t).is_empty() and soil(t).is_empty()


## Tiles a tool covers from the tile in front, in the direction faced.
func reach(tool: String, t: Vector2i, dir: Vector2i) -> Array:
	var tier: int = S.tools.get(tool, 0)
	if not tool in ["hoe", "can", "sickle"] or tier == 0:
		return [t]
	var side := Vector2i(-dir.y, dir.x)
	var out := []
	var depth: int = [1, 3, 3, 5][tier]
	var half: int = [0, 0, 1, 1][tier]
	for d in depth:
		for s in range(-half, half + 1):
			out.append(t + dir * d + side * s)
	return out


func can_capacity() -> int:
	return [30, 45, 70, 110][S.tools.get("can", 0)]


## Uses a tool on a tile. Returns what happened so the world can show it: {ok, fx, tiles}.
func use_tool(tool: String, t: Vector2i, dir := Vector2i(0, 1)) -> Dictionary:
	var tier: int = S.tools.get(tool, 0)
	var hits := []
	match tool:
		"hoe":
			if node_at(t).get("t", "") == "lump":
				if not spend(TIER_ENERGY, "salvage"):
					return {"ok": false}
				_dig_barrel(t)
				return {"ok": true, "fx": "dig", "tiles": [t]}
			for x: Vector2i in reach(tool, t, dir):
				if can_till(x):
					hits.append(x)
			if hits.is_empty():
				return {"ok": false, "fx": "thud"}
			if not spend(TIER_ENERGY + 0.6 * tier, "farming"):
				return {"ok": false}
			for x: Vector2i in hits:
				S.soil[ValleyMap.key(x)] = {"w": S.weather == "rain", "c": "", "g": 0, "f": 0}
			changed.emit("soil")
			bump("tilled", hits.size())
			return {"ok": true, "fx": "dig", "tiles": hits}
		"can":
			if ValleyMap.is_water(t.x + 0.5, t.y + 0.5) or ValleyMap.FIXTURES.well == t or ValleyMap.FIXTURES.fountain == t:
				S.water = can_capacity()
				changed.emit("water")
				return {"ok": true, "fx": "refill", "tiles": [t]}
			for x: Vector2i in reach(tool, t, dir):
				if not soil(x).is_empty() and not soil(x).w:
					hits.append(x)
			if S.water <= 0:
				toast.emit("The can is empty. Fill it at the well or the river", "can")
				return {"ok": false}
			if hits.is_empty():
				return {"ok": false, "fx": "pour", "tiles": [t]}
			if not spend(TIER_ENERGY * 0.7 + 0.5 * tier, "farming"):
				return {"ok": false}
			hits = hits.slice(0, S.water)
			for x: Vector2i in hits:
				S.soil[ValleyMap.key(x)].w = true
			S.water -= hits.size()
			changed.emit("soil")
			changed.emit("water")
			bump("watered", hits.size())
			return {"ok": true, "fx": "pour", "tiles": hits}
		"sickle":
			for x: Vector2i in reach(tool, t, dir):
				if node_at(x).get("t", "") in ["weed", "grass", "ivy"] or soil(x).get("dead", false):
					hits.append(x)
			if hits.is_empty():
				return {"ok": false, "fx": "swish"}
			if not spend(TIER_ENERGY * 0.5, "foraging"):
				return {"ok": false}
			for x: Vector2i in hits:
				_cut(x)
			return {"ok": true, "fx": "cut", "tiles": hits}
		"axe", "pick":
			var n := node_at(t)
			var want: Array = ["tree"] if tool == "axe" else ["rock", "scrap"]
			if n.is_empty() or not n.t in want:
				if tool == "pick" and not soil(t).is_empty() and soil(t).c == "":
					S.soil.erase(ValleyMap.key(t))
					changed.emit("soil")
					return {"ok": true, "fx": "dig", "tiles": [t]}
				if tool == "pick" and not obj_at(t).is_empty():
					return {"ok": pick_up(t), "fx": "pop", "tiles": [t]}
				return {"ok": false, "fx": "swish"}
			if not spend(TIER_ENERGY + 0.5, "foraging" if tool == "axe" else "salvage"):
				return {"ok": false}
			n.hp -= 1 + tier
			if n.hp > 0:
				return {"ok": true, "fx": "chop" if tool == "axe" else "crack", "tiles": [t]}
			_break_node(t, n.t)
			return {"ok": true, "fx": "fell" if n.t == "tree" else "shatter", "tiles": [t]}
	return {"ok": false}


func _cut(t: Vector2i) -> void:
	var k := ValleyMap.key(t)
	if soil(t).get("dead", false):
		S.soil[k] = {"w": soil(t).w, "c": "", "g": 0, "f": 0}
		give("fibre")
		changed.emit("soil")
		return
	var kind: String = node_at(t).t
	S.nodes.erase(k)
	changed.emit("nodes")
	match kind:
		"ivy":
			give("fibre", 2)
			bump("ivy")
		"grass":
			give("hay", 1 + int(rng.randf() < 0.4))
			xp("foraging", 2)
		_:
			give("fibre", 1 + int(rng.randf() < 0.35))
			xp("foraging", 2)


func _break_node(t: Vector2i, kind: String) -> void:
	S.nodes.erase(ValleyMap.key(t))
	changed.emit("nodes")
	match kind:
		"tree":
			give("wood", rng.randi_range(5, 7) + int(level("foraging") / 3.0))
			xp("foraging", 12)
			bump("felled")
		"rock":
			give("stone", rng.randi_range(3, 5))
			if rng.randf() < 0.3:
				give("copper_scrap", rng.randi_range(1, 2))
			xp("salvage", 7)
		"scrap":
			give("copper_scrap", rng.randi_range(2, 4))
			if rng.randf() < 0.55:
				give(["gear", "wire", "spring", "glass", "circuit", "fan"][rng.randi() % 6])
			if rng.randf() < 0.35:
				give("steel_scrap", rng.randi_range(1, 2))
			xp("salvage", 12)


func _dig_barrel(t: Vector2i) -> void:
	S.nodes.erase(ValleyMap.key(t))
	changed.emit("nodes")
	var n: int = S.stat.get("dug", 0)
	match n:
		0:
			give("gear")
			give("wire")
		1:
			give("spring")
			give("bottle")
		2:
			give("gear")
			give("copper_scrap", 3)
		_:
			for i in rng.randi_range(2, 3):
				give(["gear", "wire", "spring", "circuit", "battery", "glass", "fan", "timer", "copper_scrap", "bottle"][rng.randi() % 10])
			if rng.randf() < 0.22 + 0.02 * level("salvage"):
				give(_find())
	if n == 7:
		give("seed_giant_sunflower", 3)
		toast.emit("A delivery drone's last parcel, never opened", "seed_giant_sunflower")
	xp("salvage", 14)
	bump("dug")


## A museum find, favouring the ones not seen yet.
func _find() -> String:
	var fresh := DB.FINDS.filter(func(f: String) -> bool: return not S.had.has(f))
	var pool: Array = fresh if fresh.size() > 0 and rng.randf() < 0.8 else DB.FINDS
	return pool[rng.randi() % pool.size()]


func plant(t: Vector2i, seed_id: String) -> bool:
	var s := soil(t)
	if s.is_empty() or s.c != "" or s.get("dead", false):
		return false
	var crop := DB.crop_of(seed_id)
	if not season() in DB.CROPS[crop].seasons and not _sheltered(t):
		toast.emit("%s will not grow in %s" % [DB.name_of(crop), DB.SEASONS[season()].to_lower()], seed_id)
		return false
	if crop == "sour_apple":
		for dx in range(-2, 3):
			for dz in range(-2, 3):
				if soil(t + Vector2i(dx, dz)).get("c", "") == "sour_apple":
					toast.emit("Too close to the other tree. Leave two tiles between them", seed_id)
					return false
	if not take(seed_id):
		return false
	s.c = crop
	s.g = 0
	changed.emit("soil")
	bump("planted")
	return true


func spread_compost(t: Vector2i) -> bool:
	var s := soil(t)
	if s.is_empty() or s.f > 0 or s.get("dead", false) or not take("compost"):
		return false
	s.f = 1
	changed.emit("soil")
	return true


func ripe(t: Vector2i) -> bool:
	var s := soil(t)
	return not s.is_empty() and s.c != "" and not s.get("dead", false) and s.g >= DB.CROPS[s.c].days


func harvest(t: Vector2i) -> bool:
	if not ripe(t):
		return false
	var s := soil(t)
	var c: String = s.c
	var l := level("farming")
	var q := 0
	var r := rng.randf()
	if r < 0.015 * l + 0.10 * s.f:
		q = 3
	elif r < 0.05 * l + 0.28 * s.f:
		q = 2
	elif r < 0.10 * l + 0.50 * s.f + 0.1:
		q = 1
	var n := 1
	if c in ["potato", "blue_potato", "strawberry", "wheat", "sour_apple"]:
		n += int(rng.randf() < 0.45)
	give(c, n, q)
	if DB.CROPS[c].regrow > 0:
		s.g = DB.CROPS[c].days - DB.CROPS[c].regrow
	else:
		s.c = ""
		s.g = 0
		s.f = 0
	if DB.CROPS[c].get("lost", false) and not c in S.varieties:
		S.varieties.append(c)
		toast.emit("A lost variety, grown again: %s" % DB.name_of(c), c)
	xp("farming", 6 + int(DB.ITEMS[c].p / 10.0))
	changed.emit("soil")
	bump("harvested", n)
	return true


func _sheltered(t: Vector2i) -> bool:
	for dx in range(-1, 2):
		for dz in range(-1, 2):
			if obj_at(t + Vector2i(dx, dz)).get("id", "") == "cold_frame":
				return true
	return false


# Seedling table ---------------------------------------------------------------

func extract(crop: String) -> bool:
	if not DB.CROPS.has(crop) or not take(crop):
		return false
	give(DB.seed_of(crop), 1 if crop == "sour_apple" else 3 + int(level("farming") / 5.0))
	xp("farming", 3)
	bump("extracted")
	return true


## Returns the crop discovered, or "" if nothing came of it.
func cross(a: String, b: String) -> String:
	if a == b or count(a) < 1 or count(b) < 1:
		return ""
	take(a)
	take(b)
	var k := [a, b]
	k.sort()
	var tag := "+".join(k)
	if not tag in S.crossed:
		S.crossed.append(tag)
	var got := DB.cross(a, b)
	bump("crosses")
	if got == "":
		give("compost")
		xp("farming", 4)
		return ""
	give(DB.seed_of(got), 3)
	xp("farming", 25)
	return got


# Placing things ---------------------------------------------------------------

func can_place(t: Vector2i, id: String) -> bool:
	if ValleyMap.solid(t, S.projects) or not node_at(t).is_empty() or not obj_at(t).is_empty() or not soil(t).is_empty():
		return false
	return ValleyMap.FARM.grow(1).has_point(t) or id in ["lamp", "path", "fence"] and not ValleyMap.is_water(t.x + 0.5, t.y + 0.5)


func place(t: Vector2i, id: String) -> bool:
	if not can_place(t, id) or not take(id):
		return false
	var o := {"id": id}
	match id:
		"chest": o.items = []
		"sprinkler": o.wound = false
		"composter": o.in = 0
		"jam_pot": o.merge({"in": "", "left": 0})
		"beehive": o.left = 4
	S.objs[ValleyMap.key(t)] = o
	changed.emit("objs")
	return true


func pick_up(t: Vector2i) -> bool:
	var o := obj_at(t)
	if o.is_empty():
		return false
	if o.id == "chest" and o.items.size() > 0:
		toast.emit("Empty the chest first", "chest")
		return false
	S.objs.erase(ValleyMap.key(t))
	give(o.id)
	changed.emit("objs")
	return true


## Using a placed machine. Returns a word for the sound to play, or "" if nothing happened.
func use_object(t: Vector2i) -> String:
	var o := obj_at(t)
	match o.get("id", ""):
		"sprinkler":
			if o.wound:
				toast.emit("Already ticking", "sprinkler")
				return ""
			o.wound = true
			for dx in range(-1, 2):
				for dz in range(-1, 2):
					var x := t + Vector2i(dx, dz)
					if not soil(x).is_empty():
						S.soil[ValleyMap.key(x)].w = true
			changed.emit("soil")
			changed.emit("objs")
			return "wind"
		"composter":
			if o.in > 0:
				toast.emit("Compost tomorrow. Give it the night", "composter")
				return ""
			if count("fibre") < 5:
				toast.emit("Needs five plant fibre", "fibre")
				return ""
			take("fibre", 5)
			o.in = 1
			changed.emit("objs")
			return "wind"
		"jam_pot":
			if o.in == "done":
				give("jam")
				o.in = ""
				bump("jam")
				changed.emit("objs")
				return "pop"
			if o.in != "":
				toast.emit("Ready in %d day%s" % [o.left, "" if o.left == 1 else "s"], "jam_pot")
				return ""
			var h := held()
			if h.is_empty() or not DB.item(h.id).k in ["crop", "forage"]:
				toast.emit("Hold a crop or some berries to fill the pot", "jam_pot")
				return ""
			take_slot(S.sel)
			o.in = "brewing"
			o.left = 2
			changed.emit("objs")
			return "pop"
		"beehive":
			if o.left <= 0:
				give("honey")
				o.left = 4
				xp("foraging", 10)
				changed.emit("objs")
				return "pop"
			toast.emit("The bees are resting" if season() == 3 else "Honey in %d day%s" % [o.left, "" if o.left == 1 else "s"], "honey")
	return ""


func forage(t: Vector2i) -> bool:
	var n := node_at(t)
	if n.get("t", "") != "forage":
		return false
	S.nodes.erase(ValleyMap.key(t))
	var q := 0
	var r := rng.randf()
	if r < 0.02 * level("foraging"):
		q = 3
	elif r < 0.08 * level("foraging"):
		q = 2
	elif r < 0.16 * level("foraging"):
		q = 1
	if n.id in DB.RIVER_JUNK:
		heal_river(1.0)
		q = 0
	give(n.id, 1 + int(rng.randf() < 0.06 * level("foraging")), q)
	xp("foraging", 9)
	changed.emit("nodes")
	bump("foraged")
	return true


# Crafting, cooking, building --------------------------------------------------

func unlocked(from: String) -> bool:
	if from == "start" or S.flags.has(from):
		return true
	var p := from.split("_")
	if p.size() != 2:
		return false
	if DB.SKILLS.has(p[0]):
		return level(p[0]) >= int(p[1])
	return hearts(p[0]) >= int(p[1])


func has_room(id: String) -> bool:
	return S.bag.any(func(s: Variant) -> bool: return s == null or s.id == id and s.get("q", 0) == 0 and s.n < stack_limit(id))


func craft(r: Dictionary) -> bool:
	if not unlocked(r.from) or not has_all(r.need):
		return false
	if not has_room(r.id):
		toast.emit("No room in your bag for that", r.id)
		return false
	pay(r.need)
	give(r.id, r.get("n", 1))
	bump("made_" + r.id)
	bump("crafted")
	return true


func cook(r: Dictionary) -> bool:
	if not unlocked(r.from) or not has_all(r.need):
		return false
	if not has_room(r.id):
		toast.emit("No room in your bag for that", r.id)
		return false
	pay(r.need)
	give(r.id)
	bump("cooked")
	return true


func can_cook() -> bool:
	return S.projects.has("home")


func rebuild_cost(id: String) -> Dictionary:
	var c: Dictionary = DB.REBUILDS[id].need.duplicate()
	c["coins"] = DB.REBUILDS[id].coins
	return c


func can_rebuild(id: String) -> bool:
	return not S.rebuilt.has(id) and S.quests.has(DB.REBUILDS[id].quest)


func rebuild(id: String) -> bool:
	if not can_rebuild(id) or not pay(rebuild_cost(id)):
		return false
	S.rebuilt[id] = S.day
	S.npcs[DB.REBUILDS[id].who] = {"h": 0, "talked": false, "gift": false, "scenes": {}, "met": false}
	changed.emit("village")
	check_quests()
	return true


func build_project(id: String) -> bool:
	var p: Dictionary = DB.PROJECTS[id]
	var cost: Dictionary = p.need.duplicate()
	cost["coins"] = p.coins
	if S.projects.has(id) or not pay(cost):
		return false
	S.projects[id] = S.day
	if id == "bag":
		S.bag_size += 10
		S.bag.resize(S.bag_size)
		changed.emit("bag")
	if id == "coop":
		for t: Vector2i in _rect_tiles((ValleyMap.BUILDINGS.coop.rect as Rect2i).grow(1)):
			S.nodes.erase(ValleyMap.key(t))
		changed.emit("nodes")
	changed.emit("village")
	return true


func _rect_tiles(r: Rect2i) -> Array:
	var out := []
	for x in range(r.position.x, r.end.x):
		for z in range(r.position.y, r.end.y):
			out.append(Vector2i(x, z))
	return out


func upgrade_cost(tool: String) -> Dictionary:
	var tier: int = S.tools.get(tool, 0)
	return DB.TOOL_COST[tier + 1] if tier < 3 else {}


func upgrade(tool: String) -> bool:
	var cost := upgrade_cost(tool)
	if cost.is_empty() or not S.tools.has(tool) or not pay(cost):
		return false
	S.tools[tool] += 1
	if tool == "can":
		S.water = can_capacity()
	changed.emit("tools")
	bump("upgraded")
	return true


func smelt(metal: String) -> bool:
	if not pay({metal + "_scrap": 5, "coins": 15}):
		return false
	give(metal + "_bar")
	return true


# Shops ------------------------------------------------------------------------

func market_open() -> bool:
	return S.min >= 480 and S.min < 1200 if S.rebuilt.has("market") else true


func stock() -> Array:
	## [item, price]. People stock more than a robot does.
	var out := []
	for c: String in DB.CROPS:
		if DB.CROPS[c].buy > 0 and season() in DB.CROPS[c].seasons:
			out.append([c, DB.CROPS[c].buy])
	out.append_array([["toast", 90], ["wood", 8], ["stone", 8], ["hay", 9]])
	if S.rebuilt.has("market"):
		out.append_array([["timer", 90], ["spring", 45], ["glass", 60], ["battery", 75], ["compost", 30], ["loaf", 120], ["apple_sapling", 260]])
	if S.festival == "market":
		out.append_array([["gold_bar", 420], ["cold_frame", 380], ["beehive", 400], ["seed_moon_melon", 300] if "moon_melon" in S.varieties else ["honey", 120]])
	return out


func buy(id: String, price: int, n := 1) -> bool:
	if S.coins < price * n:
		return false
	var left := add_item(id, n)
	if left > 0:
		take(id, n - left)
		toast.emit("Your bag is full", "")
		return false
	coins(-price * n)
	bump("bought", n)
	return true


func ship(i: int, n: int) -> void:
	var s: Variant = S.bag[i]
	if s == null or sell_price(s.id) <= 0 or DB.item(s.id).k in ["tool", "key"]:
		return
	n = mini(n, s.n)
	S.shipped.append({"id": s.id, "n": n, "q": s.get("q", 0)})
	take_slot(i, n)
	changed.emit("shipped")


func unship() -> void:
	if S.shipped.size() > 0:
		var s: Dictionary = S.shipped.pop_back()
		var left := add_item(s.id, s.n, s.q)
		if left > 0:
			S.shipped.append({"id": s.id, "n": left, "q": s.q})
		changed.emit("shipped")


func buy_animal(kind: String) -> bool:
	var a: Dictionary = DB.ANIMALS[kind]
	if S.animals.filter(func(x: Dictionary) -> bool: return x.kind == kind).size() >= a.max or S.coins < a.coins:
		return false
	coins(-a.coins)
	S.animals.append({"kind": kind, "love": 0, "pet": false, "fed": true, "ready": false, "since": 0})
	changed.emit("animals")
	return true


func tend(i: int) -> String:
	## Pet an animal, and collect what it has for you.
	var a: Dictionary = S.animals[i]
	var did := ""
	if a.ready:
		a.ready = false
		a.since = 0
		give(DB.ANIMALS[a.kind].gives, 1, clampi(int(a.love / 60.0), 0, 3))
		xp("farming", 8)
		did = "pop"
	if not a.pet:
		a.pet = true
		a.love = mini(200, a.love + 12)
		did = a.kind
	changed.emit("animals")
	return did


func fill_trough() -> bool:
	var hungry: Array = S.animals.filter(func(a: Dictionary) -> bool: return not a.fed)
	if hungry.is_empty():
		return false
	var fed := 0
	for a: Dictionary in hungry:
		if take("hay"):
			a.fed = true
			fed += 1
	if fed == 0:
		toast.emit("No hay. Cut some tall grass, or buy it at the market", "hay")
	changed.emit("animals")
	return fed > 0


## The deeper hatches are rusted shut. A better pick opens them.
func works_limit() -> int:
	return [5, 10, 15, 15][S.tools.get("pick", 0)]


# River ------------------------------------------------------------------------

func heal_river(n: float) -> void:
	var before := int(S.river / 10.0)
	S.river = clampf(S.river + n, 0.0, 100.0)
	if int(S.river / 10.0) > before:
		toast.emit("The river looks a little clearer", "minnow")
		changed.emit("river")
	check_quests()


## Decides what is on the line: {id, hard, junk}.
func roll_catch() -> Dictionary:
	var junk_chance := clampf(1.0 - S.river / 75.0, 0.06, 1.0)
	if S.river < 10.0 or rng.randf() < junk_chance:
		if rng.randf() < 0.03 + 0.005 * level("salvage"):
			return {"id": _find(), "hard": 0, "junk": true}
		return {"id": DB.RIVER_JUNK[rng.randi() % DB.RIVER_JUNK.size()], "hard": 0, "junk": true}
	var pool := []
	var total := 0.0
	for f: String in DB.FISH:
		var d: Dictionary = DB.FISH[f]
		if S.river < d.health or not season() in d.seasons or d.get("night", false) and not is_dark():
			continue
		var w: float = d.w * (1.0 + (0.08 * level("fishing") + 0.25 * S.tools.get("rod", 0)) * d.hard * 0.3)
		pool.append([f, w])
		total += w
	var r := rng.randf() * total
	for p: Array in pool:
		r -= p[1]
		if r <= 0.0:
			return {"id": p[0], "hard": DB.FISH[p[0]].hard, "junk": false}
	return {"id": "mud_loach", "hard": 1, "junk": false}


func land(c: Dictionary, perfect := false) -> void:
	if c.junk:
		heal_river(1.6)
		give(c.id)
		xp("fishing", 6)
		bump("junk_out")
		return
	var q := 2 if perfect else int(rng.randf() < 0.1 * level("fishing"))
	if perfect and rng.randf() < 0.12 * level("fishing"):
		q = 3
	give(c.id, 1, q)
	S.caught[c.id] = S.caught.get(c.id, 0) + 1
	xp("fishing", 10 + 7 * c.hard)
	bump("fish")


# People -----------------------------------------------------------------------

func hearts(who: String) -> int:
	return int(S.npcs.get(who, {}).get("h", 0) / 100.0)


func befriend(who: String, n: int) -> void:
	if not S.npcs.has(who):
		return
	var before := hearts(who)
	S.npcs[who].h = clampi(S.npcs[who].h + n, 0, 800)
	if hearts(who) > before:
		changed.emit("hearts")
		for r: Dictionary in DB.COOK:
			if r.from == "%s_%d" % [who, hearts(who)]:
				toast.emit("%s taught you: %s" % [Story.PEOPLE[who].n, DB.name_of(r.id)], r.id)
	check_quests()


func fill(line: String) -> String:
	return line.replace("{name}", S.name).replace("{farm}", S.farm)


## What somebody says when spoken to. Applies quest and friendship effects.
func talk(who: String) -> Array:
	var out := []
	for id: String in S.quests.keys():
		if S.quests[id] == "active" and Story.QUESTS[id].turn_in == who and goals_met(id):
			out.append_array(Story.QUESTS[id].get("done", []))
			complete(id)
	if who == "robot":
		for id: String in S.quests.keys():
			if S.quests[id] == "active" and not S.briefed.has(id):
				S.briefed[id] = true
				out.append_array(Story.QUESTS[id].get("start", []))
		if out.is_empty() and robot_at_fair():
			out.append_array(Story.ROBOT.fair[S.stat.get("fair_chats", 0) % Story.ROBOT.fair.size()])
			bump("fair_chats")
		if out.is_empty():
			if S.weather == "rain" and rng.randf() < 0.5:
				out.append(Story.ROBOT.rain[0])
			elif rng.randf() < 0.3:
				out.append(Story.ROBOT.season[season()])
			else:
				out.append(Story.ROBOT.idle[(S.day + S.stat.get("robot_chats", 0)) % Story.ROBOT.idle.size()])
				bump("robot_chats")
		return out.map(fill)
	var p: Dictionary = Story.PEOPLE[who]
	var n: Dictionary = S.npcs[who]
	if out.is_empty():
		for h: String in p.scenes:
			if hearts(who) >= int(h) and not n.scenes.has(h):
				n.scenes[h] = true
				out.append_array(p.scenes[h])
				befriend(who, 20)
				break
	if out.is_empty():
		var tier := "low" if hearts(who) < 3 else ("mid" if hearts(who) < 6 else "high")
		if S.weather == "rain" and rng.randf() < 0.4:
			out.append(p.rain)
		elif rng.randf() < 0.2:
			out.append(p.season[season()])
		else:
			var i: int = n.get("i", rng.randi() % 7)
			n.i = i + 1
			out.append(p[tier][i % p[tier].size()])
	if not n.talked:
		n.talked = true
		befriend(who, 10)
	n.met = true
	return out.map(fill)


## Giving the held item. Returns their reply, or "" if they cannot take it now.
func gift(who: String) -> String:
	var h := held()
	if h.is_empty() or DB.item(h.id).k in ["tool", "key", "seed", "place"]:
		return ""
	if who == "robot":
		if not h.id in Story.ROBOT.love:
			return ""
		take_slot(S.sel)
		return "For me? I shall put it in the drawer, next to the seedling. They can keep each other company."
	var n: Dictionary = S.npcs[who]
	if n.gift:
		toast.emit("One gift a day is plenty", "")
		return ""
	var p: Dictionary = Story.PEOPLE[who]
	var grade := 2
	var love := 8
	if h.id in p.love:
		grade = 0
		love = 45
	elif h.id in p.like or DB.item(h.id).k == "food":
		grade = 1
		love = 25
	elif h.id in p.hate or DB.item(h.id).k == "junk" and not h.id in p.love:
		grade = 3
		love = -15
	n.gift = true
	befriend(who, int(love * (1.0 + 0.1 * h.get("q", 0))))
	take_slot(S.sel)
	bump("gifts")
	return fill(p.gift[grade])


func gift_hint(who: String, id: String) -> String:
	if not S.had.has(id):
		return ""
	var p: Dictionary = Story.PEOPLE[who]
	return "love" if id in p.love else ("like" if id in p.like else "")


## Where a villager should be right now.
func spot_of(who: String) -> Vector2i:
	if who == "robot":
		if S.flags.has("farewell"):
			return ValleyMap.HILL_SPOT
		if S.quests.get("walk", "") == "active" and S.min >= 1080:
			return ValleyMap.HILL_SPOT
		if robot_at_fair():
			return ValleyMap.SPOTS.square_robot
		return ValleyMap.SPOTS.shed
	var fest := festival_today()
	var ids: Array = S.npcs.keys()
	if not fest.is_empty() and S.min >= 840 and S.min < 1320:
		return ValleyMap.SPOTS[["square_a", "square_b", "square_c", "square_d", "square_e", "square_f", "square_g", "square_h"][ids.find(who) % 8]]
	var spot: String = Story.PEOPLE[who].home
	if S.weather != "rain" or S.min >= 1140:
		for d: Array in Story.PEOPLE[who].day:
			if S.min >= d[0]:
				spot = d[1]
	# The kitchen only draws a crowd once there is a kitchen.
	if spot == "kitchen" and not S.rebuilt.has("kitchen"):
		spot = Story.PEOPLE[who].home
	if spot in ["market_side", "orchard", "woods", "riverside"] and season() == 3:
		spot = Story.PEOPLE[who].home
	return ValleyMap.SPOTS[spot]


func at_home(who: String) -> bool:
	## Asleep indoors.
	return who != "robot" and (S.min >= 1350 or S.min < 390)


# Notice board, festivals and museum -------------------------------------------

func new_request() -> void:
	var here: Array = Story.REQUESTS.filter(func(r: Array) -> bool: return S.npcs.has(r[0]))
	if here.is_empty():
		S.board = {}
		return
	var r: Array = here[rng.randi() % here.size()]
	var id: String = r[1]
	match r[1]:
		"crop":
			var c: Array = DB.CROPS.keys().filter(func(x: String) -> bool: return season() in DB.CROPS[x].seasons and (DB.CROPS[x].buy > 0 or x in S.varieties))
			id = c[rng.randi() % c.size()]
		"forage":
			id = DB.FORAGE[season()][rng.randi() % DB.FORAGE[season()].size()]
		"fish":
			var f: Array = DB.FISH.keys().filter(func(x: String) -> bool: return S.river >= DB.FISH[x].health and season() in DB.FISH[x].seasons and DB.FISH[x].hard < 7)
			id = f[rng.randi() % f.size()]
		"junk":
			id = DB.RIVER_JUNK[rng.randi() % 3]
		"part":
			id = ["gear", "spring", "timer", "wire"][rng.randi() % 4]
	var n := 1 if r[1] in ["part", "fish"] else (rng.randi_range(5, 12) if r[1] in ["wood", "copper_scrap"] else rng.randi_range(1, 4))
	S.board = {"who": r[0], "id": id, "n": n, "say": r[2], "pay": int(DB.item(id).p * n * 1.8) + 45, "day": S.day}


func fulfil_request() -> bool:
	var b: Dictionary = S.board
	if b.is_empty() or not take_any(b.id, b.n):
		return false
	coins(b.pay)
	befriend(b.who, 35)
	toast.emit("%s is delighted. %d coins" % [Story.PEOPLE[b.who].n, b.pay], b.id)
	S.board = {}
	bump("requests")
	return true


func donate(id: String) -> bool:
	if not id in DB.FINDS or id in S.donated or not take_any(id):
		return false
	S.donated.append(id)
	coins(60)
	befriend("librarian", 25)
	match S.donated.size():
		3: give("beehive")
		6: give("gold_bar", 2)
		10: give("cold_frame", 2)
		14: give("moon_sorbet", 2)
	bump("donated")
	return true


## Ends a festival with a score and hands out what it earned.
func finish_festival(game: String, score: int) -> String:
	S.flags["fest_%d" % S.day] = true
	S.festival = ""
	for who: String in S.npcs:
		befriend(who, 30)
	bump("festivals")
	match game:
		"hunt":
			for i in score:
				var c: Array = DB.CROPS.keys().filter(func(x: String) -> bool: return DB.CROPS[x].buy > 0)
				give("seed_" + c[rng.randi() % c.size()], 2)
			if score >= 6:
				give("knobbly_carrot", 2)
			return "You found %d packets. The smith rang the bell very gently, so as not to startle anyone." % score
		"fair":
			if score >= 250:
				coins(600)
				return "First prize. The gardener pinned the ribbon on, then straightened your collar. 600 coins."
			if score >= 90:
				coins(300)
				return "Second prize. The gardener says it has character. 300 coins."
			coins(120)
			return "Third prize, and a long talk about watering. 120 coins."
		"lantern":
			give("honey", 2)
			give("gold_scrap", 5)
			return "Somebody left a parcel at your place. No name on it, but it smells of bread and soot."
	return "The lanterns burn down. Nobody wants to be the first to go home."


func build_monument() -> bool:
	if not S.quests.get("stone_and_flowers", "") == "active":
		return false
	var flowers := 0
	for f: String in DB.FLOWERS:
		flowers += total(f)
	if total("stone") < 40 or total("copper_bar") < 4 or flowers < 6:
		return false
	take_any("stone", 40)
	take_any("copper_bar", 4)
	var left := 6
	for f: String in DB.FLOWERS:
		var t := mini(left, total(f))
		if t > 0:
			take_any(f, t)
			left -= t
	flag("monument")
	changed.emit("village")
	return true


# Quests -----------------------------------------------------------------------

func progress(g: Dictionary) -> int:
	match g.type:
		"stat": return S.stat.get(g.arg, 0)
		"flag": return int(S.flags.has(g.arg))
		"had": return S.had.get(g.arg, 0)
		"rebuilt": return int(S.rebuilt.has(g.arg))
		"give_kind": return count_kind(g.arg)
		"floor": return S.works_max
		"varieties": return S.varieties.size()
		"river": return int(S.river)
		"friends": return S.npcs.keys().filter(func(w: String) -> bool: return hearts(w) >= int(g.arg)).size()
	return 0


func goals_met(id: String) -> bool:
	return Story.QUESTS[id].goals.all(func(g: Dictionary) -> bool: return progress(g) >= g.n)


func active_quests() -> Array:
	return S.quests.keys().filter(func(id: String) -> bool: return S.quests[id] == "active")


func start_ready_quests() -> void:
	for id: String in Story.QUESTS:
		if S.quests.has(id) or not Story.QUESTS[id].after.all(func(a: String) -> bool: return S.quests.get(a, "") == "done"):
			continue
		S.quests[id] = "active"
		if not Story.QUESTS[id].has("start"):
			S.briefed[id] = true
		for item: String in Story.QUESTS[id].get("give_start", {}):
			give(item, Story.QUESTS[id].give_start[item])
		quest_event.emit(id, "new")


var _checking := false


func check_quests() -> void:
	if _checking or S.is_empty():
		return
	_checking = true
	for id: String in active_quests():
		if goals_met(id):
			if Story.QUESTS[id].turn_in == "":
				_checking = false
				complete(id)
				_checking = true
			elif not S.touched.has("ready_" + id):
				S.touched["ready_" + id] = true
				quest_event.emit(id, "ready")
	_checking = false
	changed.emit("quests")


func complete(id: String) -> void:
	if S.quests.get(id, "") == "done":
		return
	var q: Dictionary = Story.QUESTS[id]
	S.quests[id] = "done"
	for g: Dictionary in q.goals:
		if g.type == "give_kind":
			take_kind(g.arg, g.n)
	for item: String in q.get("give", {}):
		give(item, q.give[item])
	if q.has("coins"):
		coins(q.coins)
	for f: String in q.get("flags", []):
		flag(f)
	if q.has("hearts"):
		befriend(q.hearts[0], q.hearts[1])
	quest_event.emit(id, "done")
	start_ready_quests()
	check_quests()


const GUIDE := {"ivy": "old_shed", "wake": "old_shed", "fruit": "market", "pulp": "table", "row": "field", "harvest": "field", "cold_oven": "bakery", "lumps": "lump", "right_angles": "workshop", "under_hill": "works", "quiet_hammer": "forge", "better_edge": "forge", "odd_one": "table", "long_table": "kitchen", "bees": "garden", "last_drawer": "works", "human_hands": "market", "walk": "hill", "stone_and_flowers": "hill", "behind_glass": "library"}


## The chapter the arrow on screen is pointing to.
func followed() -> String:
	var open := active_quests()
	if S.get("follow", "") in open:
		return S.follow
	for id: String in open:
		if goals_met(id):
			return id
	return open[0] if open.size() > 0 else ""


## Where to go for it, as a tile, or (-1, -1) if it could be anywhere.
func guide_spot(from: Vector2i) -> Vector2i:
	var id := followed()
	if id == "":
		return Vector2i(-1, -1)
	if goals_met(id) and Story.QUESTS[id].turn_in != "":
		return spot_of(Story.QUESTS[id].turn_in)
	var to: String = GUIDE.get(id, "")
	if id == "dead_river":
		to = "jetty" if S.river < 20.0 else "boathouse"
	elif id == "archive":
		to = "library" if S.had.has("archive_drive") else "works"
	elif id == "one_more_fair" and festival_today().get("game", "") == "fair":
		to = "square"
	elif id == "bread":
		return spot_of("baker")
	if ValleyMap.BUILDINGS.has(to):
		return ValleyMap.BUILDINGS[to].door
	match to:
		"table": return ValleyMap.FIXTURES.table
		"field": return Vector2i(17, 26)
		"jetty": return ValleyMap.SPOTS.jetty
		"hill": return ValleyMap.HILL_SPOT
		"square": return ValleyMap.FIXTURES.board
		"lump":
			var best := Vector2i(-1, -1)
			for k: String in S.nodes:
				if S.nodes[k].t == "lump":
					var t := ValleyMap.unkey(k)
					if best.x < 0 or t.distance_squared_to(from) < best.distance_squared_to(from):
						best = t
			return best
	return Vector2i(-1, -1)


## True if speaking to this person would move the story on.
func has_news(who: String) -> bool:
	for id: String in active_quests():
		if Story.QUESTS[id].turn_in == who and goals_met(id):
			return true
		if who == "robot" and S.flags.has("robot_awake") and not S.briefed.has(id):
			return true
	return false


# Turning the day over ---------------------------------------------------------

func end_day(collapsed := false) -> Dictionary:
	paused = true
	var report := {"day": S.day, "sold": [], "total": 0, "collapsed": collapsed}
	for s: Dictionary in S.shipped:
		var v: int = sell_price(s.id, s.q) * s.n
		report.sold.append([s.id, s.n, v])
		report.total += v
	S.shipped = []
	coins(report.total)
	# He goes to the Harvest Fair whether or not you do, so that chapter can never be missed.
	if S.festival == "fair" and S.flags.has("robot_awake"):
		flag("fair_seen")
	var late: bool = S.min > 1440
	S.day += 1
	S.min = float(DB.DAY_START)
	S.energy = energy_max() * (0.55 if collapsed else (0.8 if late else 1.0))
	S.weather = S.tomorrow
	S.tomorrow = _roll_weather()
	S.festival = festival_today().get("game", "")
	_grow_everything()
	_wild_growth()
	for o: Dictionary in S.objs.values():
		match o.id:
			"sprinkler": o.wound = false
			"composter":
				if o.in > 0:
					o.in = 0
					give("compost", 3)
			"jam_pot":
				if o.in == "brewing":
					o.left -= 1
					if o.left <= 0:
						o.in = "done"
			"beehive":
				if season() != 3:
					o.left = maxi(0, o.left - 1)
	for a: Dictionary in S.animals:
		if a.fed:
			a.since += 1
			if a.since >= DB.ANIMALS[a.kind].every:
				a.ready = true
		else:
			a.love = maxi(0, a.love - 15)
		a.fed = false
		a.pet = false
	if S.spill.size() > 0:
		collect_spill()
	for n: Dictionary in S.npcs.values():
		n.talked = false
		n.gift = false
	if S.rebuilt.has("boathouse"):
		heal_river(0.5)
	if S.board.is_empty() or S.day - S.board.get("day", 0) >= 3:
		new_request()
	S.pos = [ValleyMap.BED_SPOT.x + 0.5, ValleyMap.BED_SPOT.y + 0.6]
	last_report = report
	check_quests()
	save_game()
	day_ended.emit(report)
	for w: String in ["soil", "nodes", "objs", "animals", "village", "clock", "energy", "quests"]:
		changed.emit(w)
	return report


func _roll_weather() -> String:
	var tomorrow_season := int((S.day + 1) / DB.SEASON_DAYS) % 4
	var key := "%d,%d" % [tomorrow_season, (S.day + 1) % DB.SEASON_DAYS + 1]
	if Story.FESTIVALS.has(key):
		return "sun"
	if rng.randf() < [0.26, 0.14, 0.28, 0.38][tomorrow_season]:
		return "snow" if tomorrow_season == 3 else "rain"
	return "sun"


func _grow_everything() -> void:
	var turned: bool = S.day % DB.SEASON_DAYS == 0
	for k: String in S.soil.keys():
		var s: Dictionary = S.soil[k]
		var t := ValleyMap.unkey(k)
		if s.c != "" and not s.get("dead", false):
			var suits: bool = season() in DB.CROPS[s.c].seasons or _sheltered(t)
			if not suits:
				if s.c == "sour_apple":
					pass
				elif turned:
					s.dead = true
			elif s.w:
				s.g += 1
				if s.f > 0 and rng.randf() < 0.2:
					s.g += 1
		elif s.c == "" and not s.w and rng.randf() < 0.12:
			S.soil.erase(k)
			continue
		s.w = S.weather == "rain"


func _free_wild(r: Rect2i) -> Vector2i:
	for i in 30:
		var t := Vector2i(rng.randi_range(r.position.x, r.end.x - 1), rng.randi_range(r.position.y, r.end.y - 1))
		if ValleyMap.wild(t) and node_at(t).is_empty() and obj_at(t).is_empty() and soil(t).is_empty():
			return t
	return Vector2i(-1, -1)


func _sprinkle(kind: String, n: int, r: Rect2i, hp := 1, id := "") -> void:
	for i in n:
		var t := _free_wild(r)
		if t.x >= 0:
			var d := {"t": kind, "hp": hp}
			if id != "":
				d.id = id
			S.nodes[ValleyMap.key(t)] = d


const EVERYWHERE := Rect2i(4, 4, 76, 44)


func _scatter_first_day() -> void:
	_sprinkle("tree", 46, ValleyMap.WOODS, 6)
	_sprinkle("tree", 20, Rect2i(4, 42, 30, 6), 6)
	_sprinkle("tree", 16, Rect2i(50, 36, 30, 10), 6)
	_sprinkle("tree", 9, ValleyMap.FARM, 6)
	_sprinkle("rock", 15, ValleyMap.FARM, 3)
	_sprinkle("weed", 44, ValleyMap.FARM)
	_sprinkle("grass", 26, ValleyMap.FARM)
	_sprinkle("rock", 12, Rect2i(48, 4, 20, 9), 3)
	_sprinkle("grass", 30, EVERYWHERE)
	_sprinkle("scrap", 9, EVERYWHERE, 4)
	_sprinkle("lump", 6, EVERYWHERE)
	_sprinkle("rock", 8, EVERYWHERE, 3)
	for i in 9:
		_sprinkle("forage", 1, EVERYWHERE, 1, DB.FORAGE[0][rng.randi() % 3])
	for t: Vector2i in ValleyMap.IVY:
		S.nodes[ValleyMap.key(t)] = {"t": "ivy", "hp": 1}


func _count_nodes(kind: String) -> int:
	return S.nodes.values().filter(func(n: Dictionary) -> bool: return n.t == kind).size()


func _wild_growth() -> void:
	# Forage changes with the season. Everything else tops itself up slowly.
	if S.day % DB.SEASON_DAYS == 0:
		for k: String in S.nodes.keys():
			if S.nodes[k].t == "forage" or season() == 3 and S.nodes[k].t in ["weed", "grass"]:
				S.nodes.erase(k)
	# What the river leaves behind is counted apart, so litter never crowds out the flowers.
	var litter: int = S.nodes.values().filter(func(n: Dictionary) -> bool: return n.t == "forage" and n.id in DB.RIVER_JUNK).size()
	if _count_nodes("forage") - litter < 16:
		for i in 5:
			_sprinkle("forage", 1, EVERYWHERE, 1, DB.FORAGE[season()][rng.randi() % DB.FORAGE[season()].size()])
	if S.flags.has("robot_awake") and litter < 12:
		_sprinkle("forage", 1, Rect2i(10, 46, 60, 2), 1, DB.RIVER_JUNK[rng.randi() % 3])
	if _count_nodes("lump") < 9:
		_sprinkle("lump", 3, EVERYWHERE)
	if _count_nodes("scrap") < 10:
		_sprinkle("scrap", 2, EVERYWHERE, 4)
	if _count_nodes("rock") < 38:
		_sprinkle("rock", 2, EVERYWHERE, 3)
	if _count_nodes("tree") < 92:
		_sprinkle("tree", 2, [ValleyMap.WOODS, Rect2i(4, 42, 30, 6), Rect2i(50, 36, 30, 10)][rng.randi() % 3], 6)
	if season() != 3:
		if _count_nodes("weed") < 50:
			_sprinkle("weed", 3, ValleyMap.FARM)
		if _count_nodes("grass") < 60:
			_sprinkle("grass", 4, EVERYWHERE)
