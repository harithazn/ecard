class_name Crops
extends RefCounted
## Shop produce and the lost varieties the player brings back.


static func build(id: String, k: MeshKit) -> void:
	match id:
		"shop_tomato": _shop_tomato(k)
		"shop_carrot": _shop_carrot(k)
		"purple_tomato": _tomato_plant(k)
		"knobbly_carrot": _knobbly_carrot(k)
		"sour_apple": _apple_tree(k)
		"ember_corn": _ember_corn(k)
		"striped_pumpkin": _pumpkin(k)
		"blue_potato": _potato(k)
		"giant_sunflower": _sunflower(k)
		"moon_melon": _moon_melon(k)
		_: push_error("Unknown crop: %s" % id)


## Raised bed of turned earth.
static func _bed(k: MeshKit, r: Vector2, clods := 16) -> void:
	k.lathe([Vector2(0, 0.0), Vector2(1.0, 0.0), Vector2(0.86, 0.085), Vector2(0.5, 0.12), Vector2(0, 0.13)], "soil_rich", Transform3D(Basis.from_scale(Vector3(r.x, 1, r.y)), Vector3.ZERO), 26, 0.01, 0.8)
	for i in clods:
		var a := TAU * i / clods + k.rng.randf() * 0.3
		var q := k.rng.randf_range(0.82, 0.98)
		k.rock(k.rng.randf_range(0.035, 0.07), Vector3(cos(a) * r.x * q, 0.04, sin(a) * r.y * q), "soil_rich")


## Compound leaf: a stalk with paired leaflets and one at the tip.
static func _frond(k: MeshKit, from: Vector3, dir: Vector3, length: float, id: String, pairs := 2, droop := 0.35) -> void:
	var path := PackedVector3Array()
	for i in 7:
		var t := i / 6.0
		path.append(from + dir.normalized() * length * t + Vector3.DOWN * droop * length * t * t)
	k.tube(path, length * 0.022, "leaf_dark", 0.5, 6, false, 0.5)
	var side := dir.normalized().cross(Vector3.UP).normalized()
	for i in pairs:
		var at: Vector3 = path[2 + i * 2]
		for s: float in [-1.0, 1.0]:
			k.blade(at, dir.normalized() * 0.6 + side * s + Vector3.UP * 0.25, length * (0.42 - 0.06 * i), length * 0.13, length * 0.14, id, 0.45, 0.6)
	k.blade(path[6], path[6] - path[5], length * 0.44, length * 0.16, length * 0.12, id, 0.45, 0.6)


static func _big_leaf(k: MeshKit, from: Vector3, yaw: float, rise: float, r: float, id: String) -> void:
	var d := Vector3(cos(yaw), 0, sin(yaw))
	var tip := from + d * r * 0.5 + Vector3.UP * rise
	k.tube(MeshKit.smooth_path([from, from + d * r * 0.18 + Vector3.UP * rise * 0.7, tip]), 0.016, "leaf_dark", 0.8, 7, false, 0.6)
	for i in 5:
		var a := yaw + (i - 2) * 0.62
		k.blade(tip, Vector3(cos(a), 0.22, sin(a)), r * (1.0 - absf(i - 2.0) * 0.13), r * 0.26, r * 0.24, id, 0.5, 0.7)


static func _shop_tomato(k: MeshKit) -> void:
	k.slab(1.5, 1.2)
	var g := k.group(Vector3(0, 0, 0), Vector3(0, 12, 0), "Punnet")
	g.box(Vector3(1.02, 0.07, 0.72), "shell", MeshKit.at(Vector3(0, 0.05, 0)), 0.03)
	for s: float in [-1.0, 1.0]:
		g.box(Vector3(1.06, 0.20, 0.05), "shell", MeshKit.at(Vector3(0, 0.13, 0.36 * s)), 0.02)
		g.box(Vector3(0.05, 0.20, 0.72), "shell", MeshKit.at(Vector3(0.505 * s, 0.13, 0)), 0.02)
	for x in 3:
		for z in 2:
			var p := Vector3(-0.32 + x * 0.32, 0.235, -0.16 + z * 0.32)
			g.ball(Vector3(0.152, 0.140, 0.152), "tomato", MeshKit.at(p))
			for i in 4:
				g.box(Vector3(0.085, 0.010, 0.022), "leaf_dark", MeshKit.at(p + Vector3(0, 0.143, 0), Vector3(0, 45 * i, 0)), 0.003, 0.3)
	# Plastic film and a label with a barcode.
	g.box(Vector3(1.02, 0.19, 0.70), "glass", MeshKit.at(Vector3(0, 0.325, 0)), 0.05)
	g.box(Vector3(0.44, 0.012, 0.24), "cream", MeshKit.at(Vector3(0.22, 0.428, 0.18), Vector3(0, 0, 0)), 0.002, 0.7)
	g.box(Vector3(0.44, 0.014, 0.07), "blue", MeshKit.at(Vector3(0.22, 0.430, 0.095)), 0.002, 0.3)
	for i in 11:
		g.box(Vector3([0.006, 0.014, 0.009][i % 3], 0.004, 0.10), "black", MeshKit.at(Vector3(0.07 + i * 0.028, 0.437, 0.205)), 0.0005, 0.0)


