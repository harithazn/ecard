class_name Works
extends RefCounted
## One floor of the old works, as plain data. Fifteen floors in three bands:
## 1 to 5 warehouse, 6 to 10 data centre, 11 to 15 seed vault.

const W := 17
const H := 12
const LAST := 15

var depth := 1
var rng := RandomNumberGenerator.new()
var walls := {}
var nodes := {}
var levers := []
var lamps := []
var bots := []
var entry := Vector2i(2, 9)
var door := Vector2i(14, 1)
var special := Vector2i(-1, -1)
var open := false


static func band(d: int) -> int:
	return 0 if d <= 5 else (1 if d <= 10 else 2)


func _init(floor_number: int, seed_value := -1) -> void:
	depth = floor_number
	if seed_value >= 0:
		rng.seed = seed_value
	else:
		rng.randomize()
	for attempt in 40:
		_layout()
		if _reachable():
			return
	# Nothing in the way at all is always solvable.
	walls = walls.keys().filter(func(t: Vector2i) -> bool: return t.x in [0, W - 1] or t.y in [0, H - 1]).reduce(func(d: Dictionary, t: Vector2i) -> Dictionary: d[t] = true; return d, {})
	nodes = {}


func _layout() -> void:
	walls = {}
	nodes = {}
	levers = []
	bots = []
	open = false
	for x in W:
		walls[Vector2i(x, 0)] = true
		walls[Vector2i(x, H - 1)] = true
	for z in H:
		walls[Vector2i(0, z)] = true
		walls[Vector2i(W - 1, z)] = true
	# Aisles of shelving, racks or drawers, each with gaps to slip through.
	for row: int in [3, 6, 8] if rng.randf() < 0.5 else [3, 5, 8]:
		var gap := rng.randi_range(2, W - 4)
		var gap2 := rng.randi_range(2, W - 4)
		for x in range(2, W - 2):
			if absi(x - gap) > 1 and absi(x - gap2) > 0 and rng.randf() < 0.82:
				walls[Vector2i(x, row)] = true
	for t: Vector2i in [entry, entry + Vector2i(1, 0), entry + Vector2i(0, -1), door + Vector2i(0, 1), door + Vector2i(-1, 1)]:
		walls.erase(t)
	special = Vector2i(-1, -1)
	if depth in [5, 10, 15]:
		special = Vector2i(8, 1 + int(walls.has(Vector2i(8, 1))))
		walls.erase(special)
		walls.erase(special + Vector2i(0, 1))
	for i in 1 + int(depth >= 4) + int(depth >= 9) + int(depth >= 13):
		var row: int = [1, 4, 7, 9, 10][rng.randi() % 5]
		var a := rng.randi_range(5, 8)
		bots.append({"a": Vector2i(a, row), "b": Vector2i(mini(W - 3, a + rng.randi_range(4, 7)), row)})
		for x in range(bots[i].a.x, bots[i].b.x + 1):
			walls.erase(Vector2i(x, row))
	var lamp_count := clampi(2 + int((depth - 1) / 4.0), 2, 5)
	for i in lamp_count:
		levers.append({"t": _free(), "flips": [i, (i + 1) % lamp_count] if lamp_count > 2 else [i]})
	# Start from every lamp lit and pull levers backwards, so there is always an answer.
	lamps = []
	lamps.resize(lamp_count)
	lamps.fill(true)
	while lamps.all(func(l: bool) -> bool: return l):
		for l: Dictionary in levers:
			if rng.randf() < 0.55:
				_flip(l)
	for i in rng.randi_range(7, 11):
		nodes[_free()] = {"t": "crate" if rng.randf() < 0.6 else "heap", "hp": 2 + band(depth)}


func _free() -> Vector2i:
	for i in 200:
		var t := Vector2i(rng.randi_range(1, W - 2), rng.randi_range(1, H - 2))
		if walls.has(t) or nodes.has(t) or t.distance_squared_to(entry) < 5 or t.distance_squared_to(door) < 4 or t == special or special.x > 0 and t.distance_squared_to(special) < 3:
			continue
		if bots.any(func(b: Dictionary) -> bool: return t.y == b.a.y and t.x >= b.a.x and t.x <= b.b.x):
			continue
		if levers.any(func(l: Dictionary) -> bool: return (l.t as Vector2i).distance_squared_to(t) < 4):
			continue
		return t
	return Vector2i(1, 1)


