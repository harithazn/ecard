class_name Props
extends RefCounted
## World pieces, one tile per unit, standing on the ground at the origin.


static func ids() -> Array:
	var out := ["cottage", "old_shed_closed", "old_shed_open", "market_auto", "market_people", "works_door", "coop", "monument", "monument_site", "jetty", "board", "fountain", "well", "bin", "table", "bench", "street_lamp",
		"rock_0", "rock_1", "scrap", "lump", "weed_0", "weed_1", "tall_grass", "tall_grass_dry", "ivy", "chest", "sprinkler", "composter", "jam_pot", "beehive", "cold_frame", "lamp", "path", "fence",
		"soil", "soil_wet", "crop_dead", "hen", "goat", "trough", "tractor", "crate", "heap_0", "heap_1", "heap_2", "lever", "bulb_on", "bulb_off", "hatch_shut", "hatch_open", "stairs", "special_5", "special_10", "special_15",
		"wall_0", "wall_1", "wall_2", "edge_0", "edge_1", "edge_2", "reeds", "lily", "boulder_0", "boulder_1", "bush", "stall", "lantern", "feast_table", "fair_table", "bunting", "bunting_pole", "robin", "butterfly", "parcel_hidden", "float", "puff", "tuft_0", "tuft_1", "tuft_2", "tuft_3", "spark", "tidy_bot", "shop_bot", "pile", "petal_patch", "marker"]
	for b: String in ["bakery", "workshop", "forge", "kitchen", "library", "garden", "boathouse"]:
		out.append_array([b + "_ruin", b + "_ok"])
	for s in 4:
		out.append_array(["tree_%d" % s, "pine_%d" % s])
	for c: String in DB.CROPS:
		for st in 3:
			out.append("crop_%s_%d" % [c, st])
	return out


static func build(id: String, k: MeshKit) -> void:
	if id.begins_with("crop_") and id != "crop_dead":
		var p := id.trim_prefix("crop_")
		_crop(k, p.left(p.length() - 2), int(p.right(1)))
		return
	if id.begins_with("tree_"):
		_tree(k, int(id.right(1)))
		return
	if id.begins_with("pine_"):
		_pine(k, int(id.right(1)))
		return
	for b: String in ["bakery", "workshop", "forge", "kitchen", "library", "garden", "boathouse"]:
		if id.begins_with(b + "_"):
			_house(k, b, id.ends_with("_ruin"))
			return
	match id:
		"cottage": _house(k, "cottage", false)
		"old_shed_closed": _shed(k, false)
		"old_shed_open": _shed(k, true)
		"market_auto": Places._supermarket(k)
		"market_people": _market_people(k)
		"works_door": _works_door(k)
		"coop": _coop(k)
		"monument": Places._monument(k)
		"monument_site": _monument_site(k)
		"jetty": _jetty(k)
		"board": _board(k)
		"fountain": _fountain(k)
		"well": _well(k)
		"bin": _bin(k)
		"table": _table(k)
		"bench": _bench(k)
		"street_lamp": _street_lamp(k)
		"rock_0", "rock_1":
			k.rock(0.36 if id == "rock_0" else 0.30, Vector3(0, 0.14, 0))
			k.rock(0.20, Vector3(0.28, 0.07, 0.18))
			k.rock(0.13, Vector3(-0.26, 0.04, 0.24))
		"scrap": _scrap(k)
		"lump":
			for i in 11:
				var a := TAU * i / 11
				k.rock(0.10, Vector3(cos(a) * 0.30, 0.02, sin(a) * 0.28), "soil_rich")
			k.ball(Vector3(0.30, 0.15, 0.28), "soil_rich", MeshKit.at(Vector3(0, 0.02, 0)))
			k.cyl(0.20, 0.05, "orange", MeshKit.at(Vector3(0.03, 0.14, 0.03), Vector3(14, 0, -20)), 20, 0.012)
			k.ring(0.20, 0.020, "iron", MeshKit.at(Vector3(0.03, 0.15, 0.03), Vector3(14, 0, -20)), 20, 0.7)
		"weed_0":
			for i in 8:
				var a := TAU * i / 8
				k.blade(Vector3.ZERO, Vector3(cos(a), 0.55 + 0.3 * (i % 2), sin(a)), 0.36, 0.055, 0.12, "moss" if i % 2 else "leaf_dark", 0.5, 0.6)
			k.flower(Vector3(0.03, 0, 0.02), 0.30, "cloth_plum", 6, 0.05)
		"weed_1":
			for i in 3:
				k.sprout(Vector3(0.18 * cos(i * 2.1), 0, 0.18 * sin(i * 2.1)), 0.30 + 0.06 * i, 2, "moss")
			k.tuft(Vector3.ZERO, 0.28, 7, "leaf_dark")
		"tall_grass", "tall_grass_dry":
			for i in 5:
				k.tuft(Vector3(k.rng.randf_range(-0.32, 0.32), 0, k.rng.randf_range(-0.32, 0.32)), k.rng.randf_range(0.42, 0.62), 6, "grass" if id == "tall_grass" else "leaf_gold")
		"ivy": _ivy_wall(k)
		"chest": _chest(k)
		"sprinkler": _sprinkler(k)
		"composter": _composter(k)
		"jam_pot": _jam_pot(k)
		"beehive": _beehive(k)
		"cold_frame": _cold_frame(k)
		"lamp": _lamp(k)
		"path":
			for p: Array in [[-0.24, -0.22, 0.26], [0.25, -0.20, 0.25], [-0.20, 0.25, 0.25], [0.26, 0.24, 0.27], [0.02, 0.02, 0.16]]:
				var poly := PackedVector2Array()
				for i in 7:
					poly.append(Vector2.from_angle(TAU * i / 7) * p[2] * k.rng.randf_range(0.85, 1.08))
				k.prism(poly, 0.06, 0.015, "granite", MeshKit.at(Vector3(p[0], 0.01, p[1]), Vector3(-90, 0, 0)), PackedByteArray(), Vector3.ONE, 0.5)
		"fence":
			for x: float in [-0.5, 0.0, 0.5]:
				k.beam(Vector3(x * 0.84, 0, 0), Vector3(x * 0.84, 0.62 + 0.03 * absf(x), 0), 0.10, 0.07, "wood")
			for y: float in [0.24, 0.46]:
				k.beam(Vector3(-0.5, y, 0.05), Vector3(0.5, y, 0.05), 0.07, 0.04, "wood_dark")
		"soil", "soil_wet":
			var m := "soil_rich" if id == "soil" else "soil_wet"
			k.box(Vector3(1.0, 0.05, 0.98), m, MeshKit.at(Vector3(0, 0.0, 0)), 0.02, 0.5)
			for r in 3:
				k.prism(PackedVector2Array([Vector2(-0.16, 0), Vector2(0.16, 0), Vector2(0.09, 0.075), Vector2(-0.09, 0.075)]), 1.0, 0.012, m, Transform3D(Basis(Vector3.UP, PI * 0.5), Vector3(0, 0.02, -0.32 + r * 0.32)), PackedByteArray(), Vector3.ONE, 0.5, 0.006)
			for i in 6:
				k.rock(k.rng.randf_range(0.025, 0.045), Vector3(k.rng.randf_range(-0.4, 0.4), 0.05, k.rng.randf_range(-0.4, 0.4)), m)
		"crop_dead":
			for i in 6:
				var a := TAU * i / 6
				k.blade(Vector3(0, 0.05, 0), Vector3(cos(a), 0.7, sin(a)), 0.30, 0.03, 0.26, "leather", 0.4, 0.6)
		"hen": _hen(k)
		"goat": _goat(k)
		"trough":
			k.box(Vector3(1.5, 0.28, 0.42), "wood_dark", MeshKit.at(Vector3(0, 0.22, 0)), 0.03)
			k.box(Vector3(1.38, 0.05, 0.30), "cloth_gold", MeshKit.at(Vector3(0, 0.35, 0)), 0.01, 0.6)
			for x: float in [-0.6, 0.6]:
				k.beam(Vector3(x, 0, -0.16), Vector3(x, 0.2, -0.16), 0.08, 0.08, "wood")
				k.beam(Vector3(x, 0, 0.16), Vector3(x, 0.2, 0.16), 0.08, 0.08, "wood")
			for i in 9:
				k.tuft(Vector3(-0.6 + i * 0.15, 0.36, 0.0), 0.14, 5, "leaf_gold")
		"tractor":
			FarmItems._tractor(k.group(Vector3.ZERO, Vector3(0, -90, 0), "Turned"))
		"crate": _crate(k)
		"heap_0", "heap_1", "heap_2": _heap(k, ["copper", "steel", "brass"][int(id.right(1))])
		"lever": _lever(k)
		"bulb_on", "bulb_off":
			k.cyl(0.10, 0.10, "iron", MeshKit.at(Vector3(0, 0.05, 0)), 16, 0.012)
			k.lathe([Vector2(0, 0), Vector2(0.10, 0), Vector2(0.15, 0.12), Vector2(0.11, 0.24), Vector2(0, 0.28)], "amber_on" if id == "bulb_on" else "lens_red", MeshKit.at(Vector3(0, 0.10, 0)), 18, 0.01)
			for i in 4:
				k.ring(0.13, 0.010, "iron", MeshKit.at(Vector3(0, 0.22, 0), Vector3(90, i * 45, 0)), 18, 0.4)
		"hatch_shut", "hatch_open": _hatch(k, id == "hatch_open")
		"stairs":
			for i in 5:
				k.box(Vector3(0.95, 0.20, 0.24), "granite", MeshKit.at(Vector3(0, 0.10 + i * 0.20, -i * 0.22)), 0.02)
			for s: float in [-1.0, 1.0]:
				k.rod(Vector3(0.50 * s, 0.0, 0.10), Vector3(0.50 * s, 0.75, 0.10), 0.030, "iron")
				k.rod(Vector3(0.50 * s, 0.75, 0.10), Vector3(0.50 * s, 1.60, -0.90), 0.030, "iron")
		"special_5", "special_10", "special_15": _special(k, int(id.trim_prefix("special_")))
		"wall_0", "wall_1", "wall_2": _works_wall(k, int(id.right(1)))
		"edge_0", "edge_1", "edge_2": _works_edge(k, int(id.right(1)))
		"reeds":
			for i in 9:
				var b := Vector3(k.rng.randf_range(-0.34, 0.34), -0.05, k.rng.randf_range(-0.26, 0.26))
				var h := k.rng.randf_range(0.55, 0.95)
				if i % 3 == 0:
					k.rod(b, b + Vector3(0.03, h, 0), 0.012, "leaf_dark", 1.0, 0.6)
					k.ball(Vector3(0.032, 0.11, 0.032), "leather", MeshKit.at(b + Vector3(0.03, h, 0)), 0, 0, 0.8)
				else:
					k.blade(b, Vector3(k.rng.randf_range(-0.3, 0.3), 1, k.rng.randf_range(-0.2, 0.2)), h, 0.035, 0.07, "leaf" if i % 2 else "grass", 0.3, 0.7)
		"lily":
			for p: Array in [[0.0, 0.0, 0.26], [0.34, 0.20, 0.18], [-0.28, 0.26, 0.15]]:
				var lp := PackedVector2Array([Vector2.ZERO])
				for i in 13:
					lp.append(Vector2.from_angle(0.35 + (TAU - 0.7) * i / 12) * p[2])
				k.prism(lp, 0.025, 0.005, "leaf", MeshKit.at(Vector3(p[0], 0, p[1]), Vector3(-90, 0, k.rng.randf() * 360)), PackedByteArray(), Vector3.ONE, 0.6)
			for i in 9:
				var a := TAU * i / 9
				k.blade(Vector3(0.02, 0.02, 0), Vector3(cos(a), 0.9, sin(a)), 0.15, 0.038, 0.02, "petal_pink", 0.5, 0.5)
		"boulder_0", "boulder_1":
			k.rock(1.05, Vector3(0, 0.30, 0), "granite")
			k.rock(0.70, Vector3(0.75, 0.10, 0.30), "granite")
			k.rock(0.55, Vector3(-0.70, 0.05, 0.42), "stone")
			k.ball(Vector3(0.72, 0.16, 0.60), "turf", MeshKit.at(Vector3(0, 0.84, 0)), 9, 0.16)
			if id == "boulder_1":
				k.tuft(Vector3(0.2, 0.95, 0.1), 0.34, 7)
				k.tuft(Vector3(-0.3, 0.92, 0.2), 0.26, 6)
		"bush":
			k.ball(Vector3(0.44, 0.34, 0.40), "leaf_dark", MeshKit.at(Vector3(0, 0.26, 0)), 7, 0.16)
			_leafy(k, Vector3(0, 0.28, 0), Vector3(0.40, 0.32, 0.38), 46, ["leaf", "leaf_dark"], 0.17)
		"stall": _stall(k)
		"feast_table": _long_table(k, false)
		"fair_table": _long_table(k, true)
		"bunting": _bunting(k)
		"bunting_pole": k.rod(Vector3.ZERO, Vector3(0, 2.7, 0), 0.035, "wood_dark")
		"lantern":
			k.rod(Vector3.ZERO, Vector3(0, 1.9, 0), 0.030, "wood_dark")
			k.rod(Vector3(0, 1.85, 0), Vector3(0.34, 1.85, 0), 0.022, "wood_dark")
			k.lathe([Vector2(0, -0.16), Vector2(0.09, -0.16), Vector2(0.17, 0), Vector2(0.09, 0.16), Vector2(0, 0.16)], "window_on", MeshKit.at(Vector3(0.34, 1.58, 0)), 12, 0.01)
			k.cyl(0.10, 0.035, "red", MeshKit.at(Vector3(0.34, 1.755, 0)), 12, 0.006)
			k.cyl(0.10, 0.035, "red", MeshKit.at(Vector3(0.34, 1.405, 0)), 12, 0.006)
		"robin": _robin(k)
		"butterfly":
			k.ball(Vector3(0.012, 0.012, 0.045), "black", Transform3D.IDENTITY, 0, 0, 0.4)
			for s: float in [-1.0, 1.0]:
				var w := k.group(Vector3.ZERO, Vector3.ZERO, "WingL" if s > 0 else "WingR")
				w.blade(Vector3.ZERO, Vector3(s, 0.05, 0.35), 0.13, 0.055, 0.0, "petal", 0.6, 0.5)
				w.blade(Vector3.ZERO, Vector3(s, 0.05, -0.5), 0.10, 0.045, 0.0, "petal_pink", 0.6, 0.5)
		"parcel_hidden":
			k.box(Vector3(0.24, 0.03, 0.32), "cream", MeshKit.at(Vector3(0, 0.06, 0), Vector3(18, 25, 0)), 0.005)
			k.box(Vector3(0.16, 0.035, 0.14), "red", MeshKit.at(Vector3(0, 0.064, 0), Vector3(18, 25, 0)), 0.005, 0.4)
			k.tuft(Vector3(0.05, 0, -0.16), 0.24, 6)
		"float":
			k.ball(Vector3.ONE * 0.085, "red", MeshKit.at(Vector3.ZERO))
			k.ball(Vector3(0.062, 0.04, 0.062), "cream", MeshKit.at(Vector3(0, 0.07, 0)), 0, 0, 0.5)
		"tidy_bot": Folk._tidy_bot(k)
		"shop_bot": Folk.shopkeeper(k, true)
		"pile":
			k.box(Vector3(0.50, 0.34, 0.40), "card", MeshKit.at(Vector3(0, 0.17, 0), Vector3(0, 12, 0)), 0.014)
			k.box(Vector3(0.52, 0.06, 0.12), "mint", MeshKit.at(Vector3(0, 0.32, 0), Vector3(0, 12, 0)), 0.006, 0.5)
			k.box(Vector3(0.26, 0.20, 0.24), "card", MeshKit.at(Vector3(0.10, 0.44, 0.02), Vector3(0, -20, 0)), 0.012)
		"petal_patch":
			for i in 7:
				k.flower(Vector3(k.rng.randf_range(-0.4, 0.4), 0, k.rng.randf_range(-0.4, 0.4)), k.rng.randf_range(0.16, 0.28), ["petal", "petal_pink", "cloth_cream", "cloth_plum"][i % 4], 7, 0.055)
		"puff": k.ball(Vector3.ONE * 0.20, "cloth_cream", Transform3D.IDENTITY, 5, 0.14, 0.8)
		"spark": k.ball(Vector3.ONE * 0.05, "window_on", Transform3D.IDENTITY, 0, 0, 0.0)
		"tuft_0", "tuft_1", "tuft_2", "tuft_3":
			var c: String = ["grass", "leaf", "leaf_gold", "snow"][int(id.right(1))]
			for i in 5:
				var a := TAU * i / 5 + 0.3
				k.blade(Vector3(cos(a) * 0.05, 0, sin(a) * 0.05), Vector3(cos(a) * 0.5, 1, sin(a) * 0.5), 0.17 + 0.05 * (i % 2), 0.022, 0.03, c, 0.35, 0.35)
		"marker":
			k.lathe([Vector2(0, -0.20), Vector2(0.10, 0.02), Vector2(0.13, 0.20), Vector2(0.09, 0.30), Vector2(0, 0.33)], "amber_on", Transform3D.IDENTITY, 14, 0.01)
			k.ball(Vector3.ONE * 0.055, "amber_on", MeshKit.at(Vector3(0, -0.34, 0)), 0, 0, 0.8)
		_: push_error("Unknown prop: %s" % id)