static func _shop_carrot(k: MeshKit) -> void:
	k.slab(1.5, 1.2)
	var g := k.group(Vector3(0, 0.0, 0), Vector3(0, -24, 0), "Pack")
	g.box(Vector3(1.16, 0.05, 0.74), "shell", MeshKit.at(Vector3(0, 0.03, 0)), 0.02)
	for i in 5:
		var z := -0.26 + i * 0.13
		g.lathe([Vector2(0, 0), Vector2(0.020, 0.01), Vector2(0.050, 0.45), Vector2(0.062, 0.78), Vector2(0.045, 0.83), Vector2(0, 0.835)], "carrot", MeshKit.at(Vector3(0.44, 0.115, z), Vector3(0, 0, 90)), 18, 0.006)
		g.cyl(0.022, 0.05, "leaf_dark", MeshKit.at(Vector3(-0.41, 0.115, z), Vector3(0, 0, 90)), 10, 0.004)
	g.box(Vector3(1.10, 0.15, 0.68), "glass", MeshKit.at(Vector3(0, 0.125, 0)), 0.05)
	g.box(Vector3(0.30, 0.012, 0.74), "blue", MeshKit.at(Vector3(0.08, 0.208, 0)), 0.002, 0.7)
	g.box(Vector3(0.20, 0.014, 0.30), "cream", MeshKit.at(Vector3(0.08, 0.211, 0.13)), 0.002, 0.4)
	for i in 9:
		g.box(Vector3(0.12, 0.004, [0.006, 0.014, 0.009][i % 3]), "black", MeshKit.at(Vector3(0.08, 0.220, 0.02 + i * 0.027)), 0.0005, 0.0)


static func _tomato_plant(k: MeshKit) -> void:
	k.plinth(Vector2(0.85, 0.80), 7)
	_bed(k, Vector2(0.52, 0.48))
	k.rod(Vector3(0.05, 0, -0.06), Vector3(0.02, 1.52, -0.08), 0.024, "wood")
	var stem := MeshKit.smooth_path([Vector3(0, 0.1, 0), Vector3(0.05, 0.42, 0.02), Vector3(-0.02, 0.80, -0.01), Vector3(0.04, 1.14, -0.03), Vector3(0.0, 1.38, -0.03)])
	k.tube(stem, 0.030, "leaf_dark", 0.5)
	for y: float in [0.55, 1.05]:
		k.ring(0.05, 0.012, "cloth_red", MeshKit.at(Vector3(0.03, y, -0.04), Vector3(12, 0, 10)), 14, 0.6)
	for i in 11:
		var a := i * 2.4 + 0.4
		_frond(k, Vector3(0.01, 0.34 + i * 0.096, -0.01), Vector3(cos(a), 0.55, sin(a)), 0.44 - i * 0.018, "leaf" if i % 3 > 0 else "leaf_dark")
	# No two alike: size, lobes and how far they have turned.
	for f: Array in [[0.24, 0.50, 0.30, 0.135, 7], [0.02, 0.42, 0.34, 0.105, 5], [-0.24, 0.62, 0.24, 0.120, 6], [0.32, 0.82, 0.12, 0.100, 5], [0.10, 0.84, 0.26, 0.082, 7], [-0.15, 0.98, 0.18, 0.072, 5]]:
		var p := Vector3(f[0], f[1], f[2])
		k.tube(MeshKit.smooth_path([Vector3(0.02, p.y + 0.16, 0), p * Vector3(0.6, 1, 0.6) + Vector3(0, 0.20, 0), p + Vector3(0, f[3] * 0.8, 0)]), 0.010, "leaf_dark", 0.8, 6, false, 0.5)
		k.fruit(f[3], "tomato_purple", p, f[4])
	k.fruit(0.055, "apple", Vector3(-0.30, 0.86, 0.10), 5)
	k.fruit(0.10, "tomato_purple", Vector3(0.50, 0.08, 0.42), 6)