func blocked(t: Vector2i) -> bool:
	return walls.has(t) or nodes.has(t) or t == door or t == special or levers.any(func(l: Dictionary) -> bool: return l.t == t)


## Walks the floor as if crates were solid, and checks every lever and the door can be touched.
func _reachable() -> bool:
	var seen := {entry: true}
	var queue := [entry]
	while queue.size() > 0:
		var t: Vector2i = queue.pop_front()
		for d: Vector2i in [Vector2i.UP, Vector2i.DOWN, Vector2i.LEFT, Vector2i.RIGHT]:
			if not seen.has(t + d) and not blocked(t + d):
				seen[t + d] = true
				queue.append(t + d)
	var targets := [door]
	targets.append_array(levers.map(func(l: Dictionary) -> Vector2i: return l.t))
	if special.x > 0:
		targets.append(special)
	return targets.all(func(t: Vector2i) -> bool:
		return [Vector2i.UP, Vector2i.DOWN, Vector2i.LEFT, Vector2i.RIGHT].any(func(d: Vector2i) -> bool: return seen.has(t + d)))


func _flip(l: Dictionary) -> void:
	for i: int in l.flips:
		lamps[i] = not lamps[i]


func pull(i: int) -> void:
	if open:
		return
	_flip(levers[i])
	open = lamps.all(func(l: bool) -> bool: return l)


## Breaks a crate or heap. Returns true once it gives way, and hands out what was inside.
func hit(t: Vector2i, g: Node) -> bool:
	var n: Dictionary = nodes[t]
	n.hp -= 1 + g.S.tools.get("pick", 0)
	if n.hp > 0:
		return false
	nodes.erase(t)
	var b := band(depth)
	if n.t == "heap":
		var metal: String = ["copper", "steel", "gold"][b]
		g.give(metal + "_scrap", rng.randi_range(3, 5))
		if b > 0 and rng.randf() < 0.3:
			g.give(["copper", "steel", "gold"][b - 1] + "_scrap", 2)
		if rng.randf() < 0.4:
			g.give("stone", 3)
	else:
		g.give([["wood", "glass", "gear", "spring", "bottle"], ["circuit", "wire", "fan", "battery", "glass"], ["compost", "glass", "battery", "circuit", "timer"]][b][rng.randi() % 5], 1 + int(rng.randf() < 0.4))
		if rng.randf() < 0.09:
			g.give(g._find())
		if b == 2 and rng.randf() < 0.07:
			var lost := DB.lost()
			g.give(DB.seed_of(lost[rng.randi() % (lost.size() - 1)]), 2)
	g.xp("exploring", 6 + 2 * b)
	return true


## Opens the chest or drawer on floors 5, 10 and 15. Returns lines to show.
func open_special(g: Node) -> Array:
	var f := "works_%d" % depth
	if g.S.flags.has(f):
		return ["Nothing left in here but dust, and a label you have already read."]
	g.flag(f)
	match depth:
		5:
			g.give("old_packet")
			g.give("steel_scrap", 6)
			return ["A tin cash box, rusted shut. Inside is a seed packet with a picture of a carrot that has legs.", "Somebody has written on the back: these are the good ones, hide them from Dad."]
		10:
			g.give("archive_drive")
			return ["A metal drive, wrapped in a tea towel. The label is handwritten: everything we meant to remember."]
		_:
			g.give("moon_melon")
			g.give("gold_bar", 2)
			return ["The last drawer. It is not locked. It was only ever stiff.", "Something inside is glowing."]


func solve() -> Array:
	## Lever presses that light every lamp. Used by the hint and by the tests.
	for mask in range(1, 1 << levers.size()):
		var l := lamps.duplicate()
		for i in levers.size():
			if mask & (1 << i):
				for x: int in levers[i].flips:
					l[x] = not l[x]
		if l.all(func(v: bool) -> bool: return v):
			return range(levers.size()).filter(func(i: int) -> bool: return mask & (1 << i))
	return []