static func _leafy(k: MeshKit, c: Vector3, r: Vector3, n: int, cols: Array, size: float, low := -0.55) -> void:
	for i in n:
		var v := lerpf(low, 1.0, (i + 0.5) / n)
		var a := i * 2.39996
		var d := Vector3(cos(a) * sqrt(maxf(0.0, 1.0 - v * v)), v, sin(a) * sqrt(maxf(0.0, 1.0 - v * v)))
		k.blade(c + d * r, d + Vector3(0, 0.05, 0), size, size * 0.36, size * 0.55, cols[i % cols.size()], 0.5, 0.45)


static func _tree(k: MeshKit, s: int) -> void:
	k.tube(MeshKit.smooth_path([Vector3(0, -0.05, 0), Vector3(0.05, 0.50, 0.02), Vector3(-0.05, 1.00, 0), Vector3(0.02, 1.45, 0)]), 0.17, "wood_dark", 0.55, 12)
	for i in 4:
		var a := TAU * i / 4 + 0.4
		k.tube(MeshKit.smooth_path([Vector3(cos(a) * 0.10, 0.12, sin(a) * 0.10), Vector3(cos(a) * 0.22, 0.04, sin(a) * 0.22), Vector3(cos(a) * 0.36, -0.03, sin(a) * 0.36)]), 0.07, "wood_dark", 0.4, 8, false, 0.8)
	var crown := [Vector3(0.52, 1.72, 0.14), Vector3(-0.52, 1.80, 0.10), Vector3(0.04, 2.34, -0.06), Vector3(0.06, 1.74, 0.46), Vector3(-0.04, 1.84, -0.44)]
	for c: Vector3 in crown:
		k.tube(MeshKit.smooth_path([Vector3(0, 1.05, 0), Vector3(c.x * 0.45, 1.36, c.z * 0.45), c]), 0.07, "wood_dark", 0.45, 8)
		if s == 3:
			for j in 3:
				var d := Vector3(c.x + cos(j * 2.1) * 0.4, 0.45, c.z + sin(j * 2.1) * 0.4).normalized()
				k.rod(c, c + d * 0.42, 0.024, "wood_dark", 0.4, 0.8)
				k.ball(Vector3(0.10, 0.045, 0.10), "snow", MeshKit.at(c + d * 0.30 + Vector3(0, 0.04, 0)), 0, 0, 0.6)
			k.ball(Vector3(0.20, 0.09, 0.20), "snow", MeshKit.at(c + Vector3(0, 0.07, 0)), 0, 0, 0.8)
			continue
		var inner: String = ["leaf_dark", "leaf_dark", "leaf_red"][s]
		k.ball(Vector3(0.44, 0.36, 0.44), inner, MeshKit.at(c, Vector3(0, k.rng.randf() * 360, 0)), 7, 0.15, 0.9)
		_leafy(k, c, Vector3(0.40, 0.33, 0.40), 34, [["leaf", "blossom", "leaf", "leaf_dark"], ["leaf", "leaf_dark", "leaf"], ["leaf_gold", "leaf_red", "leaf_gold"]][s], 0.25)


static func _pine(k: MeshKit, s: int) -> void:
	k.tube(PackedVector3Array([Vector3(0, -0.05, 0), Vector3(0, 0.8, 0)]), 0.15, "wood_dark", 0.8, 10)
	for t in 4:
		var y := 0.55 + t * 0.55
		var r := 0.86 - t * 0.185
		k.lathe([Vector2(0, y), Vector2(r * 0.72, y + 0.05), Vector2(r * 0.30, y + 0.55), Vector2(0, y + 0.70)], "leaf_pine", Transform3D.IDENTITY, 14, 0.0, 0.9)
		var n := 13 - t * 2
		for i in n:
			var a := TAU * (i + 0.5 * (t % 2)) / n
			k.blade(Vector3(cos(a) * r * 0.25, y + 0.50, sin(a) * r * 0.25), Vector3(cos(a), -0.52, sin(a)), r * 0.92, r * 0.20, 0.03, "leaf_pine" if i % 3 else "leaf_dark", 0.6, 0.6)
			if s == 3 and i % 2 == 0:
				k.ball(Vector3(0.13, 0.05, 0.13) * (1.1 - t * 0.15), "snow", MeshKit.at(Vector3(cos(a) * r * 0.80, y + 0.14, sin(a) * r * 0.80), Vector3(0, 0, 0)), 0, 0, 0.6)
	if s == 3:
		k.ball(Vector3(0.12, 0.12, 0.12), "snow", MeshKit.at(Vector3(0, 2.82, 0)), 0, 0, 0.8)


# Buildings --------------------------------------------------------------------

const HOUSES := {
	"cottage": {"wall": "plaster", "roof": "wood_teal", "door": "red", "h": 1.45, "rh": 0.95},
	"bakery": {"wall": "plaster", "roof": "red", "door": "wood_teal", "h": 1.50, "rh": 0.95},
	"workshop": {"wall": "wood", "roof": "roof_moss", "door": "wood_dark", "h": 1.50, "rh": 0.85},
	"forge": {"wall": "granite", "roof": "roof_slate", "door": "wood_dark", "h": 1.45, "rh": 0.85},
	"kitchen": {"wall": "plaster", "roof": "orange", "door": "wood_teal", "h": 1.50, "rh": 0.95},
	"library": {"wall": "brick", "roof": "roof_slate", "door": "wood", "h": 1.75, "rh": 1.05},
	"garden": {"wall": "pane", "roof": "pane", "door": "wood_teal", "h": 1.40, "rh": 0.80},
	"boathouse": {"wall": "wood_teal", "roof": "wood_dark", "door": "wood", "h": 1.45, "rh": 0.90},
}


static func _house(k: MeshKit, id: String, ruin: bool) -> void:
	var o: Dictionary = HOUSES[id]
	var w := 3.3
	var d := 2.2
	var h: float = o.h
	var rh: float = o.rh
	var f := d * 0.5
	if id == "garden":
		_glasshouse(k, w, d, h, rh, ruin)
		return
	Places._gable(k, w, d, h, rh, o.wall)
	# Footing, corner posts, sill beam.
	for i in 13:
		k.box(Vector3(w / 13 + 0.01, 0.24, 0.12), "granite" if o.wall != "granite" else "stone", MeshKit.at(Vector3(-w * 0.5 + w * (i + 0.5) / 13, 0.11, f + 0.03)), 0.03, 0.6)
	for i in 8:
		k.box(Vector3(0.12, 0.24, d / 8 + 0.01), "granite" if o.wall != "granite" else "stone", MeshKit.at(Vector3(w * 0.5 + 0.03, 0.11, -f + d * (i + 0.5) / 8)), 0.03, 0.6)
	for x: float in [-1.0, 1.0]:
		k.beam(Vector3(w * 0.5 * x, 0.2, f + 0.01), Vector3(w * 0.5 * x, h + 0.02, f + 0.01), 0.12, 0.12, "wood_dark")
	k.beam(Vector3(w * 0.5, 0.2, -f), Vector3(w * 0.5, h, -f), 0.12, 0.12, "wood_dark")
	k.beam(Vector3(w * 0.5 + 0.01, h, -f), Vector3(w * 0.5 + 0.01, h, f), 0.11, 0.10, "wood_dark")
	k.beam(Vector3(w * 0.5 + 0.01, h, 0), Vector3(w * 0.5 + 0.01, h + rh * 0.9, 0), 0.09, 0.09, "wood_dark")
	if o.wall in ["wood", "wood_teal"]:
		for i in 14:
			k.box(Vector3(0.03, h - 0.1, 0.03), "wood_dark", MeshKit.at(Vector3(-w * 0.5 + w * i / 13.0, h * 0.5, f + 0.008)), 0.005, 0.4)
	Places._roof(k, w, d, h, rh, o.roof, 6, 0.20, 0.34 if ruin else 0.0)
	# Door, one tile left of centre.
	var dx := -0.5
	k.box(Vector3(0.62, 1.10, 0.07), "wood_dark" if ruin else o.door, MeshKit.at(Vector3(dx, 0.57, f + 0.04)), 0.018)
	for s: float in [-1.0, 1.0]:
		k.box(Vector3(0.09, 1.20, 0.11), "wood_dark", MeshKit.at(Vector3(dx + 0.35 * s, 0.60, f + 0.05)), 0.016, 0.8)
	k.box(Vector3(0.84, 0.10, 0.12), "wood_dark", MeshKit.at(Vector3(dx, 1.21, f + 0.05)), 0.016, 0.8)
	k.box(Vector3(0.80, 0.07, 0.34), "granite", MeshKit.at(Vector3(dx, 0.03, f + 0.24)), 0.02)
	if ruin:
		for i in 2:
			k.box(Vector3(0.90, 0.12, 0.04), "wood", MeshKit.at(Vector3(dx, 0.45 + i * 0.38, f + 0.11), Vector3(0, 0, -14 + i * 26)), 0.012)
	else:
		k.ball(Vector3.ONE * 0.035, "brass", MeshKit.at(Vector3(dx + 0.20, 0.56, f + 0.095)), 0, 0, 0.7)
		k.box(Vector3(0.30, 0.26, 0.02), "window_on", MeshKit.at(Vector3(dx, 0.84, f + 0.08)), 0.006, 0.7)
	var glass_frame := "wood" if o.wall != "wood" else "cream"
	for win: Array in ([[0.72, 0.84, 0.78, 0.56, 3], [-1.28, 0.84, 0.42, 0.50, 2]] if id != "library" else [[0.50, 0.98, 0.42, 1.05, 2], [1.12, 0.98, 0.42, 1.05, 2], [-1.28, 0.98, 0.42, 1.05, 2]]):
		var xf := MeshKit.at(Vector3(win[0], win[1], f + 0.02))
		Places._window(k, xf, win[2], win[3], not ruin, glass_frame, win[4])
		if ruin:
			k.box(Vector3(win[2] + 0.22, 0.12, 0.04), "wood", xf * MeshKit.at(Vector3(0, 0.02, 0.08), Vector3(0, 0, 11)), 0.012)
	Places._window(k, MeshKit.at(Vector3(w * 0.5 + 0.02, 0.84, 0.10), Vector3(0, 90, 0)), 0.66, 0.52, not ruin, glass_frame)
	if ruin:
		Places._ivy(k, [Vector3(1.66, 0.02, f + 0.10), Vector3(1.60, 0.60, f + 0.10), Vector3(1.40, 1.20, f + 0.12), Vector3(0.90, 1.50, f + 0.16), Vector3(0.30, 1.58, f + 0.14)], 0.20)
		Places._ivy(k, [Vector3(w * 0.5 + 0.10, 0.02, -0.7), Vector3(w * 0.5 + 0.10, 0.8, -0.6), Vector3(w * 0.5 + 0.12, 1.5, -0.3)], 0.20)
		for i in 6:
			k.box(Vector3(0.24, 0.05, 0.30), o.roof, MeshKit.at(Vector3(k.rng.randf_range(0.1, 1.5), 0.03, f + k.rng.randf_range(0.25, 0.65)), Vector3(k.rng.randf_range(-12, 12), k.rng.randf() * 360, 0)), 0.012, 0.7)
		k.tuft(Vector3(-1.2, 0, f + 0.3), 0.40, 8)
		k.tuft(Vector3(1.0, 0, f + 0.35), 0.34, 7)
		return
	match id:
		"cottage": _dress_cottage(k, w, f, h, rh)
		"bakery": _dress_bakery(k, w, f, h, rh)
		"workshop": _dress_workshop(k, w, f, h)
		"forge": _dress_forge(k, w, f, h, rh)
		"kitchen": _dress_kitchen(k, w, f, h, rh)
		"library": _dress_library(k, w, f, h)
		"boathouse": _dress_boathouse(k, w, f)


static func _chimney(k: MeshKit, x: float, z: float, y: float, size: float, mat: String) -> void:
	k.box(Vector3(size, 1.3, size), mat, MeshKit.at(Vector3(x, y, z)), 0.02)
	k.box(Vector3(size + 0.12, 0.11, size + 0.12), "granite", MeshKit.at(Vector3(x, y + 0.66, z)), 0.02)
	var s := Node3D.new()
	s.name = "Smoke"
	s.position = Vector3(x, y + 0.80, z)
	k.root.add_child(s)


static func _flower_box(k: MeshKit, p: Vector3, w: float) -> void:
	k.box(Vector3(w, 0.13, 0.18), "wood_dark", MeshKit.at(p), 0.016)
	for i in int(w / 0.13):
		k.flower(p + Vector3(-w * 0.5 + 0.08 + i * 0.13, 0.05, 0.0), 0.15 + 0.04 * (i % 2), ["petal", "petal_pink", "cloth_cream"][i % 3], 6, 0.05)


static func _awning(k: MeshKit, x: float, y: float, z: float, w: float, a: String, b: String) -> void:
	var n := int(w / 0.15)
	for i in n:
		var c := a if i % 2 == 0 else b
		var px := x - w * 0.5 + (i + 0.5) * w / n
		k.box(Vector3(w / n, 0.03, 0.50), c, MeshKit.at(Vector3(px, y, z + 0.22), Vector3(27, 0, 0)), 0.008, 0.6)
		k.box(Vector3(w / n, 0.10, 0.025), c, MeshKit.at(Vector3(px, y - 0.165, z + 0.445)), 0.010, 0.6)


static func _hanging_sign(k: MeshKit, x: float, z: float) -> Transform3D:
	k.rod(Vector3(x, 1.50, z), Vector3(x, 1.50, z + 0.62), 0.024, "iron")
	for dz: float in [0.20, 0.52]:
		k.rod(Vector3(x, 1.50, z + dz), Vector3(x, 1.36, z + dz), 0.010, "iron", 1.0, 0.6)
	var xf := MeshKit.at(Vector3(x, 1.16, z + 0.36), Vector3(0, 66, 0))
	k.cyl(0.21, 0.05, "wood_dark", xf * MeshKit.at(Vector3.ZERO, Vector3(90, 0, 0)), 24, 0.012)
	return xf


static func _dress_cottage(k: MeshKit, w: float, f: float, h: float, rh: float) -> void:
	_chimney(k, 1.0, -0.35, h + rh + 0.05, 0.42, "brick")
	_flower_box(k, Vector3(0.72, 0.50, f + 0.12), 0.86)
	Places._ivy(k, [Vector3(1.62, 0.02, f + 0.08), Vector3(1.58, 0.62, f + 0.08), Vector3(1.30, 1.20, f + 0.10), Vector3(0.70, 1.36, f + 0.12)], 0.16)
	k.box(Vector3(0.30, 0.22, 0.22), "red", MeshKit.at(Vector3(-1.25, 0.98, f + 0.80)), 0.03)
	k.beam(Vector3(-1.25, 0, f + 0.80), Vector3(-1.25, 0.88, f + 0.80), 0.08, 0.08, "wood")


static func _dress_bakery(k: MeshKit, w: float, f: float, h: float, rh: float) -> void:
	_chimney(k, -0.85, -0.38, h + rh + 0.10, 0.50, "brick")
	_awning(k, 0.72, 1.32, f, 1.10, "red", "cream")
	k.box(Vector3(1.04, 0.05, 0.26), "wood", MeshKit.at(Vector3(0.72, 0.50, f + 0.14)), 0.014)
	for i in 6:
		k.ball(Vector3(0.080, 0.065, 0.085), "crust", MeshKit.at(Vector3(0.30 + i * 0.165, 0.585, f + 0.15), Vector3(0, 30, 0)))
	var s := _hanging_sign(k, -1.40, f)
	k.ball(Vector3(0.14, 0.085, 0.04), "crust", s * MeshKit.at(Vector3(0, 0, 0.03), Vector3(0, 0, 20)), 0, 0, 0.8)
	for p: Array in [[1.90, 0.18, 0.50, 0.21], [1.95, 0.16, 0.05, 0.18]]:
		k.ball(Vector3(p[3], p[3] * 1.05, p[3]), "cloth_cream", MeshKit.at(Vector3(p[0], p[1], p[2])), 5, 0.08)
		k.ring(0.055, 0.014, "red", MeshKit.at(Vector3(p[0], p[1] + p[3] * 0.97, p[2])), 14, 0.5)