static func _carrot(k: MeshKit, xf: Transform3D, size: float, bend: float, fork: bool, id: String) -> void:
	var main: Array = [xf * Vector3(0, 0, 0), xf * (Vector3(0.02 * bend, -0.14, 0) * size), xf * (Vector3(0.10 * bend, -0.30, 0.02) * size), xf * (Vector3(0.05 * bend, -0.46, 0.04) * size), xf * (Vector3(0.16 * bend, -0.60, 0.02) * size)]
	k.tube(MeshKit.smooth_path(main), 0.092 * size, id, 0.10, 14)
	k.ball(Vector3(0.095, 0.05, 0.095) * size, id, Transform3D(xf.basis, xf * (Vector3(0, 0.005, 0) * size)))
	if fork:
		k.tube(MeshKit.smooth_path([xf * (Vector3(0.05 * bend, -0.18, 0) * size), xf * (Vector3(-0.10 * bend, -0.30, 0.05) * size), xf * (Vector3(-0.15 * bend, -0.46, 0.04) * size)]), 0.062 * size, id, 0.12, 12)
	for i in 4:
		k.ring(0.083 * size * (1.0 - i * 0.13), 0.006 * size, "orange", Transform3D(xf.basis, xf * (Vector3(0.015 * bend * i, -0.05 - i * 0.065, 0) * size)), 16, 0.0)
	for i in 5:
		var a := TAU * i / 5
		_frond(k, xf * (Vector3(0, 0.03, 0) * size), xf.basis * Vector3(cos(a) * 0.45, 1, sin(a) * 0.45), 0.34 * size, "leaf", 2, 0.30)


static func _knobbly_carrot(k: MeshKit) -> void:
	k.plinth(Vector2(0.95, 0.82), 7)
	_bed(k, Vector2(0.62, 0.34), 14)
	# Still in the row, shoulders showing.
	for i in 3:
		_carrot(k, MeshKit.at(Vector3(-0.38 + i * 0.36, 0.17, -0.04 + 0.05 * (i % 2)), Vector3(4, i * 70, -5 + i * 5)), 0.9, 1.0, false, ["carrot", "tomato_purple", "yellow"][i])
	# Pulled and proudly odd.
	_carrot(k, MeshKit.at(Vector3(-0.50, 0.11, 0.52), Vector3(0, 12, 86)), 1.05, 1.5, true, "carrot")
	_carrot(k, MeshKit.at(Vector3(0.66, 0.12, 0.30), Vector3(10, 60, -82)), 0.95, -1.3, true, "tomato_purple")
	for i in 5:
		k.rock(0.035, Vector3(-0.1 + i * 0.13, 0.02, 0.66 - 0.05 * (i % 2)), "soil_rich")


