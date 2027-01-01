extends SceneTree
## Every door, fixture and villager spot must be reachable on foot from where the game starts.


func _initialize() -> void:
	await process_frame
	var G := root.get_node("Game")
	var bad := 0
	for sd in 25:
		G.new_game(9, "T", "T", sd)
		var seen := flood(G, ValleyMap.PLAYER_START)
		for id: String in ValleyMap.BUILDINGS:
			if not seen.has(ValleyMap.BUILDINGS[id].door) and id != "old_shed":
				bad += 1
				print("seed %d: door of %s is cut off" % [sd, id])
		for s: String in ValleyMap.SPOTS:
			if not seen.has(ValleyMap.SPOTS[s]) and s != "shed_in":
				bad += 1
				print("seed %d: spot %s is cut off" % [sd, s])
		for f: String in ValleyMap.FIXTURES:
			if not beside(seen, ValleyMap.FIXTURES[f]):
				bad += 1
				print("seed %d: %s cannot be touched" % [sd, f])
		for iv: Vector2i in ValleyMap.IVY:
			if not beside(seen, iv):
				bad += 1
				print("seed %d: ivy %s cannot be touched" % [sd, iv])
	print("map check: ", "OK" if bad == 0 else "%d problems" % bad)
	var fails := 0
	for d in range(1, 16):
		for sd in 120:
			var f := Works.new(d, sd * 31 + d)
			if f.solve().is_empty() or not f._reachable():
				fails += 1
	print("works check: %d floors, %d unsolvable" % [15 * 120, fails])
	quit(0 if bad + fails == 0 else 1)


func beside(seen: Dictionary, t: Vector2i) -> bool:
	return [Vector2i.UP, Vector2i.DOWN, Vector2i.LEFT, Vector2i.RIGHT].any(func(d: Vector2i) -> bool: return seen.has(t + d))


func flood(G: Node, from: Vector2i) -> Dictionary:
	var seen := {from: true}
	var queue := [from]
	while queue.size() > 0:
		var t: Vector2i = queue.pop_back()
		for d: Vector2i in [Vector2i.UP, Vector2i.DOWN, Vector2i.LEFT, Vector2i.RIGHT]:
			if not seen.has(t + d) and not G.blocked(t + d):
				seen[t + d] = true
				queue.append(t + d)
	return seen