static func _dress_workshop(k: MeshKit, w: float, f: float, _h: float) -> void:
	# Timber stack along the side, sawhorse out front, big saw over the door.
	for r in 3:
		for i in 4 - r:
			k.box(Vector3(0.20, 0.13, 1.7), "wood" if (i + r) % 2 else "crust", MeshKit.at(Vector3(1.88 + (i + r * 0.5) * 0.0, 0.08 + r * 0.14, -0.1) + Vector3(0, 0, 0) + Vector3(-0.03 + i * 0.0, 0, 0)), 0.014)
	for x: float in [0.45, 1.25]:
		k.beam(Vector3(x - 0.10, 0, f + 0.62), Vector3(x, 0.50, f + 0.55), 0.06, 0.05, "wood_dark")
		k.beam(Vector3(x + 0.10, 0, f + 0.42), Vector3(x, 0.50, f + 0.50), 0.06, 0.05, "wood_dark")
	k.box(Vector3(1.30, 0.08, 0.20), "crust", MeshKit.at(Vector3(0.85, 0.55, f + 0.52), Vector3(0, 2, 0)), 0.014)
	var s := _hanging_sign(k, -1.40, f)
	k.prism(PackedVector2Array([Vector2(-0.14, 0.04), Vector2(0.13, 0.07), Vector2(0.13, -0.03), Vector2(-0.14, -0.04)]), 0.02, 0.004, "steel", s * MeshKit.at(Vector3(0, 0, 0.04)))
	k.box(Vector3(0.08, 0.13, 0.03), "red", s * MeshKit.at(Vector3(0.13, 0.02, 0.04)), 0.01, 0.7)


static func _dress_forge(k: MeshKit, w: float, f: float, h: float, rh: float) -> void:
	_chimney(k, 0.9, -0.25, h + rh + 0.15, 0.62, "granite")
	Folk._anvil(k.group(Vector3(0.95, 0, f + 0.55), Vector3(0, -16, 0), "Anvil"))
	# Open hearth in place of the wide window.
	k.box(Vector3(0.82, 0.70, 0.10), "black", MeshKit.at(Vector3(0.72, 0.82, f + 0.05)), 0.02)
	k.box(Vector3(0.66, 0.16, 0.06), "window_on", MeshKit.at(Vector3(0.72, 0.56, f + 0.10)), 0.01, 0.5)
	for i in 6:
		k.blade(Vector3(0.45 + i * 0.11, 0.56, f + 0.11), Vector3(0.1 * (i % 3 - 1), 1, 0.1), 0.24 + 0.08 * (i % 2), 0.05, 0.0, "petal" if i % 2 else "leaf_red", 0.35, 0.5)
	var s := _hanging_sign(k, -1.40, f)
	k.box(Vector3(0.18, 0.09, 0.04), "steel", s * MeshKit.at(Vector3(0, 0.05, 0.04)), 0.012, 0.7)
	k.rod(s * Vector3(0, 0.04, 0.045), s * Vector3(0, -0.14, 0.045), 0.016, "wood", 1.0, 0.6)
	for i in 3:
		k.ring(0.17, 0.028, "iron", MeshKit.at(Vector3(1.92, 0.10 + i * 0.05, 0.4), Vector3(0, 0, i * 5)), 22)


static func _dress_kitchen(k: MeshKit, w: float, f: float, h: float, rh: float) -> void:
	_chimney(k, -0.9, -0.35, h + rh + 0.05, 0.46, "brick")
	_awning(k, 0.72, 1.34, f, 1.10, "orange", "cream")
	_flower_box(k, Vector3(-1.28, 0.52, f + 0.12), 0.50)
	var s := _hanging_sign(k, -1.40, f)
	k.lathe([Vector2(0, -0.05), Vector2(0.10, -0.05), Vector2(0.12, 0.05), Vector2(0, 0.05)], "copper", s * MeshKit.at(Vector3(0, -0.01, 0.05)), 18, 0.006, 0.7)
	for i in 2:
		k.ball(Vector3.ONE * 0.10, ["tomato_purple", "pumpkin"][i], MeshKit.at(Vector3(1.90, 0.34, 0.2 - i * 0.3)), 5, 0.1)
	k.box(Vector3(0.42, 0.26, 0.90), "wood", MeshKit.at(Vector3(1.90, 0.13, 0.05)), 0.02)


static func _dress_library(k: MeshKit, w: float, f: float, h: float) -> void:
	var c := MeshKit.at(Vector3(-0.5, h + 0.02, f + 0.24), Vector3(64, 0, 0))
	k.cyl(0.24, 0.07, "brass", c, 26, 0.012)
	k.cyl(0.19, 0.02, "cream", c * MeshKit.at(Vector3(0, 0.035, 0)), 24, 0.003)
	k.box(Vector3(0.02, 0.01, 0.13), "black", c * MeshKit.at(Vector3(0, 0.05, -0.05)), 0.002, 0.0)
	k.box(Vector3(0.09, 0.01, 0.02), "black", c * MeshKit.at(Vector3(0.04, 0.05, 0)), 0.002, 0.0)
	# Returns trolley.
	k.box(Vector3(0.62, 0.05, 0.28), "wood", MeshKit.at(Vector3(1.0, 0.30, f + 0.50)), 0.012)
	k.box(Vector3(0.62, 0.05, 0.28), "wood", MeshKit.at(Vector3(1.0, 0.64, f + 0.50)), 0.012)
	for s: float in [-1.0, 1.0]:
		k.box(Vector3(0.05, 0.78, 0.28), "wood_dark", MeshKit.at(Vector3(1.0 + 0.32 * s, 0.42, f + 0.50)), 0.012)
	for i in 7:
		for y: float in [0.33, 0.67]:
			k.box(Vector3(0.055, 0.20 + 0.03 * (i % 3), 0.18), ["cloth_red", "cloth_teal", "cloth_gold", "cloth_navy", "cloth_plum"][(i + int(y * 10)) % 5], MeshKit.at(Vector3(0.76 + i * 0.078, y + 0.11, f + 0.50), Vector3(0, 0, -6 if i == 6 else 0)), 0.006, 0.6)


static func _dress_boathouse(k: MeshKit, w: float, f: float) -> void:
	# Upturned rowing boat, net, oars.
	var hull := [Vector3(0.10, 0.34, f + 0.55), Vector3(0.55, 0.42, f + 0.55), Vector3(1.10, 0.42, f + 0.55), Vector3(1.55, 0.34, f + 0.55)]
	k.ball(Vector3(0.85, 0.34, 0.30), "blue", MeshKit.at(Vector3(0.84, 0.18, f + 0.55)))
	k.beam(hull[0] + Vector3(0, 0.02, 0), hull[3] + Vector3(0, 0.02, 0), 0.05, 0.05, "cream")
	k.ring(0.62, 0.030, "cream", Transform3D(Basis.from_scale(Vector3(1.28, 1, 0.47)), Vector3(0.84, 0.16, f + 0.55)), 30, 0.7)
	for i in 2:
		k.rod(Vector3(1.82 + i * 0.10, 0.02, f - 0.1), Vector3(1.74 + i * 0.06, 1.55, f - 0.55), 0.022, "wood")
		k.ball(Vector3(0.07, 0.17, 0.025), "red", MeshKit.at(Vector3(1.73 + i * 0.06, 1.66, f - 0.58), Vector3(-16, 30, 0)))
	var s := _hanging_sign(k, -1.40, f)
	Places._fish(k, s * MeshKit.at(Vector3(0.03, 0, 0.05)), 0.42, "steel")


static func _glasshouse(k: MeshKit, w: float, d: float, h: float, rh: float, ruin: bool) -> void:
	var f := d * 0.5
	k.box(Vector3(w, 0.42, d), "brick", MeshKit.at(Vector3(0, 0.21, 0)), 0.03, 1.1)
	k.box(Vector3(w + 0.08, 0.07, d + 0.08), "wood_teal", MeshKit.at(Vector3(0, 0.44, 0)), 0.014)
	# Planting inside, seen through the panes.
	for i in 12:
		var p := Vector3(-1.35 + (i % 6) * 0.54, 0.46, -0.45 + (i / 6) * 0.75)
		if ruin:
			k.tuft(p, 0.34, 6, "moss")
		elif i % 3 == 0:
			k.flower(p, 0.62, "petal_pink", 9, 0.12)
		elif i % 3 == 1:
			k.lettuce(p, 0.24)
		else:
			k.flower(p, 0.50, "petal", 9, 0.11)
	for i in 7:
		var x := -w * 0.5 + w * i / 6.0
		k.beam(Vector3(x, 0.44, f), Vector3(x, h, f), 0.06, 0.06, "wood_teal")
		k.beam(Vector3(x, 0.44, -f), Vector3(x, h, -f), 0.06, 0.06, "wood_teal")
		k.beam(Vector3(x, h, f), Vector3(x, h + rh, 0), 0.06, 0.06, "wood_teal")
		k.beam(Vector3(x, h, -f), Vector3(x, h + rh, 0), 0.06, 0.06, "wood_teal")
	for z: float in [-f, f]:
		k.beam(Vector3(-w * 0.5 - 0.05, h, z), Vector3(w * 0.5 + 0.05, h, z), 0.08, 0.08, "wood_teal")
	k.beam(Vector3(-w * 0.5 - 0.1, h + rh, 0), Vector3(w * 0.5 + 0.1, h + rh, 0), 0.10, 0.10, "wood_teal")
	for z: float in [-0.5, 0.0, 0.5]:
		k.beam(Vector3(w * 0.5, 0.44, z), Vector3(w * 0.5, h + rh * (1.0 - absf(z) / f) - 0.03, z), 0.06, 0.06, "wood_teal")
	k.beam(Vector3(w * 0.5, h, -f), Vector3(w * 0.5, h, f), 0.07, 0.07, "wood_teal")
	var slope := Vector2(f, rh).length()
	var ang := atan2(rh, f)
	for i in 6:
		var x := -w * 0.5 + w * (i + 0.5) / 6.0
		if not (ruin and i in [1, 4]):
			k.box(Vector3(w / 6 - 0.06, h - 0.46, 0.012), "pane" if i != 2 else "glass", MeshKit.at(Vector3(x, (h + 0.44) * 0.5, f)), 0.002)
		if not (ruin and i in [0, 3, 5]):
			k.box(Vector3(w / 6 - 0.06, 0.012, slope - 0.06), "pane", Transform3D(Basis(Vector3.RIGHT, ang), Vector3(x, h + rh * 0.5, f * 0.5)), 0.002)
	k.box(Vector3(0.012, h - 0.46, d - 0.1), "pane", MeshKit.at(Vector3(w * 0.5, (h + 0.44) * 0.5, 0)), 0.002)
	# Door and the pots outside it.
	k.box(Vector3(0.62, 1.16, 0.07), "wood_teal" if not ruin else "wood_dark", MeshKit.at(Vector3(-0.5, 0.60, f + 0.05)), 0.018)
	k.box(Vector3(0.42, 0.62, 0.03), "glass" if ruin else "window_on", MeshKit.at(Vector3(-0.5, 0.80, f + 0.085)), 0.006, 0.6)
	if ruin:
		Places._ivy(k, [Vector3(1.68, 0.02, f + 0.06), Vector3(1.66, 0.8, f + 0.06), Vector3(1.50, 1.5, f - 0.1), Vector3(1.2, 2.0, 0.3)], 0.20)
		k.box(Vector3(0.90, 0.12, 0.04), "wood", MeshKit.at(Vector3(-0.5, 0.72, f + 0.12), Vector3(0, 0, 14)), 0.012)
		return
	for i in 4:
		var p := Vector3(0.45 + i * 0.36, 0, f + 0.34 + 0.08 * (i % 2))
		k.lathe([Vector2(0, 0), Vector2(0.10, 0), Vector2(0.135, 0.17), Vector2(0.155, 0.17), Vector2(0.155, 0.22), Vector2(0, 0.22)], "copper", MeshKit.at(p), 18, 0.01)
		k.flower(p + Vector3(0, 0.2, 0), 0.30, ["petal", "petal_pink", "cloth_plum", "petal"][i], 9, 0.09)


static func _shed(k: MeshKit, open: bool) -> void:
	var w := 3.0
	var d := 2.1
	var h := 1.45
	var rh := 0.85
	var f := d * 0.5
	Places._gable(k, w, d, h, rh, "wood_dark")
	for i in 13:
		var x := -w * 0.5 + w * (i + 0.5) / 13
		if x > -1.02 and x < 0.02:
			continue
		k.box(Vector3(w / 13 - 0.012, h - 0.02, 0.06), "wood", MeshKit.at(Vector3(x, h * 0.5, f + 0.02), Vector3(0, 0, k.rng.randf_range(-1.1, 1.1))), 0.012, 0.8, 0.004)
	for i in 9:
		var z := -f + d * (i + 0.5) / 9
		var top := h + rh * (1.0 - absf(z) / f) - 0.06
		k.box(Vector3(0.06, top, d / 9 - 0.012), "wood", MeshKit.at(Vector3(w * 0.5 + 0.02, top * 0.5, z)), 0.012, 0.8, 0.004)
	Places._roof(k, w, d, h, rh, "wood_teal", 5, 0.20, 0.0 if open else 0.06)
	k.box(Vector3(0.92, 1.22, 0.04), "black", MeshKit.at(Vector3(-0.5, 0.61, f + 0.02)), 0.004)
	for s: float in [-1.0, 1.0]:
		k.box(Vector3(0.10, 1.30, 0.10), "wood_dark", MeshKit.at(Vector3(-0.5 + 0.50 * s, 0.65, f + 0.05)), 0.014)
	k.box(Vector3(1.16, 0.12, 0.10), "wood_dark", MeshKit.at(Vector3(-0.5, 1.28, f + 0.05), Vector3(0, 0, -2)), 0.014)
	var door := k.group(Vector3(-0.98, 0, f + 0.09), Vector3(0, -112 if open else -26, 0), "Hinged")
	for i in 5:
		door.box(Vector3(0.175, 1.18, 0.05), "wood_teal", MeshKit.at(Vector3(0.10 + i * 0.184, 0.62, 0)), 0.012, 0.8, 0.003)
	for y: float in [0.26, 0.98]:
		door.box(Vector3(0.90, 0.11, 0.07), "wood_teal", MeshKit.at(Vector3(0.46, y, 0)), 0.014, 0.8)
	Places._window(k, MeshKit.at(Vector3(0.86, 0.84, f + 0.06)), 0.56, 0.46, open, "wood_dark")
	if open:
		# His corner, now that he has one: a bench outside, tools on hooks, beans up a cane.
		k.box(Vector3(0.66, 0.05, 0.26), "wood", MeshKit.at(Vector3(0.86, 0.36, f + 0.30)), 0.012)
		for x: float in [0.62, 1.10]:
			k.box(Vector3(0.06, 0.34, 0.20), "wood_dark", MeshKit.at(Vector3(x, 0.17, f + 0.30)), 0.010)
		k.lathe([Vector2(0, 0), Vector2(0.08, 0), Vector2(0.11, 0.14), Vector2(0, 0.14)], "copper", MeshKit.at(Vector3(1.02, 0.385, f + 0.30)), 16, 0.008)
		k.sprout(Vector3(1.02, 0.52, f + 0.30), 0.24)


static func _market_people(k: MeshKit) -> void:
	Places._supermarket(k)
	# The same building, lived in: bunting, crates of odd vegetables, a painted sign.
	var z := 0.95
	_awning(k, 0.0, 1.34, z - 0.02, 2.85, "cloth_green", "cream")
	for i in 3:
		var x := -1.05 + i * 0.62
		k.box(Vector3(0.52, 0.24, 0.40), "wood", MeshKit.at(Vector3(x, 0.14, z + 0.60), Vector3(0, [4, -3, 6][i], 0)), 0.02)
		for j in 6:
			k.fruit(0.085, [["tomato", "tomato_purple"], ["pumpkin", "carrot"], ["apple", "cabbage"]][i][j % 2], Vector3(x - 0.16 + (j % 3) * 0.16, 0.30, z + 0.52 + (j / 3) * 0.16), 5, false)
	k.beam(Vector3(0.95, 0, z + 0.55), Vector3(0.88, 0.72, z + 0.40), 0.05, 0.04, "wood_dark")
	k.beam(Vector3(1.35, 0, z + 0.55), Vector3(1.28, 0.72, z + 0.40), 0.05, 0.04, "wood_dark")
	k.box(Vector3(0.52, 0.56, 0.04), "cloth_navy", MeshKit.at(Vector3(1.12, 0.44, z + 0.50), Vector3(-12, 0, 0)), 0.01)
	for i in 3:
		k.box(Vector3(0.34 - i * 0.07, 0.022, 0.01), "cloth_cream", MeshKit.at(Vector3(1.10 - i * 0.03, 0.56 - i * 0.10, z + 0.505 + i * 0.022), Vector3(-12, 0, 0)), 0.002, 0.0)