static func _apple_tree(k: MeshKit) -> void:
	k.plinth(Vector2(0.95, 0.88), 8)
	_bed(k, Vector2(0.36, 0.34), 10)
	k.tube(MeshKit.smooth_path([Vector3(0, 0.02, 0), Vector3(0.05, 0.34, 0.02), Vector3(-0.05, 0.66, 0), Vector3(0.03, 0.98, 0)]), 0.095, "wood_dark", 0.55, 14)
	var crown := [Vector3(0.44, 1.18, 0.10), Vector3(-0.44, 1.24, 0.08), Vector3(0.06, 1.66, -0.04), Vector3(0.10, 1.20, 0.38), Vector3(-0.06, 1.28, -0.36)]
	for c: Vector3 in crown:
		k.tube(MeshKit.smooth_path([Vector3(0, 0.78, 0), Vector3(c.x * 0.45, 0.98, c.z * 0.45), c]), 0.050, "wood_dark", 0.5, 10)
	for c: Vector3 in crown:
		k.ball(Vector3(0.28, 0.23, 0.28), "leaf_dark", MeshKit.at(c, Vector3(0, k.rng.randf() * 360, 0)), 7, 0.18, 0.9)
		for i in 78:
			var v := k.rng.randf_range(-0.75, 1.0)
			var a := i * 2.4
			var n := Vector3(cos(a) * sqrt(1.0 - v * v), v, sin(a) * sqrt(1.0 - v * v))
			k.blade(c + n * Vector3(0.24, 0.20, 0.24), n + Vector3(0, 0.05, 0), 0.17, 0.062, 0.10, "leaf" if v > -0.1 else "leaf_dark", 0.5, 0.45)
	for p in [Vector3(0.30, 1.02, 0.38), Vector3(0.62, 1.10, 0.24), Vector3(-0.20, 1.14, 0.36), Vector3(-0.52, 1.10, 0.28), Vector3(0.12, 1.42, 0.34), Vector3(0.36, 1.44, 0.16), Vector3(-0.28, 1.50, 0.16), Vector3(0.06, 1.06, 0.58)]:
		p = (p as Vector3) + Vector3(p.x * 0.12, -0.03, 0.09)
		k.fruit(0.088, "apple", p, 4, false)
		k.rod(p + Vector3(0, 0.065, 0), p + Vector3(0.01, 0.135, 0), 0.009, "wood_dark", 1.0, 0.5)
		k.ball(Vector3(0.030, 0.034, 0.014), "tomato", MeshKit.at(p + Vector3(-0.030, 0.014, 0.076)), 0, 0, 0.0)
	k.fruit(0.062, "apple", Vector3(0.48, 0.055, 0.44), 4, false)
	k.fruit(0.058, "apple", Vector3(0.34, 0.052, 0.56), 4, false)


static func _cob(k: MeshKit, xf: Transform3D, h: float, r: float, plain := false) -> void:
	k.lathe([Vector2(0, 0), Vector2(r * 0.8, 0), Vector2(r * 0.92, h * 0.4), Vector2(r * 0.66, h * 0.82), Vector2(0, h)], "orange", xf, 16, 0.0, 0.8)
	var hues := ["yellow", "red", "pumpkin", "tomato_purple", "yellow", "cream", "pumpkin"]
	for row in 11:
		var t := (row + 0.5) / 11.0
		var rr := r * (0.86 + 0.14 * sin(t * PI)) * (1.0 - pow(t, 5.0) * 0.6)
		for i in 10:
			var a := TAU * (i + 0.5 * (row % 2)) / 10
			k.ball(Vector3(r * 0.30, h * 0.052, r * 0.24), "yellow" if plain else hues[k.rng.randi() % 7], xf * Transform3D(Basis(Vector3.UP, -a + PI * 0.5), Vector3(cos(a) * rr, t * h * 0.96, sin(a) * rr)), 0, 0, 0.35)


static func _ember_corn(k: MeshKit) -> void:
	k.plinth(Vector2(0.90, 0.80), 7)
	_bed(k, Vector2(0.58, 0.36), 14)
	for st: Array in [[-0.34, -0.06, 1.72, 0.3], [0.30, -0.12, 1.50, 2.1]]:
		var b := Vector3(st[0], 0.08, st[1])
		k.tube(MeshKit.smooth_path([b, b + Vector3(0.02, st[2] * 0.5, 0), b + Vector3(-0.02, st[2], 0)]), 0.042, "husk", 0.5, 12)
		for i in 7:
			var a: float = st[3] + i * 2.5
			k.blade(b + Vector3(0, 0.22 + i * st[2] * 0.115, 0), Vector3(cos(a), 0.95, sin(a)), 0.66 - i * 0.03, 0.058, 0.52, "leaf" if i % 2 else "leaf_dark", 0.35, 0.8)
		for i in 7:
			var a := TAU * i / 7
			k.blade(b + Vector3(-0.02, st[2] - 0.02, 0), Vector3(cos(a) * 0.5, 1, sin(a) * 0.5), 0.26, 0.018, 0.08, "cloth_gold", 0.5, 0.5)
		var base := b + Vector3(0.05, st[2] * 0.42, 0.07)
		var xf := Transform3D(MeshKit.between(Vector3.ZERO, Vector3(0.30, 1, 0.42)).basis, base)
		_cob(k, xf, 0.38, 0.078)
		for i in 3:
			var a := PI + i * 1.1
			k.blade(base, xf.basis * Vector3(cos(a) * 0.55, 1, sin(a) * 0.55), 0.34, 0.072, 0.04, "husk", 0.4, 0.8)
	# One cob pulled open in front.
	var xf2 := Transform3D(MeshKit.between(Vector3.ZERO, Vector3(1, 0.20, 0.10)).basis, Vector3(-0.20, 0.12, 0.54))
	_cob(k, xf2, 0.56, 0.105)
	for i in 6:
		var a := TAU * i / 6
		k.blade(Vector3(-0.20, 0.12, 0.54), xf2.basis * Vector3(cos(a), 0.35, sin(a)) + Vector3(-0.3, 0.1, 0), 0.34, 0.075, 0.10, "husk", 0.5, 0.8)


static func _vine(k: MeshKit, pts: Array, r := 0.028) -> void:
	k.tube(MeshKit.smooth_path(pts, 7), r, "leaf_dark", 0.6, 9)


static func _curl(k: MeshKit, at: Vector3, dir: float) -> void:
	var p := PackedVector3Array()
	for i in 22:
		var a := i * 0.62
		p.append(at + Vector3(cos(dir) * i * 0.010 + cos(a) * 0.032, 0.03 + i * 0.006, sin(dir) * i * 0.010 + sin(a) * 0.032))
	k.tube(p, 0.008, "leaf", 0.6, 6, false, 0.5)


static func _pumpkin(k: MeshKit) -> void:
	k.plinth(Vector2(1.15, 1.0), 9)
	_bed(k, Vector2(0.85, 0.66), 18)
	_vine(k, [Vector3(-0.72, 0.10, -0.30), Vector3(-0.30, 0.22, -0.42), Vector3(0.14, 0.62, -0.10), Vector3(0.10, 0.80, 0.02)], 0.04)
	_vine(k, [Vector3(-0.30, 0.20, -0.42), Vector3(0.34, 0.14, -0.48), Vector3(0.70, 0.12, -0.20), Vector3(0.74, 0.22, 0.22)])
	# Fat ribs, alternating orange and green.
	var c := Vector3(0.06, 0.42, 0.04)
	for i in 12:
		var a := TAU * i / 12
		k.ball(Vector3(0.20, 0.335, 0.155), "pumpkin" if i % 2 == 0 else ("cream" if i % 4 == 1 else "leaf_dark"), Transform3D(Basis(Vector3.UP, -a), c + Vector3(cos(a), 0, sin(a)) * 0.315), 0, 0, 0.8)
	k.tube(MeshKit.smooth_path([c + Vector3(0, 0.22, 0), c + Vector3(0.02, 0.38, 0), c + Vector3(0.12, 0.47, 0.03)]), 0.062, "husk", 0.65, 8)
	var s := Vector3(0.74, 0.20, 0.40)
	for i in 10:
		var a := TAU * i / 10
		k.ball(Vector3(0.085, 0.135, 0.070), "pumpkin" if i % 2 == 0 else "leaf_dark", Transform3D(Basis(Vector3.UP, -a), s + Vector3(cos(a), 0, sin(a)) * 0.115), 0, 0, 0.7)
	k.tube(MeshKit.smooth_path([s + Vector3(0, 0.08, 0), s + Vector3(0, 0.17, -0.02), s + Vector3(-0.03, 0.21, -0.07)]), 0.028, "husk", 0.7, 8)
	for l: Array in [[-0.62, 0.12, -0.22, 2.6, 0.34, 0.36], [-0.34, 0.16, -0.44, 4.2, 0.46, 0.34], [0.36, 0.14, -0.46, 5.2, 0.44, 0.32], [0.72, 0.12, -0.16, 0.2, 0.36, 0.30], [-0.50, 0.10, 0.26, 2.2, 0.20, 0.32]]:
		_big_leaf(k, Vector3(l[0], l[1], l[2]), l[3], l[4], l[5], "leaf" if l[5] > 0.33 else "leaf_dark")
	_curl(k, Vector3(-0.42, 0.10, 0.50), 2.2)
	_curl(k, Vector3(0.90, 0.02, 0.06), 0.3)
	for i in 5:
		var a := TAU * i / 5
		k.blade(Vector3(-0.66, 0.24, 0.10), Vector3(cos(a) * 0.9, 0.8, sin(a) * 0.9), 0.16, 0.05, 0.02, "petal", 0.5, 0.7)