static func _works_door(k: MeshKit) -> void:
	Places._seed_vault(k)


static func _coop(k: MeshKit) -> void:
	var w := 3.2
	var d := 1.7
	Places._gable(k, w, d, 1.05, 0.70, "red")
	Places._roof(k, w, d, 1.05, 0.70, "wood_dark", 5, 0.20)
	var f := d * 0.5
	for i in 15:
		k.box(Vector3(0.03, 1.0, 0.03), "cream", MeshKit.at(Vector3(-w * 0.5 + w * i / 14.0, 0.52, f + 0.005)), 0.005, 0.3)
	k.box(Vector3(0.80, 0.86, 0.05), "black", MeshKit.at(Vector3(-0.5, 0.44, f + 0.02)), 0.01)
	for s: float in [-1.0, 1.0]:
		k.box(Vector3(0.09, 0.94, 0.09), "cream", MeshKit.at(Vector3(-0.5 + 0.44 * s, 0.47, f + 0.05)), 0.014, 0.8)
	k.box(Vector3(0.98, 0.10, 0.10), "cream", MeshKit.at(Vector3(-0.5, 0.94, f + 0.05)), 0.014, 0.8)
	k.box(Vector3(0.34, 0.40, 0.05), "black", MeshKit.at(Vector3(0.92, 0.50, f + 0.02)), 0.01)
	k.box(Vector3(0.30, 0.04, 0.80), "wood", MeshKit.at(Vector3(0.92, 0.17, f + 0.40), Vector3(22, 0, 0)), 0.01)
	for i in 4:
		k.box(Vector3(0.30, 0.03, 0.03), "wood_dark", MeshKit.at(Vector3(0.92, 0.29 - i * 0.075, f + 0.16 + i * 0.17), Vector3(22, 0, 0)), 0.006, 0.6)
	Places._window(k, MeshKit.at(Vector3(w * 0.5 + 0.02, 0.66, 0.0), Vector3(0, 90, 0)), 0.46, 0.36, true, "cream")


static func _monument_site(k: MeshKit) -> void:
	for i in 2:
		k.cyl(1.15 - i * 0.17, 0.13, "granite", MeshKit.at(Vector3(0, 0.06 + i * 0.13, 0)), 8, 0.03)
	for p: Array in [[-1.0, 0.75, 0.9], [0.95, 0.85, -0.9], [1.1, -0.5, 0.2]]:
		k.beam(Vector3(p[0], 0, p[1]), Vector3(p[0] * 0.95, 1.1, p[1] * 0.95), 0.07, 0.07, "wood")
	k.tube(MeshKit.smooth_path([Vector3(-0.95, 0.9, 0.71), Vector3(0, 0.74, 0.90), Vector3(0.90, 0.9, 0.80)]), 0.014, "cloth_cream", 1.0, 6, false, 0.6)


static func _jetty(k: MeshKit) -> void:
	# Two tiles wide, five long, running towards the river.
	for z in 3:
		for s: float in [-1.0, 1.0]:
			k.cyl(0.075, 1.0, "wood_dark", MeshKit.at(Vector3(0.98 * s, 0.12, -1.9 + z * 1.95)), 12, 0.014)
	for s: float in [-1.0, 1.0]:
		k.beam(Vector3(0.82 * s, 0.02, -2.5), Vector3(0.82 * s, 0.02, 2.5), 0.10, 0.08, "wood_dark")
	for i in 20:
		k.box(Vector3(1.98, 0.06, 0.225), "wood", MeshKit.at(Vector3(k.rng.randf_range(-0.02, 0.02), 0.10, -2.38 + i * 0.25), Vector3(0, k.rng.randf_range(-1.2, 1.2), 0)), 0.014, 0.8, 0.003)


static func _board(k: MeshKit) -> void:
	for s: float in [-1.0, 1.0]:
		k.beam(Vector3(0.52 * s, 0, 0), Vector3(0.52 * s, 1.35, 0), 0.10, 0.10, "wood_dark")
	k.box(Vector3(1.16, 0.74, 0.08), "wood", MeshKit.at(Vector3(0, 0.92, 0.0)), 0.02)
	k.box(Vector3(1.30, 0.07, 0.30), "red", MeshKit.at(Vector3(0, 1.40, 0.02), Vector3(10, 0, 0)), 0.02)
	for n: Array in [[-0.34, 1.02, 0.26, 0.30, -4, "cloth_cream"], [0.02, 0.88, 0.28, 0.34, 3, "cream"], [0.36, 1.04, 0.22, 0.24, -7, "cloth_gold"], [0.36, 0.74, 0.24, 0.18, 5, "cloth_cream"]]:
		k.box(Vector3(n[2], n[3], 0.012), n[5], MeshKit.at(Vector3(n[0], n[1], 0.05), Vector3(0, 0, n[4])), 0.002, 0.6)
		k.ball(Vector3.ONE * 0.018, "red", MeshKit.at(Vector3(n[0], n[1] + n[3] * 0.40, 0.065)), 0, 0, 0.3)


static func _fountain(k: MeshKit) -> void:
	k.lathe([Vector2(0, 0), Vector2(0.78, 0), Vector2(0.82, 0.10), Vector2(0.76, 0.34), Vector2(0.80, 0.42), Vector2(0.66, 0.42), Vector2(0.62, 0.26), Vector2(0, 0.26)], "granite", Transform3D.IDENTITY, 24, 0.02, 1.1)
	k.cyl(0.64, 0.02, "water", MeshKit.at(Vector3(0, 0.33, 0)), 24, 0.002)
	k.lathe([Vector2(0, 0.26), Vector2(0.14, 0.26), Vector2(0.09, 0.50), Vector2(0.11, 0.78), Vector2(0.34, 0.90), Vector2(0.36, 0.97), Vector2(0.28, 0.97), Vector2(0, 0.90)], "granite", Transform3D.IDENTITY, 20, 0.014)
	k.cyl(0.28, 0.02, "water", MeshKit.at(Vector3(0, 0.95, 0)), 20, 0.002)
	for i in 6:
		var a := TAU * i / 6
		k.tube(MeshKit.smooth_path([Vector3(cos(a) * 0.32, 0.96, sin(a) * 0.32), Vector3(cos(a) * 0.42, 0.82, sin(a) * 0.42), Vector3(cos(a) * 0.46, 0.36, sin(a) * 0.46)]), 0.022, "water", 0.7, 6, false, 0.4)


static func _well(k: MeshKit) -> void:
	for r in 3:
		for i in 9:
			var a := TAU * (i + 0.5 * (r % 2)) / 9
			k.box(Vector3(0.28, 0.17, 0.15), "stone" if (i + r) % 3 else "granite", Transform3D(Basis(Vector3.UP, -a + PI * 0.5), Vector3(cos(a) * 0.38, 0.09 + r * 0.165, sin(a) * 0.38)), 0.03, 0.8)
	k.cyl(0.33, 0.02, "water", MeshKit.at(Vector3(0, 0.36, 0)), 20, 0.002)
	for s: float in [-1.0, 1.0]:
		k.beam(Vector3(0.44 * s, 0.3, 0), Vector3(0.44 * s, 1.30, 0), 0.08, 0.08, "wood_dark")
	k.cyl(0.055, 0.86, "wood", MeshKit.at(Vector3(0, 1.05, 0), Vector3(0, 0, 90)), 12, 0.01)
	for s: float in [-1.0, 1.0]:
		k.box(Vector3(1.12, 0.05, 0.46), "wood_teal", MeshKit.at(Vector3(0, 1.40, 0.19 * s), Vector3(34 * s, 0, 0)), 0.014)
	k.rod(Vector3(0, 1.0, 0), Vector3(0, 0.72, 0), 0.012, "cloth_cream", 1.0, 0.5)
	k.lathe([Vector2(0, 0), Vector2(0.10, 0), Vector2(0.13, 0.17), Vector2(0, 0.15)], "wood", MeshKit.at(Vector3(0, 0.54, 0)), 14, 0.01)


static func _bin(k: MeshKit) -> void:
	k.box(Vector3(0.96, 0.56, 0.72), "wood", MeshKit.at(Vector3(0, 0.30, 0)), 0.03)
	for x: float in [-0.42, 0.42]:
		k.box(Vector3(0.10, 0.60, 0.76), "wood_dark", MeshKit.at(Vector3(x, 0.30, 0)), 0.016)
	k.box(Vector3(1.02, 0.07, 0.78), "red", MeshKit.at(Vector3(0, 0.66, -0.06), Vector3(-14, 0, 0)), 0.02)
	k.box(Vector3(0.30, 0.18, 0.02), "cream", MeshKit.at(Vector3(0, 0.34, 0.37)), 0.004, 0.7)
	k.prism(PackedVector2Array([Vector2(-0.07, 0.01), Vector2(0.03, 0.01), Vector2(0.03, 0.05), Vector2(0.10, -0.01), Vector2(0.03, -0.07), Vector2(0.03, -0.03), Vector2(-0.07, -0.03)]), 0.012, 0.002, "red", MeshKit.at(Vector3(0, 0.35, 0.385)), PackedByteArray(), Vector3.ONE, 0.0)


static func _table(k: MeshKit) -> void:
	var g := k.group(Vector3.ZERO, Vector3.ZERO, "Scaled")
	g.root.scale = Vector3.ONE * 0.72
	g.bare = true
	FarmItems._seedling_table(g)


static func _bench(k: MeshKit) -> void:
	for x: float in [-0.52, 0.52]:
		k.box(Vector3(0.08, 0.42, 0.40), "iron", MeshKit.at(Vector3(x, 0.21, 0)), 0.014)
		k.beam(Vector3(x, 0.40, -0.18), Vector3(x, 0.90, -0.28), 0.07, 0.06, "iron")
	for i in 3:
		k.box(Vector3(1.30, 0.045, 0.12), "wood", MeshKit.at(Vector3(0, 0.44, -0.13 + i * 0.135)), 0.012, 0.8)
	for i in 2:
		k.box(Vector3(1.30, 0.13, 0.045), "wood", MeshKit.at(Vector3(0, 0.66 + i * 0.17, -0.225 - i * 0.032), Vector3(-11, 0, 0)), 0.012, 0.8)


static func _street_lamp(k: MeshKit) -> void:
	k.lathe([Vector2(0, 0), Vector2(0.17, 0), Vector2(0.17, 0.08), Vector2(0.07, 0.16), Vector2(0.05, 1.80), Vector2(0.09, 1.84), Vector2(0, 1.86)], "iron", Transform3D.IDENTITY, 14, 0.012)
	k.lathe([Vector2(0, 0), Vector2(0.10, 0), Vector2(0.17, 0.34), Vector2(0, 0.34)], "window_on", MeshKit.at(Vector3(0, 1.86, 0)), 4, 0.01, 0.9)
	k.lathe([Vector2(0, 0), Vector2(0.23, 0), Vector2(0.06, 0.16), Vector2(0, 0.24)], "iron", MeshKit.at(Vector3(0, 2.20, 0)), 4, 0.01)


static func _scrap(k: MeshKit) -> void:
	k.box(Vector3(0.50, 0.30, 0.38), "steel", MeshKit.at(Vector3(-0.08, 0.15, -0.06), Vector3(8, 24, -6)), 0.03)
	k.box(Vector3(0.36, 0.05, 0.28), "board", MeshKit.at(Vector3(0.20, 0.30, 0.06), Vector3(24, -18, 28)), 0.008)
	k.cyl(0.13, 0.06, "teal", MeshKit.at(Vector3(0.22, 0.12, 0.28), Vector3(64, 20, 0)), 18, 0.010)
	k.tube(MeshKit.smooth_path([Vector3(-0.34, 0.03, 0.24), Vector3(-0.20, 0.24, 0.30), Vector3(0.04, 0.10, 0.36), Vector3(0.16, 0.03, 0.42)]), 0.024, "red", 1.0, 8, false, 0.8)
	k.rod(Vector3(-0.30, 0.10, -0.22), Vector3(-0.10, 0.62, -0.10), 0.028, "copper")
	Places._gear(k, MeshKit.at(Vector3(-0.30, 0.08, 0.10), Vector3(18, 0, 10)), 0.13, "brass")


static func _ivy_wall(k: MeshKit) -> void:
	k.ball(Vector3(0.46, 0.66, 0.34), "leaf_dark", MeshKit.at(Vector3(0, 0.55, 0)), 7, 0.15)
	_leafy(k, Vector3(0, 0.58, 0), Vector3(0.44, 0.66, 0.34), 80, ["leaf", "moss", "leaf_dark"], 0.22, -0.8)


static func _chest(k: MeshKit) -> void:
	k.box(Vector3(0.78, 0.40, 0.52), "wood", MeshKit.at(Vector3(0, 0.22, 0)), 0.03)
	k.prism(PackedVector2Array([Vector2(-0.27, 0), Vector2(0.27, 0), Vector2(0.23, 0.13), Vector2(0.10, 0.20), Vector2(-0.10, 0.20), Vector2(-0.23, 0.13)]), 0.80, 0.02, "wood", Transform3D(Basis(Vector3.UP, PI * 0.5), Vector3(0, 0.43, 0)))
	for x: float in [-0.28, 0.28]:
		k.box(Vector3(0.07, 0.46, 0.56), "iron", MeshKit.at(Vector3(x, 0.22, 0)), 0.010, 0.8)
	k.box(Vector3(0.12, 0.14, 0.04), "brass", MeshKit.at(Vector3(0, 0.40, 0.27)), 0.010, 0.8)


static func _sprinkler(k: MeshKit) -> void:
	for i in 3:
		var a := TAU * i / 3 + 0.5
		k.rod(Vector3(0, 0.34, 0), Vector3(cos(a) * 0.28, 0.02, sin(a) * 0.28), 0.026, "steel", 0.8)
	k.cyl(0.042, 0.50, "brass", MeshKit.at(Vector3(0, 0.34, 0)), 14)
	var t := MeshKit.at(Vector3(0.02, 0.24, 0.15), Vector3(72, 10, 0))
	k.lathe([Vector2(0, -0.06), Vector2(0.12, -0.06), Vector2(0.14, 0), Vector2(0.12, 0.04), Vector2(0, 0.04)], "red", t, 22, 0.01)
	k.cyl(0.105, 0.01, "cream", t * MeshKit.at(Vector3(0, 0.045, 0)), 20, 0.002)
	k.box(Vector3(0.022, 0.03, 0.10), "brass", t * MeshKit.at(Vector3(0, 0.065, 0), Vector3(0, 40, 0)), 0.006, 0.7)
	var h := k.group(Vector3(0, 0.60, 0), Vector3.ZERO, "Head")
	h.lathe([Vector2(0, 0), Vector2(0.06, 0), Vector2(0.05, 0.10), Vector2(0, 0.11)], "brass", Transform3D.IDENTITY, 14)
	h.rod(Vector3(0, 0.06, 0), Vector3(0.24, 0.15, 0), 0.032, "brass", 0.7)
	h.box(Vector3(0.40, 0.035, 0.035), "copper", MeshKit.at(Vector3(0.0, 0.16, 0), Vector3(0, 0, 12)), 0.008, 0.8)


static func _composter(k: MeshKit) -> void:
	var g := k.group(Vector3.ZERO, Vector3.ZERO, "Scaled")
	g.root.scale = Vector3.ONE * 0.62
	for z: float in [-0.56, 0.56]:
		g.beam(Vector3(-0.46, 0, z), Vector3(0.05, 0.98, z), 0.09, 0.07, "wood")
		g.beam(Vector3(0.46, 0, z), Vector3(-0.05, 0.98, z), 0.09, 0.07, "wood")
	g.lathe([Vector2(0, -0.46), Vector2(0.37, -0.46), Vector2(0.385, -0.2), Vector2(0.41, -0.15), Vector2(0.385, -0.10), Vector2(0.385, 0.10), Vector2(0.41, 0.15), Vector2(0.385, 0.2), Vector2(0.37, 0.46), Vector2(0, 0.46)], "blue", MeshKit.at(Vector3(0, 0.84, 0), Vector3(90, 0, 0)), 28, 0.012)
	g.box(Vector3(0.36, 0.05, 0.40), "iron", MeshKit.at(Vector3(0.10, 1.22, 0), Vector3(0, 0, -14)), 0.012)
	var h := k.group(Vector3(0, 0.52, 0.40), Vector3.ZERO, "Handle")
	h.box(Vector3(0.28, 0.05, 0.03), "steel", MeshKit.at(Vector3(0.12, 0, 0)), 0.01)
	h.rod(Vector3(0.24, 0, 0), Vector3(0.24, 0, 0.15), 0.030, "red")