static func _potato(k: MeshKit) -> void:
	k.plinth(Vector2(1.0, 0.88), 8)
	_bed(k, Vector2(0.66, 0.42), 20)
	for b: Array in [[-0.34, -0.06, 0.40], [0.26, -0.10, 0.46]]:
		for i in 9:
			var a := i * 2.4
			_frond(k, Vector3(b[0], 0.12, b[1]), Vector3(cos(a) * 0.6, 1, sin(a) * 0.6), b[2] * (0.8 + 0.06 * (i % 4)), "leaf" if i % 3 else "leaf_dark", 2, 0.25)
		k.flower(Vector3(b[0], 0.30, b[1] + 0.03), b[2] * 0.72, "petal_pink", 5, 0.055)
	for p: Array in [[-0.10, 0.10, 0.40, 0.125, 20], [0.16, 0.09, 0.48, 0.105, -35], [0.42, 0.11, 0.30, 0.130, 60], [-0.36, 0.08, 0.50, 0.095, 10], [0.02, 0.22, 0.42, 0.090, 80]]:
		var at := Vector3(p[0], p[1], p[2])
		var xf := MeshKit.at(at, Vector3(8, p[4], 12))
		k.ball(Vector3(p[3] * 1.25, p[3] * 0.85, p[3]), "potato", xf, 3, 0.10)
		for i in 5:
			var a := i * 2.4
			var n := Vector3(cos(a) * 0.72, 0.42, sin(a) * 0.72)
			k.ball(Vector3.ONE * p[3] * 0.085, "cloth_blue", xf * MeshKit.at(n * Vector3(p[3] * 1.22, p[3] * 0.84, p[3])), 0, 0, 0.3)
	# One cut through, to prove it.
	var cut := MeshKit.at(Vector3(0.62, 0.14, 0.44), Vector3(62, 28, 0))
	k.ball(Vector3(0.135, 0.075, 0.105), "potato", cut, 3, 0.08)
	k.cyl(0.098, 0.02, "moon_on", cut * Transform3D(Basis.from_scale(Vector3(1.25, 1, 0.97)), Vector3(0, 0.050, 0)), 22, 0.004)
	k.cyl(0.070, 0.012, "potato", cut * Transform3D(Basis.from_scale(Vector3(1.25, 1, 0.97)), Vector3(0, 0.062, 0)), 20, 0.002)


static func _sunflower(k: MeshKit) -> void:
	k.plinth(Vector2(0.85, 0.80), 7)
	_bed(k, Vector2(0.44, 0.42), 12)
	k.tube(MeshKit.smooth_path([Vector3(0, 0.08, 0), Vector3(0.06, 0.70, 0), Vector3(-0.02, 1.36, 0), Vector3(0.02, 1.84, 0.0), Vector3(0.02, 1.98, 0.10)]), 0.058, "leaf_dark", 0.75, 12)
	for l: Array in [[0.44, 0.3, 0.46], [0.68, 2.9, 0.48], [0.98, 0.9, 0.42], [1.22, 3.6, 0.40], [1.46, 5.9, 0.32]]:
		var d := Vector3(cos(l[1]), 0.55, sin(l[1]))
		k.blade(Vector3(0.02, l[0], 0), d, l[2], l[2] * 0.32, l[2] * 0.42, "leaf", 0.45, 1.0)
	var h := Transform3D(MeshKit.between(Vector3.ZERO, Vector3(0.10, 0.42, 1.0)).basis, Vector3(0.02, 1.98, 0.14))
	for layer in 2:
		for i in 17:
			var a := TAU * (i + 0.5 * layer) / 17
			var d := h.basis * Vector3(cos(a), 0.16 + 0.20 * layer, sin(a))
			var from := h * Vector3(cos(a) * 0.20, 0.0 + 0.02 * layer, sin(a) * 0.20)
			var p := PackedVector3Array()
			for j in 6:
				p.append(from + d.normalized() * 0.33 * j / 5.0 - h.basis.y * 0.05 * pow(j / 5.0, 2))
			k.leaf(p, 0.062, "petal" if layer else "cloth_gold", 0.5, h.basis.y, 0.8)
	k.lathe([Vector2(0, -0.07), Vector2(0.15, -0.06), Vector2(0.25, 0.0), Vector2(0.24, 0.04), Vector2(0.14, 0.075), Vector2(0, 0.085)], "leather", h, 28, 0.01)
	for i in 74:
		var r := 0.205 * sqrt((i + 0.5) / 74.0)
		var a := i * 2.39996
		k.ball(Vector3(0.015, 0.016, 0.015), "seed" if i < 16 else ("black" if i % 2 else "pumpkin"), h * MeshKit.at(Vector3(cos(a) * r, 0.082 - r * r * 1.0, sin(a) * r)), 0, 0, 0.3)
	# A small one to show how giant this is, and two bees.
	k.flower(Vector3(0.50, 0, 0.34), 0.42, "petal", 9, 0.08)
	for b in [Vector3(0.50, 1.74, 0.46), Vector3(-0.46, 2.10, 0.40)]:
		var g := k.group(b, Vector3(0, 40, 12), "Bee")
		g.ball(Vector3(0.050, 0.038, 0.036), "yellow", Transform3D.IDENTITY, 0, 0, 0.8)
		for x: float in [-0.016, 0.018]:
			g.ring(0.036, 0.007, "black", MeshKit.at(Vector3(x, 0, 0), Vector3(0, 0, 90)), 14, 0.0)
		for s: float in [-1.0, 1.0]:
			g.blade(Vector3(0, 0.03, 0), Vector3(-0.2, 1, 0.6 * s), 0.075, 0.026, 0.0, "shell", 0.6, 0.5)