static func _jam_pot(k: MeshKit) -> void:
	k.box(Vector3(0.60, 0.26, 0.50), "brick", MeshKit.at(Vector3(0, 0.13, 0)), 0.03)
	k.box(Vector3(0.30, 0.13, 0.03), "window_on", MeshKit.at(Vector3(0, 0.12, 0.25)), 0.01, 0.6)
	k.lathe([Vector2(0, 0.26), Vector2(0.20, 0.26), Vector2(0.27, 0.36), Vector2(0.27, 0.54), Vector2(0.30, 0.56), Vector2(0.30, 0.60), Vector2(0, 0.62)], "copper", Transform3D.IDENTITY, 24, 0.012)
	k.lathe([Vector2(0, 0.61), Vector2(0.27, 0.61), Vector2(0.14, 0.69), Vector2(0, 0.71)], "copper", Transform3D.IDENTITY, 24, 0.01)
	k.ball(Vector3.ONE * 0.04, "red", MeshKit.at(Vector3(0, 0.74, 0)))
	for s: float in [-1.0, 1.0]:
		k.ring(0.06, 0.014, "iron", MeshKit.at(Vector3(0.30 * s, 0.48, 0), Vector3(90, 0, 0)), 14, 0.7)


static func _beehive(k: MeshKit) -> void:
	for x: float in [-0.24, 0.24]:
		for z: float in [-0.20, 0.20]:
			k.beam(Vector3(x, 0, z), Vector3(x, 0.24, z), 0.07, 0.07, "wood_dark")
	for i in 3:
		k.box(Vector3(0.62, 0.22, 0.54), ["iron", "steel", "iron"][i], MeshKit.at(Vector3(0, 0.33 + i * 0.225, 0)), 0.02)
		k.box(Vector3(0.40, 0.05, 0.02), "black", MeshKit.at(Vector3(0, 0.33 + i * 0.225, 0.275)), 0.006, 0.4)
		k.ball(Vector3.ONE * 0.016, "amber_on", MeshKit.at(Vector3(0.25, 0.33 + i * 0.225, 0.275)), 0, 0, 0.0)
	k.box(Vector3(0.72, 0.07, 0.64), "wood_teal", MeshKit.at(Vector3(0, 0.94, 0), Vector3(6, 0, 0)), 0.02)
	for p in [Vector3(0.10, 0.62, 0.42), Vector3(-0.22, 0.80, 0.38), Vector3(0.38, 0.74, 0.28)]:
		k.ball(Vector3(0.035, 0.026, 0.026), "yellow", MeshKit.at(p), 0, 0, 0.6)


static func _cold_frame(k: MeshKit) -> void:
	var g := k.group(Vector3(0, 0, 0.06), Vector3.ZERO, "Scaled")
	g.root.scale = Vector3.ONE * 0.48
	g.bare = true
	FarmItems._fridge_frame(g)


static func _lamp(k: MeshKit) -> void:
	k.beam(Vector3(0, -0.02, 0), Vector3(0, 1.62, 0), 0.11, 0.11, "wood", 0.02, 0.006)
	k.beam(Vector3(-0.02, 1.56, 0), Vector3(0.42, 1.56, 0), 0.08, 0.08, "wood")
	for i in 5:
		var a := TAU * i / 5
		k.rock(0.09, Vector3(cos(a) * 0.14, 0.03, sin(a) * 0.14))
	k.box(Vector3(0.20, 0.50, 0.16), "yellow", MeshKit.at(Vector3(0.34, 1.22, 0)), 0.03)
	for i in 3:
		k.ball(Vector3(0.058, 0.058, 0.03), ["lens_red", "window_on", "lens_green"][i], MeshKit.at(Vector3(0.34, 1.37 - i * 0.15, 0.085)), 0, 0, 0.5)


# Crops ------------------------------------------------------------------------

static func _crop(k: MeshKit, id: String, stage: int) -> void:
	var look: String = DB.CROPS[id].look
	var col: String = DB.ITEMS[id].icon[1]
	var base := Vector3(0, 0.07, 0)
	if stage == 0 and look != "tree":
		for i in 3:
			k.sprout(base + Vector3(-0.22 + i * 0.22, 0, 0.04 * (i % 2)), 0.15, 1)
		return
	match look:
		"vine":
			var h := 0.62 if stage == 1 else 1.12
			k.rod(Vector3(0.03, 0, -0.05), Vector3(0.02, h + 0.12, -0.06), 0.022, "wood")
			k.rod(base, Vector3(0, h, 0), 0.026, "leaf_dark", 0.6)
			for i in (5 if stage == 1 else 9):
				var a := i * 2.4
				Crops._frond(k, Vector3(0, 0.20 + i * h * 0.095, 0), Vector3(cos(a), 0.5, sin(a)), 0.36, "leaf" if i % 3 else "leaf_dark")
			if stage == 2:
				for f: Array in [[0.20, 0.42, 0.20, 0.105], [-0.20, 0.52, 0.16, 0.095], [0.04, 0.66, 0.24, 0.085], [0.20, 0.82, 0.06, 0.075]]:
					k.fruit(f[3], col, Vector3(f[0], f[1], f[2]), 6)
		"head":
			k.lettuce(base, 0.28 if stage == 1 else 0.44, "leaf_dark" if id == "cabbage" else "cloth_teal", "cabbage" if id == "cabbage" else "blossom")
			if stage == 2:
				k.ball(Vector3(0.20, 0.17, 0.20), col, MeshKit.at(Vector3(0, 0.24, 0)), 6, 0.10)
		"leafy":
			for i in (7 if stage == 1 else 12):
				var a := i * 2.4
				k.blade(base, Vector3(cos(a) * 0.45, 1, sin(a) * 0.45), 0.34 if stage == 1 else 0.58, 0.07 if stage == 1 else 0.11, 0.12, "leaf_dark" if i % 2 else "cloth_green", 0.65, 0.8)
		"root":
			for i in 3:
				var p := base + Vector3(-0.26 + i * 0.26, 0, 0.05 * (i % 2))
				for j in 5:
					var a := TAU * j / 5 + i
					Crops._frond(k, p, Vector3(cos(a) * 0.45, 1, sin(a) * 0.45), 0.24 if stage == 1 else 0.34, "leaf", 2, 0.3)
				if stage == 2:
					k.ball(Vector3(0.085, 0.07, 0.085), col, MeshKit.at(p + Vector3(0, 0.01, 0)))
		"bush":
			for i in (7 if stage == 1 else 12):
				var a := i * 2.4
				Crops._frond(k, base + Vector3(0.06 * cos(a), 0, 0.06 * sin(a)), Vector3(cos(a) * 0.6, 1, sin(a) * 0.6), 0.32 if stage == 1 else 0.48, "leaf" if i % 3 else "leaf_dark", 2, 0.3)
			if stage == 2:
				k.flower(Vector3(0, 0.30, 0), 0.34, "petal_pink" if id == "blue_potato" else "cloth_cream", 5, 0.06)
				for p in [Vector3(0.28, 0.10, 0.26), Vector3(-0.24, 0.09, 0.32), Vector3(0.02, 0.10, 0.38)]:
					k.ball(Vector3(0.10, 0.07, 0.08), col, MeshKit.at(p, Vector3(0, p.x * 200, 0)), 3, 0.08)
		"low":
			for i in (8 if stage == 1 else 13):
				var a := i * 2.4
				var r := 0.12 + 0.015 * i
				k.blade(base, Vector3(cos(a), 0.8, sin(a)), 0.24 + r, 0.075, 0.16, "leaf" if i % 2 else "leaf_dark", 0.65, 0.7)
			if stage == 2:
				for i in 6:
					var a := TAU * i / 6 + 0.4
					k.lathe([Vector2(0, -0.075), Vector2(0.045, -0.03), Vector2(0.055, 0.025), Vector2(0, 0.045)], col, MeshKit.at(Vector3(cos(a) * 0.30, 0.14, sin(a) * 0.30)), 12, 0.0, 0.8)
		"tall":
			for p: Array in [[-0.20, -0.06], [0.20, 0.06]]:
				var b := Vector3(p[0], 0.06, p[1])
				var h := 0.75 if stage == 1 else 1.45
				k.rod(b, b + Vector3(0, h, 0), 0.036, "husk", 0.6)
				for i in (4 if stage == 1 else 6):
					var a: float = i * 2.5 + p[0] * 5.0
					k.blade(b + Vector3(0, 0.12 + i * h * 0.13, 0), Vector3(cos(a), 0.95, sin(a)), 0.48, 0.05, 0.36, "leaf" if i % 2 else "leaf_dark", 0.35, 0.8)
				if stage == 2:
					for i in 5:
						var a := TAU * i / 5
						k.blade(b + Vector3(0, h - 0.02, 0), Vector3(cos(a) * 0.5, 1, sin(a) * 0.5), 0.20, 0.018, 0.06, "cloth_gold", 0.5, 0.5)
					var at := b + Vector3(0.04, 0.58, 0.07)
					var xf := Transform3D(MeshKit.between(Vector3.ZERO, Vector3(0.3, 1, 0.45)).basis, at)
					if id == "ember_corn":
						k.lathe([Vector2(0, 0), Vector2(0.075, 0), Vector2(0.082, 0.14), Vector2(0.05, 0.28), Vector2(0, 0.33)], "pumpkin", xf, 12, 0.0, 0.8)
						for i in 30:
							var a := i * 2.4
							var y := 0.02 + 0.27 * i / 30.0
							k.ball(Vector3.ONE * 0.022, ["red", "yellow", "tomato_purple", "pumpkin", "cream"][i % 5], xf * MeshKit.at(Vector3(cos(a) * 0.072, y, sin(a) * 0.072)), 0, 0, 0.0)
					else:
						k.lathe([Vector2(0, 0), Vector2(0.075, 0), Vector2(0.082, 0.14), Vector2(0.05, 0.28), Vector2(0, 0.33)], col, xf, 14, 0.0)
					for i in 3:
						var a := PI + i * 1.1
						k.blade(at, xf.basis * Vector3(cos(a) * 0.55, 1, sin(a) * 0.55), 0.28, 0.06, 0.03, "husk", 0.4, 0.8)
		"grass":
			for i in (14 if stage == 1 else 20):
				var b := Vector3(k.rng.randf_range(-0.36, 0.36), 0.05, k.rng.randf_range(-0.34, 0.34))
				var h := 0.34 if stage == 1 else k.rng.randf_range(0.58, 0.74)
				var lean := Vector3(k.rng.randf_range(-0.08, 0.08), 0, k.rng.randf_range(-0.05, 0.05))
				k.blade(b, Vector3(lean.x, 1, lean.z), h, 0.022, 0.0, "leaf" if stage == 1 else "leaf_gold", 0.3, 0.6)
				if stage == 2:
					k.ball(Vector3(0.030, 0.085, 0.030), "cloth_gold", MeshKit.at(b + lean * h + Vector3(0, h + 0.03, 0)), 0, 0, 0.7)
		"gourd":
			for l: Array in [[-0.28, -0.18, 2.6], [0.26, -0.20, 5.4], [0.24, 0.22, 0.6], [-0.26, 0.22, 2.0]].slice(0, 3 if stage == 1 else 4):
				Crops._big_leaf(k, Vector3(l[0] * 0.5, 0.06, l[1] * 0.5), l[2], 0.22, 0.24 if stage == 1 else 0.28, "leaf" if l[0] < 0 else "leaf_dark")
			Crops._vine(k, [Vector3(-0.3, 0.07, 0.1), Vector3(0, 0.12, -0.1), Vector3(0.32, 0.07, 0.06)], 0.022)
			if stage == 2:
				var c := Vector3(0, 0.27, 0.05)
				if id == "moon_melon":
					k.ball(Vector3(0.27, 0.235, 0.27), "moon_on", MeshKit.at(c), 9, 0.07)
				else:
					for i in 10:
						var a := TAU * i / 10
						var rib := "pumpkin" if id == "pumpkin" or i % 2 == 0 else "leaf_dark"
						k.ball(Vector3(0.14, 0.225, 0.110), rib, Transform3D(Basis(Vector3.UP, -a), c + Vector3(cos(a), 0, sin(a)) * 0.185), 0, 0, 0.7)
				k.tube(MeshKit.smooth_path([c + Vector3(0, 0.16, 0), c + Vector3(0.01, 0.27, 0), c + Vector3(0.07, 0.32, 0.02)]), 0.040, "husk", 0.65, 8)
		"sun":
			var h := 0.80 if stage == 1 else 1.85
			k.tube(MeshKit.smooth_path([base, Vector3(0.05, h * 0.5, 0), Vector3(0, h, 0)]), 0.045, "leaf_dark", 0.75, 10)
			for i in (3 if stage == 1 else 5):
				var a := i * 2.5
				k.blade(Vector3(0.02, 0.22 + i * h * 0.16, 0), Vector3(cos(a), 0.55, sin(a)), 0.36, 0.12, 0.15, "leaf", 0.45, 0.9)
			if stage == 2:
				var f := Transform3D(MeshKit.between(Vector3.ZERO, Vector3(0.15, 0.42, 1.0)).basis, Vector3(0, h, 0.06))
				for i in 15:
					var a := TAU * i / 15
					var d := (f.basis * Vector3(cos(a), 0.2, sin(a))).normalized()
					var from := f * Vector3(cos(a) * 0.15, 0, sin(a) * 0.15)
					var p := PackedVector3Array()
					for j in 5:
						p.append(from + d * 0.26 * j / 4.0)
					k.leaf(p, 0.052, "petal", 0.5, f.basis.y, 0.8)
				k.lathe([Vector2(0, -0.05), Vector2(0.12, -0.04), Vector2(0.19, 0.0), Vector2(0.10, 0.06), Vector2(0, 0.065)], "leather", f, 20, 0.01)
		"tree":
			if stage == 0:
				k.rod(Vector3(0.10, 0, -0.04), Vector3(0.10, 0.62, -0.04), 0.022, "wood")
				k.sprout(base, 0.50, 3)
				return
			var t := 0.62 if stage == 1 else 1.0
			k.tube(MeshKit.smooth_path([Vector3(0, 0, 0), Vector3(0.04, 0.4 * t, 0), Vector3(-0.03, 0.8 * t, 0)]), 0.085 * t, "wood_dark", 0.6, 10)
			for c in [Vector3(0.26, 1.05, 0.06), Vector3(-0.26, 1.10, 0.04), Vector3(0.0, 1.40, -0.02), Vector3(0.02, 1.06, 0.26)]:
				var cc: Vector3 = (c as Vector3) * t
				k.ball(Vector3.ONE * 0.25 * t, "leaf_dark", MeshKit.at(cc), 7, 0.15, 0.9)
				_leafy(k, cc, Vector3.ONE * 0.24 * t, 26, ["leaf", "leaf_dark", "leaf"], 0.17 * t)
			if stage == 2:
				for p in [Vector3(0.34, 0.96, 0.30), Vector3(-0.32, 1.02, 0.28), Vector3(0.06, 0.94, 0.52), Vector3(0.12, 1.30, 0.26), Vector3(-0.14, 1.26, 0.28)]:
					k.fruit(0.080, "apple", p, 4, false)
					k.ball(Vector3(0.028, 0.030, 0.014), "tomato", MeshKit.at(p + Vector3(-0.028, 0.012, 0.068)), 0, 0, 0.0)


# Animals ----------------------------------------------------------------------

static func _hen(k: MeshKit) -> void:
	k.ball(Vector3(0.17, 0.16, 0.22), "crust", MeshKit.at(Vector3(0, 0.32, 0), Vector3(-12, 0, 0)))
	for i in 5:
		k.blade(Vector3(0, 0.38, -0.16), Vector3((i - 2) * 0.28, 1, -0.9), 0.24, 0.05, 0.02, "leather" if i % 2 else "crust", 0.6, 0.7)
	for s: float in [-1.0, 1.0]:
		k.blade(Vector3(0.15 * s, 0.37, 0.08), Vector3(0.12 * s, -0.25, -1), 0.24, 0.085, 0.02, "leather", 0.45, 0.8)
		var l := k.group(Vector3(0.06 * s, 0.20, 0.02), Vector3.ZERO, "LegL" if s > 0 else "LegR")
		l.rod(Vector3.ZERO, Vector3(0, -0.18, 0), 0.014, "yellow", 1.0, 0.7)
		for j in 3:
			l.rod(Vector3(0, -0.18, 0), Vector3((j - 1) * 0.05, -0.195, 0.07), 0.010, "yellow", 1.0, 0.5)
	var h := k.group(Vector3(0, 0.46, 0.15), Vector3.ZERO, "Head")
	h.ball(Vector3(0.085, 0.12, 0.085), "crust", MeshKit.at(Vector3(0, 0.02, 0)))
	h.ball(Vector3(0.078, 0.075, 0.080), "crust", MeshKit.at(Vector3(0, 0.12, 0.02)))
	for i in 3:
		h.ball(Vector3(0.016, 0.036, 0.026), "red", MeshKit.at(Vector3(0, 0.20 - i * 0.012, 0.05 - i * 0.035)), 0, 0, 0.5)
	h.lathe([Vector2(0, 0), Vector2(0.028, 0), Vector2(0, 0.07)], "yellow", MeshKit.at(Vector3(0, 0.11, 0.09), Vector3(90, 0, 0)), 8, 0.0, 0.7)
	h.ball(Vector3(0.018, 0.030, 0.012), "red", MeshKit.at(Vector3(0, 0.065, 0.10)), 0, 0, 0.5)
	for s: float in [-1.0, 1.0]:
		h.ball(Vector3(0.010, 0.014, 0.014), "black", MeshKit.at(Vector3(0.066 * s, 0.135, 0.052)), 0, 0, 0.0)


static func _goat(k: MeshKit) -> void:
	k.ball(Vector3(0.21, 0.22, 0.36), "fur", MeshKit.at(Vector3(0, 0.58, 0)))
	k.ball(Vector3(0.215, 0.14, 0.18), "leather", MeshKit.at(Vector3(0.02, 0.66, -0.16)))
	k.blade(Vector3(0, 0.68, -0.34), Vector3(0, 1, -0.5), 0.15, 0.045, 0.0, "fur", 0.5, 0.8)
	for s: float in [-1.0, 1.0]:
		for z: float in [-0.22, 0.20]:
			var l := k.group(Vector3(0.11 * s, 0.46, z), Vector3.ZERO, ("LegL" if s > 0 else "LegR") if z > 0 else ("LegBL" if s > 0 else "LegBR"))
			l.rod(Vector3.ZERO, Vector3(0, -0.36, 0), 0.052, "fur", 0.7)
			l.cyl(0.046, 0.10, "black", MeshKit.at(Vector3(0, -0.41, 0)), 10, 0.01)
	var h := k.group(Vector3(0, 0.74, 0.28), Vector3.ZERO, "Head")
	h.tube(MeshKit.smooth_path([Vector3(0, -0.08, -0.06), Vector3(0, 0.06, 0.05), Vector3(0, 0.18, 0.10)]), 0.10, "fur", 0.8, 12)
	h.ball(Vector3(0.085, 0.085, 0.15), "fur", MeshKit.at(Vector3(0, 0.21, 0.17), Vector3(22, 0, 0)))
	h.ball(Vector3(0.050, 0.040, 0.035), "petal_pink", MeshKit.at(Vector3(0, 0.155, 0.295)), 0, 0, 0.6)
	h.blade(Vector3(0, 0.12, 0.23), Vector3(0, -1, 0.1), 0.15, 0.035, 0.0, "cloth_cream", 0.4, 0.6)
	h.ring(0.105, 0.018, "red", MeshKit.at(Vector3(0, 0.05, 0.05), Vector3(28, 0, 0)), 18, 0.6)
	h.ball(Vector3.ONE * 0.035, "brass", MeshKit.at(Vector3(0, -0.02, 0.17)), 0, 0, 0.7)
	for s: float in [-1.0, 1.0]:
		h.tube(MeshKit.smooth_path([Vector3(0.045 * s, 0.28, 0.10), Vector3(0.07 * s, 0.40, 0.02), Vector3(0.10 * s, 0.42, -0.10)]), 0.024, "stone", 0.4, 8)
		h.blade(Vector3(0.07 * s, 0.24, 0.08), Vector3(s, -0.15, -0.1), 0.15, 0.040, 0.03, "fur", 0.5, 0.7)
		h.ball(Vector3(0.012, 0.016, 0.018), "black", MeshKit.at(Vector3(0.074 * s, 0.245, 0.20)), 0, 0, 0.0)


static func _robin(k: MeshKit) -> void:
	k.ball(Vector3(0.058, 0.058, 0.078), "leather", MeshKit.at(Vector3(0, 0.10, 0)))
	k.ball(Vector3(0.050, 0.050, 0.040), "pumpkin", MeshKit.at(Vector3(0, 0.10, 0.048)), 0, 0, 0.5)
	k.ball(Vector3(0.045, 0.042, 0.045), "leather", MeshKit.at(Vector3(0, 0.175, 0.040)))
	k.blade(Vector3(0, 0.11, -0.06), Vector3(0, 0.25, -1), 0.10, 0.022, 0.0, "leather", 0.6, 0.6)
	k.lathe([Vector2(0, 0), Vector2(0.010, 0), Vector2(0, 0.03)], "black", MeshKit.at(Vector3(0, 0.172, 0.082), Vector3(90, 0, 0)), 6, 0.0, 0.4)
	for s: float in [-1.0, 1.0]:
		k.ball(Vector3.ONE * 0.007, "black", MeshKit.at(Vector3(0.030 * s, 0.185, 0.070)), 0, 0, 0.0)
		k.rod(Vector3(0.020 * s, 0.05, 0.01), Vector3(0.020 * s, 0.0, 0.015), 0.005, "black", 1.0, 0.3)
		var w := k.group(Vector3(0.05 * s, 0.13, 0.01), Vector3.ZERO, "WingL" if s > 0 else "WingR")
		w.blade(Vector3.ZERO, Vector3(0.25 * s, -0.1, -1), 0.12, 0.035, 0.0, "leather", 0.5, 0.6)


# The old works ----------------------------------------------------------------

static func _crate(k: MeshKit) -> void:
	k.box(Vector3(0.66, 0.60, 0.66), "card", MeshKit.at(Vector3(0, 0.30, 0), Vector3(0, 5, 0)), 0.02)
	for y: float in [0.08, 0.52]:
		k.box(Vector3(0.72, 0.10, 0.72), "wood", MeshKit.at(Vector3(0, y, 0), Vector3(0, 5, 0)), 0.014)
	k.box(Vector3(0.24, 0.16, 0.02), "cream", MeshKit.at(Vector3(0.03, 0.32, 0.342), Vector3(0, 5, 0)), 0.003, 0.5)


static func _heap(k: MeshKit, metal: String) -> void:
	for i in 9:
		var a := i * 2.4
		var r := 0.28 * sqrt(i / 9.0)
		k.box(Vector3(k.rng.randf_range(0.18, 0.34), k.rng.randf_range(0.05, 0.12), k.rng.randf_range(0.12, 0.24)), metal if i % 3 else "iron", MeshKit.at(Vector3(cos(a) * r, 0.34 - r * 0.9, sin(a) * r), Vector3(k.rng.randf_range(-30, 30), k.rng.randf() * 360, k.rng.randf_range(-30, 30))), 0.014)
	Places._gear(k, MeshKit.at(Vector3(0.12, 0.40, 0.14), Vector3(50, 0, -20)), 0.14, metal)


static func _lever(k: MeshKit) -> void:
	k.box(Vector3(0.44, 0.16, 0.44), "iron", MeshKit.at(Vector3(0, 0.08, 0)), 0.03)
	k.box(Vector3(0.34, 0.52, 0.26), "teal", MeshKit.at(Vector3(0, 0.40, -0.04)), 0.03)
	k.box(Vector3(0.06, 0.34, 0.02), "black", MeshKit.at(Vector3(0, 0.44, 0.095)), 0.004, 0.5)
	var h := k.group(Vector3(0, 0.44, 0.06), Vector3(-34, 0, 0), "Lever")
	h.rod(Vector3.ZERO, Vector3(0, 0.30, 0.12), 0.026, "steel")
	h.ball(Vector3.ONE * 0.065, "red", MeshKit.at(Vector3(0, 0.33, 0.13)))


static func _hatch(k: MeshKit, open: bool) -> void:
	k.box(Vector3(1.10, 1.50, 0.24), "iron", MeshKit.at(Vector3(0, 0.75, -0.30)), 0.04)
	k.box(Vector3(0.86, 1.24, 0.06), "black", MeshKit.at(Vector3(0, 0.66, -0.17)), 0.01)
	if open:
		k.box(Vector3(0.70, 1.10, 0.02), "window_on", MeshKit.at(Vector3(0, 0.62, -0.15)), 0.01, 0.3)
		for i in 3:
			k.box(Vector3(0.78, 0.12, 0.20), "granite", MeshKit.at(Vector3(0, 0.05, 0.02 + i * 0.0) + Vector3(0, -0.04 * i, 0.16 * i)), 0.014)
		return
	for s: float in [-1.0, 1.0]:
		k.box(Vector3(0.42, 1.22, 0.08), "steel", MeshKit.at(Vector3(0.215 * s, 0.66, -0.13)), 0.02)
	for i in 5:
		k.box(Vector3(0.14, 0.10, 0.02), "yellow" if i % 2 == 0 else "black", MeshKit.at(Vector3(-0.28 + i * 0.14, 0.70, -0.08)), 0.003, 0.4)


static func _special(k: MeshKit, d: int) -> void:
	match d:
		5:
			k.box(Vector3(0.62, 0.34, 0.44), "green_tin", MeshKit.at(Vector3(0, 0.50, 0)), 0.03)
			k.box(Vector3(0.66, 0.07, 0.48), "green_tin", MeshKit.at(Vector3(0, 0.69, 0)), 0.02)
			k.box(Vector3(0.10, 0.12, 0.03), "brass", MeshKit.at(Vector3(0, 0.62, 0.24)), 0.008, 0.7)
			k.box(Vector3(0.80, 0.32, 0.60), "wood_dark", MeshKit.at(Vector3(0, 0.16, 0)), 0.03)
		10:
			k.box(Vector3(0.80, 0.70, 0.60), "iron", MeshKit.at(Vector3(0, 0.35, 0)), 0.03)
			k.ball(Vector3(0.36, 0.13, 0.26), "cloth_cream", MeshKit.at(Vector3(0, 0.74, 0)), 7, 0.12)
			k.box(Vector3(0.34, 0.14, 0.24), "blue", MeshKit.at(Vector3(0, 0.84, 0.02), Vector3(0, 12, 0)), 0.02)
			k.ball(Vector3.ONE * 0.022, "cyan_on", MeshKit.at(Vector3(0.10, 0.86, 0.15)), 0, 0, 0.0)
		_:
			k.box(Vector3(0.90, 1.10, 0.50), "mint", MeshKit.at(Vector3(0, 0.55, -0.10)), 0.04)
			for y: float in [0.28, 0.58, 0.88]:
				k.box(Vector3(0.74, 0.24, 0.04), "cream", MeshKit.at(Vector3(0, y, 0.16)), 0.014, 0.8)
				k.ball(Vector3.ONE * 0.03, "brass", MeshKit.at(Vector3(0, y, 0.20)), 0, 0, 0.6)
			k.box(Vector3(0.74, 0.05, 0.04), "moon_on", MeshKit.at(Vector3(0, 1.02, 0.16)), 0.006, 0.0)


static func _works_wall(k: MeshKit, band: int) -> void:
	match band:
		0:  # Warehouse shelving.
			for x: float in [-0.46, 0.46]:
				for z: float in [-0.28, 0.28]:
					k.box(Vector3(0.06, 1.55, 0.06), "orange", MeshKit.at(Vector3(x, 0.775, z)), 0.008, 0.7)
			for y: float in [0.14, 0.72, 1.30]:
				k.box(Vector3(1.0, 0.05, 0.64), "steel", MeshKit.at(Vector3(0, y, 0)), 0.010, 0.7)
			for p: Array in [[-0.24, 0.32, 0.38, 20], [0.22, 0.30, 0.32, -8], [-0.16, 0.88, 0.30, 6], [0.24, 0.92, 0.38, 14], [0.02, 1.48, 0.34, -12]]:
				k.box(Vector3(p[2], p[2] * 0.85, 0.44), "card", MeshKit.at(Vector3(p[0], p[1], 0), Vector3(0, p[3], 0)), 0.014, 0.8)
		1:
			Places._rack(k, 1.62, k.rng.randf() < 0.3)
			k.root.scale = Vector3(1.50, 1, 1.15)
		_:  # Seed drawers under frost.
			k.box(Vector3(1.0, 1.40, 0.62), "mint", MeshKit.at(Vector3(0, 0.70, 0)), 0.03)
			for y in 5:
				for x in 3:
					k.box(Vector3(0.29, 0.22, 0.04), "cream" if (x + y) % 4 else "enamel", MeshKit.at(Vector3(-0.32 + x * 0.32, 0.18 + y * 0.26, 0.315)), 0.012, 0.6)
					k.ball(Vector3.ONE * 0.022, "brass", MeshKit.at(Vector3(-0.32 + x * 0.32, 0.15 + y * 0.26, 0.345)), 0, 0, 0.3)
			k.ball(Vector3(0.48, 0.07, 0.30), "snow", MeshKit.at(Vector3(0, 1.41, 0)), 7, 0.12, 0.8)


static func _works_edge(k: MeshKit, band: int) -> void:
	k.box(Vector3(1.01, 1.9, 1.01), ["brick", "iron", "granite"][band], MeshKit.at(Vector3(0, 0.95, 0)), 0.02, 0.8)
	k.box(Vector3(1.03, 0.12, 1.03), ["steel", "steel", "snow"][band], MeshKit.at(Vector3(0, 1.94, 0)), 0.02, 0.7)


## Two tiles long. The fair table carries what people grew, the other one carries supper.
static func _long_table(k: MeshKit, fair: bool) -> void:
	for x: float in [-0.82, 0.82]:
		k.beam(Vector3(x, 0, -0.30), Vector3(x, 0.74, 0.18), 0.07, 0.07, "wood_dark")
		k.beam(Vector3(x, 0, 0.30), Vector3(x, 0.74, -0.18), 0.07, 0.07, "wood_dark")
	k.box(Vector3(1.96, 0.07, 0.78), "wood", MeshKit.at(Vector3(0, 0.77, 0)), 0.02)
	k.box(Vector3(1.10, 0.02, 0.84), "cloth_cream" if fair else "cloth_red", MeshKit.at(Vector3(0, 0.815, 0)), 0.006)
	for z: float in [-0.42, 0.42]:
		k.box(Vector3(1.10, 0.22, 0.02), "cloth_cream" if fair else "cloth_red", MeshKit.at(Vector3(0, 0.70, z)), 0.006)
	if fair:
		k.fruit(0.25, "pumpkin", Vector3(-0.66, 1.02, 0.02), 9)
		for i in 3:
			k.fruit(0.10, ["tomato", "tomato_purple", "apple"][i], Vector3(-0.22 + i * 0.20, 0.92, 0.14 - 0.10 * (i % 2)), 5)
		k.fruit(0.17, "moon_on", Vector3(0.62, 0.97, -0.06), 6, false)
		# The rosette. There is only ever the one.
		k.cyl(0.09, 0.03, "cloth_gold", MeshKit.at(Vector3(0.18, 0.66, 0.445), Vector3(90, 0, 0)), 12, 0.006)
		for x: float in [-0.04, 0.04]:
			k.box(Vector3(0.05, 0.16, 0.012), "cloth_red", MeshKit.at(Vector3(0.18 + x, 0.55, 0.437), Vector3(0, 0, x * 260)), 0.004)
	else:
		for i in 4:
			var x := -0.72 + i * 0.48
			k.cyl(0.13, 0.025, "cloth_cream", MeshKit.at(Vector3(x, 0.84, 0.19 if i % 2 else -0.19)), 14, 0.006)
			k.cyl(0.05, 0.11, "cloth_teal", MeshKit.at(Vector3(x + 0.19, 0.88, -0.06 if i % 2 else 0.08)), 10, 0.006)
		k.ball(Vector3(0.17, 0.10, 0.11), "apple", MeshKit.at(Vector3(0.02, 0.90, 0.02)), 8, 0.05)


## Five tiles of flags, hung from a pole at the left end to the next pole along.
static func _bunting(k: MeshKit) -> void:
	k.rod(Vector3.ZERO, Vector3(0, 2.7, 0), 0.035, "wood_dark")
	var sag := func(t: float) -> Vector3: return Vector3(t * 5.0, 2.62 - 0.55 * 4.0 * t * (1.0 - t), 0)
	for i in 10:
		k.rod(sag.call(i / 10.0), sag.call((i + 1) / 10.0), 0.012, "cloth_cream")
	for i in 13:
		var p: Vector3 = sag.call((i + 0.5) / 13.0)
		var c: String = ["cloth_red", "cloth_gold", "cloth_teal", "cloth_plum", "cloth_cream"][i % 5]
		k.box(Vector3(0.24, 0.10, 0.012), c, MeshKit.at(p + Vector3(0, -0.07, 0)), 0.003)
		k.box(Vector3(0.15, 0.10, 0.012), c, MeshKit.at(p + Vector3(0, -0.16, 0)), 0.003)
		k.box(Vector3(0.06, 0.09, 0.012), c, MeshKit.at(p + Vector3(0, -0.25, 0)), 0.003)