static func _moon_melon(k: MeshKit) -> void:
	k.plinth(Vector2(1.05, 0.95), 8)
	_bed(k, Vector2(0.74, 0.60), 16)
	_vine(k, [Vector3(-0.66, 0.08, -0.26), Vector3(-0.20, 0.22, -0.40), Vector3(0.10, 0.50, -0.14), Vector3(0.08, 0.62, 0.0)], 0.032)
	_vine(k, [Vector3(-0.20, 0.20, -0.40), Vector3(0.42, 0.12, -0.36), Vector3(0.66, 0.10, 0.02)])
	var c := Vector3(0.04, 0.38, 0.04)
	k.ball(Vector3(0.40, 0.335, 0.40), "moon_on", MeshKit.at(c), 10, 0.07, 1.2)
	# Crescent markings in the rind.
	for i in 10:
		var a := TAU * (i + 0.5) / 10
		var p := PackedVector3Array()
		for j in 9:
			var v := lerpf(-0.9, 1.15, j / 8.0)
			p.append(c + Vector3(cos(v) * cos(a) * 0.385, sin(v) * 0.338, cos(v) * sin(a) * 0.385))
		k.tube(p, 0.013, "blue", 0.6, 6, false, 0.0)
	k.tube(MeshKit.smooth_path([c + Vector3(0, 0.31, 0), c + Vector3(0.01, 0.42, -0.02), c + Vector3(0.08, 0.47, -0.05)]), 0.032, "husk", 0.7, 8)
	k.ball(Vector3(0.17, 0.145, 0.17), "moon_on", MeshKit.at(Vector3(0.66, 0.16, 0.34)), 8, 0.08)
	k.ball(Vector3(0.095, 0.085, 0.095), "potato", MeshKit.at(Vector3(-0.56, 0.14, 0.34)), 6, 0.08)
	k.light(Vector3(0.05, 0.62, 0.72), "8fe8ff", 0.9, 1.9)
	for l: Array in [[-0.60, 0.10, -0.20, 2.7, 0.30, 0.34], [-0.24, 0.18, -0.42, 4.4, 0.42, 0.32], [0.44, 0.12, -0.34, 5.4, 0.38, 0.32], [0.70, 0.10, 0.04, 0.1, 0.26, 0.28], [-0.42, 0.10, 0.42, 2.0, 0.14, 0.26]]:
		_big_leaf(k, Vector3(l[0], l[1], l[2]), l[3], l[4], l[5], "leaf_dark")
	_curl(k, Vector3(-0.20, 0.10, 0.56), 2.0)
	for p in [Vector3(-0.50, 0.78, 0.30), Vector3(0.52, 0.86, 0.20), Vector3(0.22, 1.02, -0.10), Vector3(-0.16, 0.92, 0.44), Vector3(0.84, 0.56, 0.30)]:
		k.ball(Vector3.ONE * 0.017, "white_hot", MeshKit.at(p), 0, 0, 0.4)