static func _stall(k: MeshKit) -> void:
	for x: float in [-0.8, 0.8]:
		for z: float in [-0.4, 0.4]:
			k.beam(Vector3(x, 0, z), Vector3(x, 1.75, z), 0.08, 0.08, "wood_dark")
	k.box(Vector3(1.80, 0.08, 0.80), "wood", MeshKit.at(Vector3(0, 0.78, 0.06)), 0.02)
	for i in 12:
		k.box(Vector3(0.16, 0.03, 1.10), "cloth_plum" if i % 2 == 0 else "cloth_gold", MeshKit.at(Vector3(-0.88 + i * 0.16, 1.82, 0.05), Vector3(14, 0, 0)), 0.008, 0.6)
	for i in 5:
		k.fruit(0.09, ["moon_on", "tomato_purple", "apple", "pumpkin", "potato"][i], Vector3(-0.60 + i * 0.30, 0.91, 0.12), 5, false)


# Item icons -------------------------------------------------------------------

## A small hand-sized model of any item, standing at the origin, roughly one unit across.
static func item(k: MeshKit, id: String) -> void:
	var spec: Array = DB.item(id).icon
	var c: String = spec[1]
	match spec[0]:
		"fruit": k.fruit(0.40, c, Vector3(0, 0.38, 0), 5)
		"head":
			k.lettuce(Vector3(0, 0.06, 0), 0.62, "leaf_dark", c if MeshKit.PALETTE[c][0] == MeshKit.LEAF else "cabbage")
			k.ball(Vector3(0.32, 0.28, 0.32), c, MeshKit.at(Vector3(0, 0.34, 0)), 6, 0.10)
		"leafy":
			for i in 11:
				var a := i * 2.4
				k.blade(Vector3(0, 0.05, 0), Vector3(cos(a) * 0.5, 1, sin(a) * 0.5), 0.86, 0.15, 0.16, c if i % 2 else "leaf", 0.65, 0.9)
			k.ring(0.13, 0.04, "cloth_red", MeshKit.at(Vector3(0, 0.22, 0)), 18)
		"root", "forked":
			Crops._carrot(k, MeshKit.at(Vector3(0.16, 0.62, 0), Vector3(0, 0, -34)), 1.15, 1.0 if spec[0] == "root" else 1.7, spec[0] == "forked", c)
		"tuber":
			k.ball(Vector3(0.44, 0.30, 0.34), c, MeshKit.at(Vector3(-0.06, 0.32, 0), Vector3(0, 20, 8)), 3, 0.10)
			k.ball(Vector3(0.28, 0.20, 0.24), c, MeshKit.at(Vector3(0.28, 0.20, 0.26), Vector3(0, -30, 0)), 3, 0.10)
		"berry":
			for p: Array in [[-0.20, 0.26, 0.10], [0.20, 0.26, 0.14], [0.02, 0.58, -0.02]]:
				var at := Vector3(p[0], p[1], p[2])
				k.lathe([Vector2(0, -0.25), Vector2(0.14, -0.10), Vector2(0.18, 0.07), Vector2(0.09, 0.16), Vector2(0, 0.17)], c, MeshKit.at(at), 16, 0.0)
				for i in 5:
					var a := TAU * i / 5
					k.blade(at + Vector3(0, 0.15, 0), Vector3(cos(a), 0.3, sin(a)), 0.15, 0.045, 0.04, "leaf", 0.45, 0.6)
		"cob": 
			Crops._cob(k, Transform3D(MeshKit.between(Vector3.ZERO, Vector3(0.5, 1, 0.1)).basis, Vector3(-0.22, 0.08, 0)), 0.92, 0.18, c == "yellow")
			for i in 4:
				var a := PI * 0.6 + i * 0.9
				k.blade(Vector3(-0.22, 0.06, 0), Vector3(cos(a) * 0.9 + 0.3, 0.9, sin(a) * 0.9), 0.60, 0.15, 0.10, "husk", 0.5, 0.9)
		"sheaf":
			for i in 13:
				var a := (i - 6) * 0.085
				var top := Vector3(a * 6.0 * 0.16, 0.86 - absf(a) * 0.18, 0.05 * (i % 3 - 1))
				k.rod(Vector3(-a * 0.35, 0.0, 0), top, 0.018, "cloth_gold", 1.0, 0.6)
				k.ball(Vector3(0.045, 0.13, 0.045), c, MeshKit.at(top, Vector3(0, 0, -a * 70)), 0, 0, 0.8)
			k.ring(0.13, 0.04, "cloth_red", MeshKit.at(Vector3(0, 0.36, 0)), 18)
		"gourd":
			if c == "moon_on":
				k.ball(Vector3(0.46, 0.38, 0.46), c, MeshKit.at(Vector3(0, 0.38, 0)), 9, 0.07)
			else:
				for i in 10:
					var a := TAU * i / 10
					k.ball(Vector3(0.24, 0.37, 0.18), (spec[2] if spec.size() > 2 and i % 2 else c), Transform3D(Basis(Vector3.UP, -a), Vector3(0, 0.37, 0) + Vector3(cos(a), 0, sin(a)) * 0.30), 0, 0, 0.8)
			k.tube(MeshKit.smooth_path([Vector3(0, 0.62, 0), Vector3(0.02, 0.80, 0), Vector3(0.14, 0.88, 0.03)]), 0.07, "husk", 0.65, 8)
		"sunflower":
			var f := Transform3D(MeshKit.between(Vector3.ZERO, Vector3(0.1, 0.35, 1)).basis, Vector3(0, 0.52, 0))
			for i in 15:
				var a := TAU * i / 15
				var d := (f.basis * Vector3(cos(a), 0.15, sin(a))).normalized()
				var p := PackedVector3Array()
				for j in 5:
					p.append(f * Vector3(cos(a) * 0.20, 0, sin(a) * 0.20) + d * 0.30 * j / 4.0)
				k.leaf(p, 0.072, c, 0.5, f.basis.y, 0.9)
			k.lathe([Vector2(0, -0.05), Vector2(0.16, -0.04), Vector2(0.25, 0.0), Vector2(0.14, 0.08), Vector2(0, 0.09)], "leather", f, 22, 0.01)
		"flower":
			for p: Array in [[-0.16, 0.66, 0.0], [0.18, 0.78, -0.04], [0.04, 0.50, 0.14]]:
				k.flower(Vector3(p[0] * 0.3, 0, p[2]), p[1], c, 8, 0.17)
		"mushroom":
			for p: Array in [[-0.10, 0.0, 1.0], [0.28, 0.12, 0.66]]:
				var at := MeshKit.at(Vector3(p[0], 0, p[1]), Vector3(0, 0, -6))
				k.lathe([Vector2(0, 0), Vector2(0.11, 0), Vector2(0.08, 0.3), Vector2(0.14, 0.44), Vector2(0.38, 0.62), Vector2(0.34, 0.68), Vector2(0.10, 0.58), Vector2(0, 0.58)].map(func(v: Vector2) -> Vector2: return v * p[2]), c, at, 20, 0.012)
		"nut":
			for p: Array in [[-0.18, 0.24, 0.06], [0.20, 0.24, 0.10], [0.0, 0.46, -0.04]]:
				k.lathe([Vector2(0, -0.20), Vector2(0.15, -0.12), Vector2(0.19, 0.04), Vector2(0, 0.24)], c, MeshKit.at(Vector3(p[0], p[1], p[2])), 16, 0.0)
				k.lathe([Vector2(0, -0.23), Vector2(0.16, -0.16), Vector2(0.20, -0.02), Vector2(0.17, -0.02), Vector2(0, -0.1)], "husk", MeshKit.at(Vector3(p[0], p[1], p[2])), 10, 0.01)
		"fish": Places._fish(k, MeshKit.at(Vector3(0.10, 0.42, 0), Vector3(0, -18, 18)), 1.50, c)
		"eel": k.tube(MeshKit.smooth_path([Vector3(-0.5, 0.20, 0), Vector3(-0.22, 0.52, 0.05), Vector3(0.10, 0.24, 0), Vector3(0.36, 0.60, 0.05), Vector3(0.52, 0.62, 0.1)]), 0.10, c, 0.8, 12)
		"egg": k.ball(Vector3(0.30, 0.38, 0.30), c, MeshKit.at(Vector3(0, 0.38, 0)))
		"bottle":
			k.lathe([Vector2(0, 0), Vector2(0.22, 0), Vector2(0.24, 0.06), Vector2(0.24, 0.52), Vector2(0.10, 0.72), Vector2(0.10, 0.88), Vector2(0, 0.88)], c, MeshKit.at(Vector3.ZERO, Vector3(0, 0, -8)), 20, 0.014)
			k.cyl(0.12, 0.09, "blue", MeshKit.at(Vector3(0.13, 0.90, 0), Vector3(0, 0, -8)), 16, 0.012)
		"jar":
			k.cyl(0.29, 0.50, c, MeshKit.at(Vector3(0, 0.30, 0)), 22, 0.02)
			k.lathe([Vector2(0, 0), Vector2(0.33, 0), Vector2(0.33, 0.54), Vector2(0.26, 0.64), Vector2(0.26, 0.68)], "glass", Transform3D.IDENTITY, 24, 0.012)
			k.cyl(0.30, 0.13, "cloth_red", MeshKit.at(Vector3(0, 0.72, 0)), 22, 0.03)
			k.box(Vector3(0.28, 0.20, 0.02), "cloth_cream", MeshKit.at(Vector3(0, 0.30, 0.33)), 0.004, 0.6)
		"log":
			for p: Array in [[-0.17, 0.16, 0.0], [0.19, 0.16, 0.04], [0.01, 0.46, 0.02]]:
				k.cyl(0.17, 0.90, c, MeshKit.at(Vector3(p[0], p[1], p[2]), Vector3(90, 24, 0)), 16, 0.02)
				k.cyl(0.11, 0.91, "crust", MeshKit.at(Vector3(p[0], p[1], p[2]), Vector3(90, 24, 0)), 14, 0.005)
		"rock":
			k.rock(0.44, Vector3(-0.04, 0.24, 0), c)
			k.rock(0.24, Vector3(0.34, 0.12, 0.22), c)
		"bundle":
			for i in 13:
				var a := i * 2.4
				k.blade(Vector3(cos(a) * 0.05, 0.02, sin(a) * 0.05), Vector3(cos(a) * 0.35, 1, sin(a) * 0.35), 0.84, 0.060, 0.10, c if i % 3 else "leaf_gold", 0.5, 0.8)
			k.ring(0.13, 0.045, "leather", MeshKit.at(Vector3(0, 0.32, 0)), 18)
		"heap":
			for i in 18:
				var a := i * 2.4
				var r := 0.40 * sqrt(i / 18.0)
				k.rock(0.17, Vector3(cos(a) * r, 0.42 - r * 0.9, sin(a) * r), c)
			k.sprout(Vector3(0, 0.46, 0), 0.34)
		"scrap":
			for i in 6:
				k.box(Vector3(0.40, 0.09, 0.26), c, MeshKit.at(Vector3(0.10 * cos(i * 2.0), 0.08 + i * 0.10, 0.08 * sin(i * 2.0)), Vector3(10 * (i % 3 - 1), i * 50, 12 * (i % 2))), 0.018)
			k.tube(MeshKit.smooth_path([Vector3(-0.34, 0.08, 0.20), Vector3(-0.10, 0.40, 0.30), Vector3(0.24, 0.10, 0.34)]), 0.030, c)
		"bar":
			for p: Array in [[-0.16, 0.0, 0.0], [0.20, 0.0, 0.02], [0.02, 0.20, 0.01]]:
				k.prism(PackedVector2Array([Vector2(-0.17, 0), Vector2(0.17, 0), Vector2(0.12, 0.19), Vector2(-0.12, 0.19)]), 0.72, 0.02, c, MeshKit.at(Vector3(p[0], p[1], p[2]), Vector3(0, 22, 0)))
		"gear": Places._gear(k, MeshKit.at(Vector3(0, 0.42, 0), Vector3(66, 12, 0)), 0.44, c)
		"coil":
			for i in 5:
				k.ring(0.26 + 0.02 * (i % 2), 0.050, c, MeshKit.at(Vector3(0, 0.10 + i * 0.085, 0)), 26)
			k.tube(MeshKit.smooth_path([Vector3(0.26, 0.42, 0), Vector3(0.42, 0.56, 0.1), Vector3(0.44, 0.78, 0.05)]), 0.045, c)
		"spring":
			var p := PackedVector3Array()
			for i in 73:
				p.append(Vector3(cos(i * 0.52) * 0.22, 0.05 + i * 0.0115, sin(i * 0.52) * 0.22))
			k.tube(p, 0.045, c, 1.0, 8)
		"board":
			var xf := MeshKit.at(Vector3(0, 0.44, 0), Vector3(-18, 20, 6))
			k.box(Vector3(0.82, 0.66, 0.05), c, xf, 0.014)
			for t: Array in [[-0.16, 0.10, 0.26, 0.22], [0.22, 0.16, 0.16, 0.12], [0.18, -0.14, 0.28, 0.14], [-0.22, -0.18, 0.12, 0.12]]:
				k.box(Vector3(t[2], t[3], 0.08), "black", xf * MeshKit.at(Vector3(t[0], t[1], 0.03)), 0.012, 0.7)
			for i in 7:
				k.box(Vector3(0.05, 0.08, 0.06), "brass", xf * MeshKit.at(Vector3(-0.30 + i * 0.10, -0.33, 0)), 0.006, 0.4)
		"battery":
			k.box(Vector3(0.70, 0.52, 0.42), c, MeshKit.at(Vector3(0, 0.27, 0)), 0.04)
			k.box(Vector3(0.74, 0.10, 0.46), "steel", MeshKit.at(Vector3(0, 0.56, 0)), 0.02)
			k.cyl(0.07, 0.13, "red", MeshKit.at(Vector3(-0.20, 0.66, 0)), 14, 0.012)
			k.cyl(0.07, 0.13, "black", MeshKit.at(Vector3(0.20, 0.66, 0)), 14, 0.012)
			k.prism(PackedVector2Array([Vector2(-0.02, 0.15), Vector2(0.08, 0.15), Vector2(0.03, 0.03), Vector2(0.10, 0.03), Vector2(-0.05, -0.15), Vector2(-0.01, -0.01), Vector2(-0.08, -0.01)]), 0.02, 0.003, "yellow", MeshKit.at(Vector3(0, 0.28, 0.215)), PackedByteArray(), Vector3.ONE, 0.5)
		"pane":
			var xf := MeshKit.at(Vector3(0, 0.44, 0), Vector3(-8, 24, 0))
			k.box(Vector3(0.66, 0.76, 0.03), "pane", xf, 0.006)
			for s: float in [-1.0, 1.0]:
				k.box(Vector3(0.06, 0.84, 0.07), "cream", xf * MeshKit.at(Vector3(0.35 * s, 0, 0)), 0.012)
				k.box(Vector3(0.74, 0.06, 0.07), "cream", xf * MeshKit.at(Vector3(0, 0.40 * s, 0)), 0.012)
		"fan":
			var xf := MeshKit.at(Vector3(0, 0.44, 0), Vector3(-10, 22, 0))
			for s in 4:
				k.box(Vector3(0.82, 0.10, 0.20), c, xf * Transform3D(Basis(Vector3.BACK, s * PI * 0.5), Basis(Vector3.BACK, s * PI * 0.5) * Vector3(0, 0.36, 0)), 0.02)
			for i in 7:
				k.prism(PackedVector2Array([Vector2(0.07, -0.04), Vector2(0.28, -0.09), Vector2(0.31, 0.03), Vector2(0.18, 0.08), Vector2(0.07, 0.05)]), 0.025, 0.006, "cream", xf * Transform3D(Basis(Vector3.BACK, TAU * i / 7) * Basis(Vector3.RIGHT, 0.4), Vector3(0, 0, 0.05)), PackedByteArray(), Vector3.ONE, 0.8)
			k.cyl(0.10, 0.12, "iron", xf * MeshKit.at(Vector3(0, 0, 0.06), Vector3(90, 0, 0)), 16, 0.012)
		"dial":
			var xf := MeshKit.at(Vector3(0, 0.44, 0), Vector3(70, 16, 0))
			k.lathe([Vector2(0, -0.16), Vector2(0.34, -0.16), Vector2(0.40, -0.05), Vector2(0.40, 0.05), Vector2(0.36, 0.09), Vector2(0, 0.09)], c, xf, 30, 0.02)
			k.cyl(0.31, 0.02, "cream", xf * MeshKit.at(Vector3(0, 0.10, 0)), 28, 0.004)
			for i in 12:
				k.box(Vector3(0.022, 0.012, 0.065), "black", xf * Transform3D(Basis(Vector3.UP, TAU * i / 12), Basis(Vector3.UP, TAU * i / 12) * Vector3(0, 0.113, 0.245)), 0.002, 0.0)
			k.box(Vector3(0.05, 0.05, 0.28), "red" if c != "red" else "brass", xf * MeshKit.at(Vector3(0, 0.14, 0), Vector3(0, 38, 0)), 0.014, 0.8)
		"boot":
			k.lathe([Vector2(0, 0.1), Vector2(0.18, 0.1), Vector2(0.17, 0.5), Vector2(0.21, 0.78), Vector2(0.16, 0.78), Vector2(0, 0.6)], c, MeshKit.at(Vector3(-0.12, 0, 0)), 18, 0.02)
			k.ball(Vector3(0.34, 0.18, 0.18), c, MeshKit.at(Vector3(0.08, 0.16, 0)))
			k.box(Vector3(0.66, 0.08, 0.34), "black", MeshKit.at(Vector3(0.06, 0.04, 0)), 0.02)
		"arm":
			k.rod(Vector3(-0.34, 0.10, 0), Vector3(-0.02, 0.50, 0), 0.10, c)
			k.ball(Vector3.ONE * 0.15, "orange", MeshKit.at(Vector3(-0.02, 0.50, 0)))
			k.rod(Vector3(-0.02, 0.50, 0), Vector3(0.28, 0.62, 0), 0.08, c)
			Folk._claw(k, MeshKit.at(Vector3(0.30, 0.63, 0), Vector3(0, 0, -62)), 1.7)
		"bowl":
			k.cyl(0.38, 0.05, c, MeshKit.at(Vector3(0, 0.37, 0)), 26, 0.01)
			k.ball(Vector3(0.28, 0.14, 0.28), c, MeshKit.at(Vector3(0, 0.38, 0)), 7, 0.12)
			k.lathe([Vector2(0, 0), Vector2(0.18, 0), Vector2(0.20, 0.06), Vector2(0.38, 0.22), Vector2(0.45, 0.40), Vector2(0.40, 0.40), Vector2(0, 0.3)], "cloth_teal", Transform3D.IDENTITY, 28, 0.014)
			k.blade(Vector3(0.05, 0.50, 0.05), Vector3(0.6, 0.7, 0.2), 0.22, 0.06, 0.02, "leaf")
		"pie":
			k.lathe([Vector2(0, 0.02), Vector2(0.32, 0.02), Vector2(0.46, 0.20), Vector2(0.42, 0.24), Vector2(0, 0.2)], "steel", Transform3D.IDENTITY, 30, 0.012)
			k.ball(Vector3(0.40, 0.17, 0.40), c, MeshKit.at(Vector3(0, 0.22, 0)))
			for i in 14:
				var a := TAU * i / 14
				k.ball(Vector3(0.085, 0.065, 0.085), c, MeshKit.at(Vector3(cos(a) * 0.41, 0.25, sin(a) * 0.41)), 0, 0, 0.6)
			for i in 3:
				k.box(Vector3(0.18, 0.02, 0.035), "leather", MeshKit.at(Vector3(0.0, 0.385, -0.09 + i * 0.09), Vector3(0, 24, 0)), 0.004, 0.0)
		"bread":
			k.ball(Vector3(0.48, 0.27, 0.27), c, MeshKit.at(Vector3(0, 0.28, 0), Vector3(0, 22, 0)))
			for i in 4:
				k.box(Vector3(0.05, 0.025, 0.28), "cloth_cream", MeshKit.at(Vector3(0, 0.28, 0), Vector3(0, 22, 0)) * MeshKit.at(Vector3(-0.24 + i * 0.16, 0.245 - absf(i - 1.5) * 0.025, 0), Vector3(0, 24, 0)), 0.008, 0.3)
		"wedge":
			k.prism(PackedVector2Array([Vector2(-0.42, -0.24), Vector2(0.42, -0.02), Vector2(-0.30, 0.30)]), 0.34, 0.02, c, MeshKit.at(Vector3(0, 0.20, 0), Vector3(-90, 0, 0)))
			for p in [Vector3(-0.14, 0.24, 0.20), Vector3(0.10, 0.16, 0.10), Vector3(-0.30, 0.13, 0.19)]:
				k.ball(Vector3(0.05, 0.05, 0.03), "cloth_gold", MeshKit.at(p), 0, 0, 0.2)
		"crate": _chest(k)
		"model":
			var g := k.group(Vector3.ZERO, Vector3.ZERO, "M")
			build(c, g)
		"slab": build("path", k)
		"sprout":
			k.ball(Vector3(0.28, 0.14, 0.28), "soil_rich", MeshKit.at(Vector3(0, 0.08, 0)))
			k.sprout(Vector3(0, 0.15, 0), 0.72, 3)
		"packet":
			var xf := MeshKit.at(Vector3(0, 0.46, 0), Vector3(-10, 16, -5))
			k.box(Vector3(0.58, 0.80, 0.07), "cloth_cream", xf, 0.012)
			k.box(Vector3(0.58, 0.16, 0.085), c if MeshKit.PALETTE[c][0] != MeshKit.GLASS else "blue", xf * MeshKit.at(Vector3(0, 0.33, 0)), 0.012, 0.7)
			k.ball(Vector3(0.17, 0.16, 0.04), c, xf * MeshKit.at(Vector3(0, -0.02, 0.04)), 5, 0.1, 0.8)
			for s: float in [-1.0, 1.0]:
				k.blade(xf * Vector3(0, 0.13, 0.05), xf.basis * Vector3(s, 0.8, 0.1), 0.14, 0.04, 0.02, "leaf", 0.5, 0.6)
			for i in 3:
				k.ball(Vector3(0.045, 0.03, 0.06), "seed", MeshKit.at(Vector3(0.28 + i * 0.07, 0.04, 0.24 - i * 0.07), Vector3(0, i * 50, 0)), 0, 0, 0.6)
		"paper":
			var xf := MeshKit.at(Vector3(0, 0.44, 0), Vector3(-14, 18, 5))
			k.box(Vector3(0.66, 0.78, 0.025), "cloth_cream", xf, 0.004)
			k.box(Vector3(0.54, 0.34, 0.02), c, xf * MeshKit.at(Vector3(0, 0.15, 0.012)), 0.003, 0.5)
			for i in 3:
				k.box(Vector3(0.46 - i * 0.08, 0.025, 0.02), "cloth_navy", xf * MeshKit.at(Vector3(-0.03 - i * 0.03, -0.12 - i * 0.09, 0.012)), 0.002, 0.0)
		"tape":
			var xf := MeshKit.at(Vector3(0, 0.42, 0), Vector3(-16, 18, 0))
			k.box(Vector3(0.86, 0.56, 0.12), "black", xf, 0.03)
			k.box(Vector3(0.70, 0.30, 0.14), c, xf * MeshKit.at(Vector3(0, 0.07, 0)), 0.02, 0.7)
			for s: float in [-1.0, 1.0]:
				k.cyl(0.085, 0.16, "cream", xf * MeshKit.at(Vector3(0.18 * s, 0.05, 0), Vector3(90, 0, 0)), 16, 0.01)
		"camera":
			k.box(Vector3(0.80, 0.48, 0.28), c, MeshKit.at(Vector3(0, 0.32, 0)), 0.04)
			k.box(Vector3(0.80, 0.13, 0.30), "steel", MeshKit.at(Vector3(0, 0.54, 0)), 0.03)
			k.box(Vector3(0.24, 0.12, 0.22), "steel", MeshKit.at(Vector3(0, 0.65, 0)), 0.03)
			k.lathe([Vector2(0, 0), Vector2(0.20, 0), Vector2(0.20, 0.14), Vector2(0.15, 0.17), Vector2(0.14, 0.12), Vector2(0, 0.12)], "iron", MeshKit.at(Vector3(0, 0.32, 0.13), Vector3(90, 0, 0)), 22, 0.012)
			k.ball(Vector3(0.13, 0.05, 0.13), "teal", MeshKit.at(Vector3(0, 0.32, 0.26), Vector3(90, 0, 0)), 0, 0, 0.5)
		"phone":
			k.lathe([Vector2(0, 0), Vector2(0.42, 0), Vector2(0.38, 0.12), Vector2(0.20, 0.38), Vector2(0, 0.40)], c, Transform3D.IDENTITY, 4, 0.03, 1.0, Vector2(1, 0.9))
			k.cyl(0.18, 0.03, "cream", MeshKit.at(Vector3(0, 0.25, 0.21), Vector3(52, 0, 0)), 22, 0.006)
			for s: float in [-1.0, 1.0]:
				k.ball(Vector3(0.13, 0.11, 0.13), c, MeshKit.at(Vector3(0.38 * s, 0.50, 0)))
			k.tube(MeshKit.smooth_path([Vector3(-0.38, 0.54, 0), Vector3(-0.2, 0.64, 0), Vector3(0.2, 0.64, 0), Vector3(0.38, 0.54, 0)]), 0.070, c)
		"key":
			k.ring(0.19, 0.055, c, MeshKit.at(Vector3(-0.24, 0.56, 0), Vector3(90, 0, 0)), 24)
			k.rod(Vector3(-0.10, 0.44, 0), Vector3(0.38, 0.08, 0), 0.050, c)
			k.box(Vector3(0.09, 0.17, 0.05), c, MeshKit.at(Vector3(0.26, 0.06, 0), Vector3(0, 0, -37)), 0.01)
			k.box(Vector3(0.09, 0.13, 0.05), c, MeshKit.at(Vector3(0.38, -0.01, 0), Vector3(0, 0, -37)), 0.01)
		"knight":
			k.lathe([Vector2(0, 0), Vector2(0.30, 0), Vector2(0.30, 0.08), Vector2(0.18, 0.16), Vector2(0.15, 0.26), Vector2(0, 0.26)], c, Transform3D.IDENTITY, 22, 0.014)
			k.prism(PackedVector2Array([Vector2(-0.18, 0.22), Vector2(0.16, 0.22), Vector2(0.08, 0.46), Vector2(0.30, 0.52), Vector2(0.32, 0.64), Vector2(0.10, 0.82), Vector2(0.02, 0.92), Vector2(-0.06, 0.82), Vector2(-0.22, 0.60)]), 0.20, 0.03, c)
		"bell":
			k.lathe([Vector2(0, 0.10), Vector2(0.38, 0.10), Vector2(0.40, 0.15), Vector2(0.26, 0.34), Vector2(0.20, 0.56), Vector2(0, 0.64)], c, Transform3D.IDENTITY, 26, 0.014)
			k.ball(Vector3.ONE * 0.09, "iron", MeshKit.at(Vector3(0, 0.08, 0)))
			k.rod(Vector3(0, 0.62, 0), Vector3(0, 0.96, 0), 0.055, "wood" if c == "brass" else "steel")
		"typewriter":
			k.prism(PackedVector2Array([Vector2(-0.34, 0), Vector2(0.36, 0), Vector2(0.36, 0.12), Vector2(0.02, 0.32), Vector2(-0.34, 0.38)]), 0.80, 0.03, c, MeshKit.at(Vector3.ZERO, Vector3(0, -90, 0)))
			k.cyl(0.085, 0.94, "black", MeshKit.at(Vector3(0, 0.45, -0.18), Vector3(0, 0, 90)), 18, 0.014)
			k.box(Vector3(0.54, 0.40, 0.015), "cloth_cream", MeshKit.at(Vector3(0, 0.66, -0.22), Vector3(-12, 0, 0)), 0.003)
			for r in 3:
				for i in 7:
					k.cyl(0.034, 0.04, "cream", MeshKit.at(Vector3(-0.27 + i * 0.09, 0.28 - r * 0.055, 0.07 + r * 0.09), Vector3(28, 0, 0)), 10, 0.005)
		"disc":
			var xf := MeshKit.at(Vector3(0, 0.46, 0), Vector3(66, 14, 0))
			k.cyl(0.46, 0.03, c, xf, 36, 0.008)
			for r: float in [0.24, 0.32, 0.40]:
				k.ring(r, 0.006, "iron", xf * MeshKit.at(Vector3(0, 0.016, 0)), 32, 0.0)
			k.cyl(0.15, 0.04, "red", xf, 22, 0.005)
		"cup":
			k.lathe([Vector2(0, 0.08), Vector2(0.16, 0.08), Vector2(0.28, 0.24), Vector2(0.32, 0.52), Vector2(0.28, 0.52), Vector2(0, 0.3)], c, Transform3D.IDENTITY, 24, 0.014)
			k.cyl(0.42, 0.05, c, MeshKit.at(Vector3(0, 0.03, 0)), 26, 0.014)
			k.ring(0.12, 0.035, c, MeshKit.at(Vector3(0.36, 0.34, 0), Vector3(90, 0, 0)), 18)
			k.ring(0.305, 0.018, "blue", MeshKit.at(Vector3(0, 0.44, 0)), 26, 0.3)
		"tool":
			var g := k.group(Vector3(-0.30, 0.10, 0), Vector3(0, 62, 0) if c == "can" else Vector3(0, 58, -40), "T")
			g.root.scale = Vector3.ONE if c in ["can", "rod"] else Vector3(1.9, 1.0, 1.35)
			g.bare = true
			tool(g, c, 0)
		_: push_error("No icon shape: %s" % spec[0])


const TIER_METAL := ["iron", "copper", "steel", "brass"]


## Tools are built with the grip at the origin, pointing up +Y, blade towards +Z.
static func tool(k: MeshKit, id: String, tier: int) -> void:
	var m: String = TIER_METAL[tier]
	match id:
		"hoe":
			k.rod(Vector3(0, -0.22, 0), Vector3(0, 0.84, 0), 0.030, "wood")
			k.prism(PackedVector2Array([Vector2(-0.14, -0.13), Vector2(0.14, -0.13), Vector2(0.10, 0.07), Vector2(-0.10, 0.07)]), 0.035, 0.008, m, MeshKit.at(Vector3(0, 0.78, 0.14), Vector3(-58, 0, 0)))
			k.cyl(0.045, 0.10, m, MeshKit.at(Vector3(0, 0.82, 0)), 12, 0.01)
		"axe":
			k.rod(Vector3(0, -0.22, 0), Vector3(0, 0.76, 0), 0.032, "wood")
			k.prism(PackedVector2Array([Vector2(-0.08, -0.07), Vector2(0.10, -0.06), Vector2(0.26, -0.16), Vector2(0.28, 0.14), Vector2(0.10, 0.07), Vector2(-0.08, 0.07)]), 0.07, 0.014, m, Transform3D(Basis(Vector3.UP, -PI * 0.5), Vector3(0, 0.66, 0)))
		"pick":
			k.rod(Vector3(0, -0.22, 0), Vector3(0, 0.78, 0), 0.032, "wood")
			k.tube(MeshKit.smooth_path([Vector3(0, 0.58, -0.36), Vector3(0, 0.72, -0.16), Vector3(0, 0.76, 0), Vector3(0, 0.72, 0.16), Vector3(0, 0.58, 0.36)]), 0.050, m, 1.0, 10)
			k.cyl(0.062, 0.12, m, MeshKit.at(Vector3(0, 0.74, 0)), 12, 0.01)
		"sickle":
			k.rod(Vector3(0, -0.16, 0), Vector3(0, 0.12, 0), 0.036, "red")
			var p := PackedVector3Array()
			for i in 12:
				var a := lerpf(-1.35, 1.75, i / 11.0)
				p.append(Vector3(0, 0.44 + sin(a) * 0.30, 0.04 + cos(a) * 0.27))
			k.leaf(p, 0.055, m, 0.35, Vector3(1, 0, 0), 1.0)
			k.rod(Vector3(0, 0.10, 0), Vector3(0, 0.18, 0.06), 0.022, m)
		"can":
			var g := k.group(Vector3(0, -0.30, 0.10), Vector3(0, -90, 0), "C")
			g.root.scale = Vector3.ONE * 0.55
			g.bare = true
			FarmItems._drone_can(g)
			if tier > 0:
				g.ring(0.43, 0.03, m, MeshKit.at(Vector3(-0.08, 0.36, 0)), 30)
		"rod":
			k.rod(Vector3(0, -0.22, 0), Vector3(0, 0.12, 0), 0.034, "red")
			k.tube(MeshKit.smooth_path([Vector3(0, 0.10, 0), Vector3(0, 0.80, 0.03), Vector3(0, 1.40, 0.16)]), 0.020, "wood", 0.35, 8)
			k.cyl(0.060, 0.06, m, MeshKit.at(Vector3(0.05, 0.10, 0), Vector3(0, 0, 90)), 14, 0.008)
