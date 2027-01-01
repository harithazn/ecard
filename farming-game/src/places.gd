class_name Places
extends RefCounted
## Buildings, landmarks and the spots worth exploring.


static func build(id: String, k: MeshKit) -> void:
	match id:
		"old_shed": _old_shed(k)
		"bakery": _bakery(k)
		"supermarket": _supermarket(k)
		"monument": _monument(k)
		"museum_case": _museum_case(k)
		"seed_vault": _seed_vault(k)
		"server_aisle": _server_aisle(k)
		"power_junction": _power_junction(k)
		"buried_barrel": _buried_barrel(k)
		"fishing_jetty": _fishing_jetty(k)
		_: push_error("Unknown place: %s" % id)


## Solid gabled block with the ridge along X. w x d footprint, h to the eaves, rh from eaves to ridge.
static func _gable(k: MeshKit, w: float, d: float, h: float, rh: float, id: String) -> void:
	k.prism(PackedVector2Array([Vector2(-d * 0.5, 0), Vector2(d * 0.5, 0), Vector2(d * 0.5, h), Vector2(0, h + rh), Vector2(-d * 0.5, h)]), w, 0.02, id, Transform3D(Basis(Vector3.UP, PI * 0.5), Vector3.ZERO), PackedByteArray(), Vector3.ONE, 1.2)


static func _roof(k: MeshKit, w: float, d: float, h: float, rh: float, id: String, rows := 5, over := 0.16, missing := 0.0) -> void:
	var ang := atan2(rh, d * 0.5)
	var slope := Vector2(d * 0.5, rh).length() + over
	var step := slope / rows
	var cols := int(round((w + over * 2.0) / 0.26))
	var cw := (w + over * 2.0) / cols
	for s: float in [-1.0, 1.0]:
		var b := Basis(Vector3.UP, 0.0 if s > 0 else PI) * Basis(Vector3.RIGHT, ang)
		var ridge := Vector3(0, h + rh + 0.02, 0)
		k.box(Vector3(w + over * 1.8, 0.03, slope), "wood_dark", Transform3D(b, ridge + b * Vector3(0, 0.0, slope * 0.5)), 0.008, 0.8)
		for r in rows:
			for c in cols:
				if k.rng.randf() < missing:
					continue
				var tilt := Basis(Vector3.RIGHT, 0.07) * Basis(Vector3.UP, k.rng.randf_range(-0.03, 0.03))
				var x := -w * 0.5 - over + cw * (c + 0.5)
				k.box(Vector3(cw - 0.012, 0.045, step * 1.16), id, Transform3D(b * tilt, ridge + b * Vector3(x, 0.045 + k.rng.randf_range(0, 0.008), (r + 0.55) * step)), 0.012, 0.55)
	k.beam(Vector3(-w * 0.5 - over, h + rh + 0.06, 0), Vector3(w * 0.5 + over, h + rh + 0.06, 0), 0.09, 0.09, "wood_dark")


## Window on the +Z side. Spin the transform to use it on another wall.
static func _window(k: MeshKit, xf: Transform3D, w: float, h: float, lit := true, frame := "wood", bars := 2) -> void:
	k.box(Vector3(w, h, 0.03), "window_on" if lit else "cloth_blue", xf, 0.004, 0.7)
	for s: float in [-1.0, 1.0]:
		k.box(Vector3(0.05, h + 0.09, 0.07), frame, xf * MeshKit.at(Vector3(w * 0.5 * s, 0, 0.01)), 0.012, 0.8)
		k.box(Vector3(w + 0.12, 0.05, 0.08), frame, xf * MeshKit.at(Vector3(0, h * 0.5 * s, 0.01)), 0.012, 0.8)
	for i in range(1, bars):
		k.box(Vector3(0.025, h, 0.04), frame, xf * MeshKit.at(Vector3(-w * 0.5 + w * i / bars, 0, 0.015)), 0.005, 0.5)
	k.box(Vector3(w, 0.025, 0.04), frame, xf * MeshKit.at(Vector3(0, h * 0.12, 0.015)), 0.005, 0.5)


static func _ivy(k: MeshKit, pts: Array, size := 0.13) -> void:
	var v := MeshKit.smooth_path(pts, 7)
	k.tube(v, 0.014, "leaf_dark", 0.6, 7, false, 0.6)
	for i in v.size():
		var a := i * 2.1
		k.blade(v[i], Vector3(cos(a), 0.35, 0.7 + 0.4 * sin(a)), size, size * 0.34, size * 0.4, ["leaf", "moss", "leaf_dark"][i % 3], 0.4, 0.55)


static func _smoke(k: MeshKit, at: Vector3, puffs := 4) -> void:
	for i in puffs:
		var r := 0.080 + i * 0.030
		k.ball(Vector3(r * 1.2, r, r), "cloth_cream", MeshKit.at(at + Vector3(0.06 * sin(i * 2.0) + i * i * 0.050, i * 0.21 - i * i * 0.012, 0)), 5, 0.14, 0.9)


static func _old_shed(k: MeshKit) -> void:
	k.plinth(Vector2(1.95, 1.65), 13)
	var g := k.group(Vector3(0, 0, -0.10), Vector3(0, 0, 0), "Shed")
	var w := 2.0
	var d := 1.5
	var h := 1.20
	_gable(g, w, d, h, 0.62, "wood_dark")
	# Weathered boards, none of them quite straight.
	for i in 10:
		var x := -w * 0.5 + w * (i + 0.5) / 10
		if x > -0.52 and x < 0.20:
			continue
		g.box(Vector3(w / 10 - 0.012, h - 0.02, 0.05), "wood", MeshKit.at(Vector3(x, h * 0.5, d * 0.5 + 0.02), Vector3(0, 0, g.rng.randf_range(-1.2, 1.2))), 0.012, 0.8, 0.004)
	for i in 8:
		var z := -d * 0.5 + d * (i + 0.5) / 8
		var top := h + 0.62 * (1.0 - absf(z) / (d * 0.5)) - 0.06
		g.box(Vector3(0.05, top, d / 8 - 0.012), "wood", MeshKit.at(Vector3(w * 0.5 + 0.02, top * 0.5, z), Vector3(g.rng.randf_range(-1, 1), 0, 0)), 0.012, 0.8, 0.004)
	_roof(g, w, d, h, 0.62, "wood_teal", 5, 0.18, 0.05)
	# Dark doorway, and the two mismatched eyes that are about to open.
	g.box(Vector3(0.72, 1.02, 0.04), "black", MeshKit.at(Vector3(-0.16, 0.51, d * 0.5 + 0.02)), 0.004)
	for s: float in [-1.0, 1.0]:
		g.box(Vector3(0.08, 1.10, 0.08), "wood_dark", MeshKit.at(Vector3(-0.16 + 0.40 * s, 0.55, d * 0.5 + 0.05)), 0.014)
	g.box(Vector3(0.92, 0.10, 0.08), "wood_dark", MeshKit.at(Vector3(-0.16, 1.08, d * 0.5 + 0.05), Vector3(0, 0, -2)), 0.014)
	g.ball(Vector3(0.056, 0.056, 0.02), "amber_on", MeshKit.at(Vector3(-0.20, 0.66, d * 0.5 + 0.045)), 0, 0, 0.0)
	g.ball(Vector3(0.043, 0.043, 0.02), "amber_on", MeshKit.at(Vector3(-0.05, 0.645, d * 0.5 + 0.045)), 0, 0, 0.0)
	g.light(Vector3(-0.12, 0.60, d * 0.5 + 0.36), "ffb04a", 0.9, 1.0)
	var door := g.group(Vector3(-0.54, 0, d * 0.5 + 0.08), Vector3(0, -112, 0), "Door")
	for i in 4:
		door.box(Vector3(0.165, 1.0, 0.045), "wood_teal", MeshKit.at(Vector3(0.09 + i * 0.172, 0.53, 0)), 0.012, 0.8, 0.003)
	for y: float in [0.22, 0.84]:
		door.box(Vector3(0.68, 0.10, 0.06), "wood_teal", MeshKit.at(Vector3(0.345, y, 0)), 0.014, 0.8)
	_window(g, MeshKit.at(Vector3(0.62, 0.68, d * 0.5 + 0.06)), 0.40, 0.36, false, "wood_dark")
	_window(g, MeshKit.at(Vector3(w * 0.5 + 0.06, 0.72, 0), Vector3(0, 90, 0)), 0.44, 0.38, false, "wood_dark")
	_ivy(g, [Vector3(0.98, 0.02, 0.84), Vector3(0.95, 0.50, 0.84), Vector3(0.84, 1.00, 0.86), Vector3(0.52, 1.24, 0.94), Vector3(0.10, 1.34, 0.90)], 0.15)
	_ivy(g, [Vector3(1.08, 0.02, -0.50), Vector3(1.08, 0.55, -0.42), Vector3(1.10, 1.05, -0.26), Vector3(1.10, 1.35, 0.02)], 0.15)
	# Old sign, rain barrel, logs.
	k.cyl(0.19, 0.50, "wood_dark", MeshKit.at(Vector3(1.20, 0.25, 0.96)), 18, 0.02)
	for y: float in [0.10, 0.40]:
		k.ring(0.195, 0.016, "iron", MeshKit.at(Vector3(1.20, y, 0.96)), 24, 0.7)
	k.cyl(0.165, 0.02, "water", MeshKit.at(Vector3(1.20, 0.50, 0.96)), 20, 0.002)
	for p: Array in [[-1.34, 0.10, 0.10], [-1.34, 0.10, 0.32], [-1.34, 0.28, 0.21]]:
		k.cyl(0.105, 0.50, "wood", MeshKit.at(Vector3(p[0], p[1], p[2]), Vector3(0, 8, 90)), 14, 0.012)
	for i in 4:
		k.rock(0.12, Vector3(-0.20 + 0.10 * (i % 2), 0.0, 0.98 + i * 0.17), "stone")


static func _bakery(k: MeshKit) -> void:
	k.plinth(Vector2(2.0, 1.75), 13)
	var g := k.group(Vector3(0, 0, -0.15), Vector3.ZERO, "House")
	var w := 2.1
	var d := 1.6
	var h := 1.30
	_gable(g, w, d, h, 0.78, "plaster")
	# Stone footing and timber framing.
	for i in 11:
		g.box(Vector3(w / 11 + 0.01, 0.22, 0.10), "granite", MeshKit.at(Vector3(-w * 0.5 + w * (i + 0.5) / 11, 0.11, d * 0.5 + 0.03)), 0.03, 0.7)
	for i in 8:
		g.box(Vector3(0.10, 0.22, d / 8 + 0.01), "granite", MeshKit.at(Vector3(w * 0.5 + 0.03, 0.11, -d * 0.5 + d * (i + 0.5) / 8)), 0.03, 0.7)
	for x: float in [-1.0, 1.0]:
		g.beam(Vector3(w * 0.5 * x, 0.2, d * 0.5 + 0.01), Vector3(w * 0.5 * x, h + 0.02, d * 0.5 + 0.01), 0.10, 0.10, "wood_dark")
	g.beam(Vector3(w * 0.5, 0.2, -d * 0.5), Vector3(w * 0.5, h, -d * 0.5), 0.10, 0.10, "wood_dark")
	g.beam(Vector3(w * 0.5 + 0.01, h, -d * 0.5), Vector3(w * 0.5 + 0.01, h, d * 0.5), 0.10, 0.09, "wood_dark")
	g.beam(Vector3(w * 0.5 + 0.01, h, 0), Vector3(w * 0.5 + 0.01, h + 0.70, 0), 0.08, 0.08, "wood_dark")
	_roof(g, w, d, h, 0.78, "red", 5)
	# Striped awning over a window full of bread.
	_window(g, MeshKit.at(Vector3(0.42, 0.66, d * 0.5 + 0.02)), 0.92, 0.50, true, "wood", 3)
	g.box(Vector3(1.04, 0.05, 0.22), "wood", MeshKit.at(Vector3(0.42, 0.38, d * 0.5 + 0.12)), 0.014)
	for i in 5:
		g.ball(Vector3(0.082, 0.062, 0.075), "crust", MeshKit.at(Vector3(0.06 + i * 0.18, 0.455, d * 0.5 + 0.13), Vector3(0, 30, 0)))
	for i in 8:
		g.box(Vector3(0.140, 0.03, 0.42), "red" if i % 2 == 0 else "cream", MeshKit.at(Vector3(-0.07 + i * 0.140, 1.03, d * 0.5 + 0.20), Vector3(28, 0, 0)), 0.008, 0.6)
		g.box(Vector3(0.140, 0.09, 0.025), "red" if i % 2 == 0 else "cream", MeshKit.at(Vector3(-0.07 + i * 0.140, 0.895, d * 0.5 + 0.385)), 0.010, 0.6)
	# Door with a lantern.
	g.box(Vector3(0.50, 0.95, 0.06), "wood_teal", MeshKit.at(Vector3(-0.60, 0.50, d * 0.5 + 0.03)), 0.016)
	for s: float in [-1.0, 1.0]:
		g.box(Vector3(0.08, 1.02, 0.09), "wood", MeshKit.at(Vector3(-0.60 + 0.28 * s, 0.52, d * 0.5 + 0.04)), 0.014, 0.8)
	g.box(Vector3(0.68, 0.09, 0.10), "wood", MeshKit.at(Vector3(-0.60, 1.04, d * 0.5 + 0.04)), 0.014, 0.8)
	g.box(Vector3(0.26, 0.24, 0.02), "window_on", MeshKit.at(Vector3(-0.60, 0.76, d * 0.5 + 0.065)), 0.006, 0.7)
	g.ball(Vector3.ONE * 0.030, "brass", MeshKit.at(Vector3(-0.42, 0.48, d * 0.5 + 0.085)), 0, 0, 0.7)
	_window(g, MeshKit.at(Vector3(w * 0.5 + 0.02, 0.72, 0.05), Vector3(0, 90, 0)), 0.60, 0.46, true, "wood")
	_window(g, MeshKit.at(Vector3(w * 0.5 + 0.02, 1.56, 0.0), Vector3(0, 90, 0)), 0.30, 0.28, true, "wood")
	# Hanging sign: a loaf.
	g.rod(Vector3(-0.98, 1.22, d * 0.5), Vector3(-0.98, 1.22, d * 0.5 + 0.50), 0.022, "iron")
	var sign_at := MeshKit.at(Vector3(-0.98, 0.98, d * 0.5 + 0.30), Vector3(0, 70, 0))
	g.cyl(0.17, 0.05, "wood_dark", sign_at * MeshKit.at(Vector3.ZERO, Vector3(90, 0, 0)), 22, 0.012)
	g.ball(Vector3(0.115, 0.070, 0.04), "crust", sign_at * MeshKit.at(Vector3(0, 0, 0.03), Vector3(0, 0, 20)), 0, 0, 0.8)
	# Brick oven chimney on the far side, drawing nicely.
	g.box(Vector3(0.40, 1.5, 0.40), "brick", MeshKit.at(Vector3(-0.52, 1.75, -0.28)), 0.02)
	for y in 5:
		g.box(Vector3(0.42, 0.018, 0.42), "plaster", MeshKit.at(Vector3(-0.52, 1.66 + y * 0.19, -0.28)), 0.003, 0.3)
	g.box(Vector3(0.50, 0.10, 0.50), "granite", MeshKit.at(Vector3(-0.52, 2.53, -0.28)), 0.02)
	_smoke(g, Vector3(-0.50, 2.72, -0.28))
	g.light(Vector3(0.42, 0.62, d * 0.5 + 0.62), "ffb45a", 1.3, 1.5)
	# Flour sacks, flower box, path.
	for p: Array in [[1.34, 0.17, 0.62, 0.19], [1.40, 0.15, 0.24, 0.17]]:
		k.ball(Vector3(p[3], p[3] * 1.05, p[3]), "cloth_cream", MeshKit.at(Vector3(p[0], p[1], p[2])), 5, 0.08)
		k.cyl(0.05, 0.07, "cloth_cream", MeshKit.at(Vector3(p[0], p[1] + p[3] * 1.05, p[2])), 12, 0.01)
		k.ring(0.052, 0.012, "red", MeshKit.at(Vector3(p[0], p[1] + p[3] * 0.97, p[2])), 14, 0.5)
	for i in 5:
		k.rock(0.13, Vector3(-0.60 + 0.12 * (i % 2), 0.0, 0.84 + i * 0.19), "stone")
	for i in 4:
		k.flower(Vector3(0.10 + i * 0.22, 0, 0.90), 0.20, ["petal", "petal_pink"][i % 2], 7, 0.055)


static func _supermarket(k: MeshKit) -> void:
	k.slab(3.6, 3.0, "tile", 0.6)
	var g := k.group(Vector3(0, 0, -0.25), Vector3.ZERO, "Market")
	var w := 3.0
	var d := 1.9
	var h := 1.45
	g.box(Vector3(w, h, d), "shell", MeshKit.at(Vector3(0, h * 0.5, 0)), 0.05, 1.3)
	g.box(Vector3(w + 0.20, 0.16, d + 0.20), "shell", MeshKit.at(Vector3(0, h + 0.04, 0)), 0.05, 1.2)
	g.box(Vector3(w + 0.10, 0.05, 0.02), "cyan_on", MeshKit.at(Vector3(0, h + 0.03, d * 0.5 + 0.105)), 0.004, 0.0)
	g.box(Vector3(0.02, 0.05, d + 0.10), "cyan_on", MeshKit.at(Vector3(w * 0.5 + 0.105, h + 0.03, 0)), 0.004, 0.0)
	# Glass front: identical produce on identical shelves.
	g.box(Vector3(2.62, 0.98, 0.04), "black", MeshKit.at(Vector3(0, 0.62, d * 0.5 + 0.005)), 0.006)
	for bay: float in [-0.88, 0.88]:
		for row in 3:
			var y := 0.24 + row * 0.30
			g.box(Vector3(0.80, 0.03, 0.10), "cyan_on", MeshKit.at(Vector3(bay, y, d * 0.5 + 0.055)), 0.004, 0.4)
			for i in 6:
				g.ball(Vector3.ONE * 0.054, ["tomato", "pumpkin", "apple"][row], MeshKit.at(Vector3(bay - 0.32 + i * 0.128, y + 0.072, d * 0.5 + 0.06)), 0, 0, 0.6)
	for s: float in [-1.0, 1.0]:
		g.box(Vector3(0.82, 0.96, 0.02), "glass", MeshKit.at(Vector3(0.88 * s, 0.62, d * 0.5 + 0.135)), 0.002)
		# Sliding doors, half open to nobody.
		g.box(Vector3(0.30, 0.94, 0.02), "pane", MeshKit.at(Vector3(0.29 * s, 0.60, d * 0.5 + 0.10)), 0.002)
		g.box(Vector3(0.03, 0.96, 0.05), "steel", MeshKit.at(Vector3(0.14 * s, 0.60, d * 0.5 + 0.10)), 0.008, 0.6)
		g.box(Vector3(0.05, 1.04, 0.07), "steel", MeshKit.at(Vector3(0.45 * s, 0.62, d * 0.5 + 0.10)), 0.010, 0.7)
		g.box(Vector3(0.05, 1.04, 0.07), "steel", MeshKit.at(Vector3(1.32 * s, 0.62, d * 0.5 + 0.10)), 0.010, 0.7)
	g.box(Vector3(2.70, 0.05, 0.08), "steel", MeshKit.at(Vector3(0, 1.14, d * 0.5 + 0.10)), 0.010, 0.7)
	# Sign: a basket, no words, because nobody needed to ask.
	g.box(Vector3(0.86, 0.60, 0.10), "blue", MeshKit.at(Vector3(-0.90, h + 0.44, d * 0.5 - 0.06)), 0.04)
	g.prism(PackedVector2Array([Vector2(-0.22, 0.05), Vector2(0.22, 0.05), Vector2(0.15, -0.17), Vector2(-0.15, -0.17)]), 0.03, 0.006, "cyan_on", MeshKit.at(Vector3(-0.90, h + 0.44, d * 0.5 + 0.0)), PackedByteArray(), Vector3.ONE, 0.0)
	g.tube(MeshKit.smooth_path([Vector3(-1.07, h + 0.49, d * 0.5 + 0.0), Vector3(-1.0, h + 0.64, d * 0.5 + 0.0), Vector3(-0.80, h + 0.64, d * 0.5 + 0.0), Vector3(-0.73, h + 0.49, d * 0.5 + 0.0)]), 0.018, "cyan_on", 1.0, 8, false, 0.0)
	# Side wall: service door, panel seams, and ivy that did not ask permission.
	g.box(Vector3(0.05, 0.98, 0.50), "steel", MeshKit.at(Vector3(w * 0.5 + 0.02, 0.52, -0.46)), 0.016)
	g.box(Vector3(0.02, 0.05, 0.14), "cyan_on", MeshKit.at(Vector3(w * 0.5 + 0.055, 0.66, -0.36)), 0.004, 0.0)
	for z: float in [-0.02, 0.46]:
		g.box(Vector3(0.02, h - 0.1, 0.03), "steel", MeshKit.at(Vector3(w * 0.5 + 0.008, h * 0.5, z)), 0.004, 0.5)
	_ivy(g, [Vector3(1.56, 0.02, 0.84), Vector3(1.56, 0.46, 0.66), Vector3(1.56, 0.84, 0.70), Vector3(1.57, 1.16, 0.40), Vector3(1.57, 1.30, 0.10)], 0.16)
	_ivy(g, [Vector3(1.56, 0.02, 0.62), Vector3(1.56, 0.34, 0.36), Vector3(1.56, 0.62, 0.24)], 0.14)
	# Rooftop plant: fans, still running.
	for x: float in [0.30, 0.92]:
		g.box(Vector3(0.48, 0.24, 0.48), "steel", MeshKit.at(Vector3(x, h + 0.24, -0.20)), 0.03)
		g.cyl(0.18, 0.03, "black", MeshKit.at(Vector3(x, h + 0.375, -0.20)), 22, 0.006)
		for i in 5:
			g.box(Vector3(0.15, 0.012, 0.055), "steel", Transform3D(Basis(Vector3.UP, TAU * i / 5), Vector3(x, h + 0.395, -0.20) + Basis(Vector3.UP, TAU * i / 5) * Vector3(0.09, 0, 0)), 0.003, 0.4)
	g.light(Vector3(0, 0.70, d * 0.5 + 0.65), "6fe8ff", 1.3, 1.9)
	# Trolleys in a perfect row, and the first weeds through the paving.
	for i in 3:
		var t := k.group(Vector3(1.28, 0, 1.18 - i * 0.16), Vector3(0, 90, 0), "Trolley")
		for s: float in [-1.0, 1.0]:
			t.rod(Vector3(-0.18, 0.44, 0.13 * s), Vector3(0.20, 0.38, 0.10 * s), 0.012, "steel", 1.0, 0.6)
			t.rod(Vector3(-0.14, 0.24, 0.10 * s), Vector3(0.16, 0.22, 0.08 * s), 0.012, "steel", 1.0, 0.6)
			for x: float in [-0.16, 0.0, 0.17]:
				t.rod(Vector3(x, 0.235, 0.09 * s), Vector3(x * 1.1, 0.42, 0.12 * s), 0.008, "steel", 1.0, 0.4)
			t.ball(Vector3.ONE * 0.034, "rubber", MeshKit.at(Vector3(-0.14, 0.035, 0.10 * s)), 0, 0, 0.6)
			t.rod(Vector3(-0.14, 0.05, 0.10 * s), Vector3(-0.14, 0.24, 0.10 * s), 0.010, "steel", 1.0, 0.5)
		t.rod(Vector3(-0.21, 0.48, -0.14), Vector3(-0.21, 0.48, 0.14), 0.020, "red", 1.0, 0.7)
	for p in [Vector3(-1.56, 0, 1.0), Vector3(-0.60, 0, 1.20), Vector3(-1.20, 0, 1.28), Vector3(1.66, 0, 0.30), Vector3(0.60, 0, 1.38)]:
		k.tuft(p, k.rng.randf_range(0.16, 0.26), 7)
	k.flower(Vector3(-0.58, 0, 1.24), 0.24, "petal", 8, 0.065)


static func _monument(k: MeshKit) -> void:
	k.plinth(Vector2(1.70, 1.58), 10)
	for i in 3:
		var r := 1.26 - i * 0.16
		k.cyl(r, 0.15, "granite", MeshKit.at(Vector3(0, 0.075 + i * 0.15, 0)), 8, 0.03)
	k.box(Vector3(1.10, 0.46, 1.02), "granite", MeshKit.at(Vector3(0, 0.66, 0), Vector3(0, 22, 0)), 0.04)
	k.box(Vector3(1.50, 0.10, 1.24), "granite", MeshKit.at(Vector3(0, 0.92, 0), Vector3(0, 22, 0)), 0.03)
	# Plaque with the crossed tools of everyone who helped.
	var pl := MeshKit.at(Vector3.ZERO, Vector3(0, 22, 0)) * MeshKit.at(Vector3(0, 0.66, 0.52))
	k.box(Vector3(0.50, 0.28, 0.03), "bronze", pl, 0.010)
	for s: float in [-1.0, 1.0]:
		k.box(Vector3(0.28, 0.022, 0.012), "brass", pl * MeshKit.at(Vector3(0, 0, 0.022), Vector3(0, 0, 36 * s)), 0.003, 0.4)
	k.box(Vector3(0.09, 0.05, 0.016), "brass", pl * MeshKit.at(Vector3(0.11, 0.08, 0.024), Vector3(0, 0, 36)), 0.004, 0.4)
	k.prism(PackedVector2Array([Vector2(-0.05, -0.02), Vector2(0.05, -0.02), Vector2(0.03, 0.05), Vector2(-0.03, 0.05)]), 0.016, 0.003, "brass", pl * MeshKit.at(Vector3(-0.115, 0.075, 0.024), Vector3(0, 0, 36)), PackedByteArray(), Vector3.ONE, 0.4)
	# The old robot, cast in bronze. His seedling is real.
	var st := k.group(Vector3(0, 0.96, -0.02), Vector3(0, 20, 0), "Statue")
	st.cast_in = "bronze"
	Folk.old_robot(st, true)
	st.cast_in = ""
	st.sprout(Vector3(0, 0.84, 0.42), 0.27)
	# Wreath of flowers and two lanterns.
	for i in 26:
		var a := TAU * i / 26
		var r := 1.32 + 0.05 * (i % 2)
		k.flower(Vector3(cos(a) * r, 0, sin(a) * r * 0.98), 0.17 + 0.05 * (i % 3), ["petal", "petal_pink", "cloth_cream"][i % 3], 7, 0.062)
	for s: float in [-1.0, 1.0]:
		var p := Vector3(0.60 * s + 0.12, 0.30, 0.76 - 0.14 * s)
		k.box(Vector3(0.13, 0.18, 0.13), "window_on", MeshKit.at(p + Vector3(0, 0.11, 0)), 0.01, 0.8)
		k.box(Vector3(0.17, 0.035, 0.17), "iron", MeshKit.at(p + Vector3(0, 0.015, 0)), 0.008, 0.8)
		k.lathe([Vector2(0, 0), Vector2(0.12, 0), Vector2(0.03, 0.08), Vector2(0, 0.08)], "iron", MeshKit.at(p + Vector3(0, 0.20, 0), Vector3(0, 45, 0)), 4, 0.006, 0.8)
		k.light(p + Vector3(0, 0.14, 0.26), "ffb04a", 0.8, 1.0)


static func _museum_case(k: MeshKit) -> void:
	k.slab(2.3, 2.0, "wood", 0.33)
	k.box(Vector3(1.36, 0.30, 1.16), "wood_dark", MeshKit.at(Vector3(0, 0.15, -0.16)), 0.04)
	k.box(Vector3(1.44, 0.05, 1.24), "brass", MeshKit.at(Vector3(0, 0.31, -0.16)), 0.012, 0.8)
	Folk.shopkeeper(k.group(Vector3(0, 0.33, -0.22), Vector3(0, 22, 0), "Exhibit"), false)
	# Brass-framed glass.
	var hx := 0.64
	var hz := 0.54
	for x: float in [-1.0, 1.0]:
		for z: float in [-1.0, 1.0]:
			k.box(Vector3(0.045, 1.90, 0.045), "brass", MeshKit.at(Vector3(hx * x, 1.28, -0.16 + hz * z)), 0.010, 0.8)
		k.box(Vector3(0.045, 0.045, hz * 2.0), "brass", MeshKit.at(Vector3(hx * x, 2.24, -0.16)), 0.010, 0.8)
		k.box(Vector3(hx * 2.0, 0.045, 0.045), "brass", MeshKit.at(Vector3(0, 2.24, -0.16 + hz * x)), 0.010, 0.8)
	k.box(Vector3(hx * 2.0 - 0.05, 1.86, 0.012), "glass", MeshKit.at(Vector3(0, 1.28, -0.16 + hz)), 0.002)
	k.box(Vector3(0.012, 1.86, hz * 2.0 - 0.05), "glass", MeshKit.at(Vector3(hx, 1.28, -0.16)), 0.002)
	k.light(Vector3(-0.10, 1.95, 0.62), "ffe2a8", 1.1, 1.6)
	# Rope barrier and a lectern label.
	var posts := [Vector3(-0.92, 0, 0.72), Vector3(0.0, 0, 0.80), Vector3(0.92, 0, 0.72)]
	for p: Vector3 in posts:
		k.lathe([Vector2(0, 0), Vector2(0.10, 0), Vector2(0.10, 0.03), Vector2(0.03, 0.06), Vector2(0.025, 0.56), Vector2(0.045, 0.60), Vector2(0, 0.64)], "brass", MeshKit.at(p), 18, 0.008)
	for i in 2:
		var a: Vector3 = posts[i] + Vector3(0, 0.54, 0)
		var b: Vector3 = posts[i + 1] + Vector3(0, 0.54, 0)
		k.tube(MeshKit.smooth_path([a, a.lerp(b, 0.25) - Vector3(0, 0.13, 0), a.lerp(b, 0.5) - Vector3(0, 0.18, 0), a.lerp(b, 0.75) - Vector3(0, 0.13, 0), b]), 0.026, "cloth_red")
	k.box(Vector3(0.44, 0.20, 0.025), "cream", MeshKit.at(Vector3(0, 0.155, 0.435), Vector3(0, 0, 0)), 0.006, 0.8)
	for i in 3:
		k.box(Vector3(0.32 - i * 0.07, 0.016, 0.006), "iron", MeshKit.at(Vector3(-0.02 - i * 0.03, 0.205 - i * 0.045, 0.452)), 0.001, 0.0)


static func _seed_vault(k: MeshKit) -> void:
	k.plinth(Vector2(2.05, 1.45), 12)
	k = k.group(Vector3(-0.42, 0, 0), Vector3.ZERO, "Vault")
	# The hill, built from boulders with turf over the top.
	for b: Array in [[-1.10, 0.42, -0.30, 0.62], [1.12, 0.40, -0.34, 0.60], [-0.72, 1.12, -0.52, 0.66], [0.74, 1.14, -0.54, 0.64], [0.0, 1.62, -0.58, 0.66], [-1.24, 0.14, 0.34, 0.34], [1.28, 0.14, 0.26, 0.32]]:
		k.rock(b[3], Vector3(b[0], b[1], b[2]), "granite")
	for m: Array in [[0.0, 2.04, 0.72], [-0.74, 1.62, 0.52], [0.78, 1.62, 0.52], [-1.18, 0.86, 0.36], [1.20, 0.86, 0.36]]:
		k.ball(Vector3(m[2], m[2] * 0.30, m[2] * 0.82), "turf", MeshKit.at(Vector3(m[0], m[1], -0.56)), 9, 0.16)
	for i in 16:
		var tx := -0.95 + i * 0.127
		k.tuft(Vector3(tx, 2.20 - 0.48 * absf(tx), -0.34 - 0.14 * (i % 3)), 0.17, 5, "moss" if i % 2 else "grass")
	# Round frame, and the cold store behind it.
	var c := Vector3(0, 0.92, 0.10)
	k.lathe([Vector2(0.72, -0.20), Vector2(0.92, -0.20), Vector2(0.92, 0.16), Vector2(0.84, 0.22), Vector2(0.72, 0.22), Vector2(0.72, -0.20)], "steel", MeshKit.at(c, Vector3(90, 0, 0)), 36, 0.016, 1.2)
	for i in 12:
		var a := TAU * i / 12
		k.cyl(0.040, 0.05, "brass", MeshKit.at(c + Vector3(cos(a) * 0.83, sin(a) * 0.83, 0.22), Vector3(90, 0, 0)), 8, 0.008)
	k.cyl(0.74, 0.04, "cloth_blue", MeshKit.at(c + Vector3(0, 0, -0.16), Vector3(90, 0, 0)), 32, 0.004)
	for row in 5:
		for col in 6:
			var p := Vector2(-0.50 + col * 0.20, -0.44 + row * 0.22)
			if p.length() > 0.62:
				continue
			var out := 0.10 if (row == 2 and col == 2) else 0.0
			k.box(Vector3(0.18, 0.19, 0.10), "wood" if (row + col) % 5 else "mint", MeshKit.at(c + Vector3(p.x, p.y, -0.10 + out)), 0.014, 0.7)
			k.box(Vector3(0.09, 0.05, 0.01), "cream", MeshKit.at(c + Vector3(p.x, p.y + 0.03, -0.045 + out)), 0.002, 0.4)
			k.ball(Vector3.ONE * 0.014, "brass", MeshKit.at(c + Vector3(p.x, p.y - 0.045, -0.04 + out)), 0, 0, 0.4)
	k.light(c + Vector3(-0.15, 0.1, 0.45), "9ff4ff", 1.6, 1.5)
	# Door swung wide on the right, wheel and bolts showing.
	var dr := k.group(c + Vector3(0.90, 0, 0.24), Vector3(0, -16, 0), "Door")
	dr.cyl(0.74, 0.20, "steel", MeshKit.at(Vector3(0.72, 0, 0.06), Vector3(90, 0, 0)), 36, 0.03)
	dr.cyl(0.56, 0.05, "teal", MeshKit.at(Vector3(0.72, 0, 0.18), Vector3(90, 0, 0)), 32, 0.02)
	dr.ring(0.27, 0.030, "brass", MeshKit.at(Vector3(0.72, 0, 0.32), Vector3(90, 0, 0)), 28)
	for i in 3:
		var a := TAU * i / 3 + 0.3
		dr.rod(Vector3(0.72, 0, 0.32), Vector3(0.72 + cos(a) * 0.36, sin(a) * 0.36, 0.32), 0.022, "brass", 1.0, 0.8)
	dr.cyl(0.08, 0.20, "brass", MeshKit.at(Vector3(0.72, 0, 0.27), Vector3(90, 0, 0)), 16, 0.012)
	for i in 6:
		var a := TAU * i / 6
		dr.cyl(0.045, 0.16, "steel", Transform3D(MeshKit.between(Vector3.ZERO, Vector3(cos(a), sin(a), 0)).basis, Vector3(0.72 + cos(a) * 0.76, sin(a) * 0.76, 0.06)), 12, 0.010)
	# Packets dropped on the step.
	k.box(Vector3(1.0, 0.10, 0.46), "granite", MeshKit.at(Vector3(-0.05, 0.05, 0.56)), 0.03)
	for p: Array in [[-0.34, 0.60, 20, "red"], [-0.12, 0.70, -14, "yellow"], [0.10, 0.56, 42, "board"]]:
		k.box(Vector3(0.13, 0.014, 0.18), "cream", MeshKit.at(Vector3(p[0], 0.11, p[1]), Vector3(0, p[2], 0)), 0.002, 0.8)
		k.box(Vector3(0.09, 0.016, 0.08), p[3], MeshKit.at(Vector3(p[0], 0.112, p[1]), Vector3(0, p[2], 0)), 0.002, 0.3)
	k.sprout(Vector3(-0.58, 0, 0.84), 0.20)
	# Hinge straps.
	for y: float in [-0.30, 0.30]:
		k.box(Vector3(0.34, 0.10, 0.10), "iron", MeshKit.at(c + Vector3(0.92, y, 0.26)), 0.02)


static func _rack(k: MeshKit, h: float, dead := false) -> void:
	k.box(Vector3(0.62, h, 0.66), "iron", MeshKit.at(Vector3(0, h * 0.5, 0)), 0.03, 1.2)
	k.box(Vector3(0.52, h - 0.16, 0.02), "black", MeshKit.at(Vector3(0, h * 0.5 + 0.02, 0.332)), 0.004, 0.7)
	var units := int((h - 0.24) / 0.125)
	for i in units:
		var y := 0.17 + i * 0.125
		k.box(Vector3(0.47, 0.095, 0.03), "steel", MeshKit.at(Vector3(0, y, 0.345)), 0.010, 0.5)
		for j in 5:
			k.box(Vector3(0.030, 0.045, 0.01), "black", MeshKit.at(Vector3(-0.17 + j * 0.05, y, 0.362)), 0.002, 0.0)
		if not dead or i > 3:
			for j in 3:
				if k.rng.randf() < 0.78:
					k.ball(Vector3(0.014, 0.014, 0.008), ["cyan_on", "amber_on", "cyan_on"][j], MeshKit.at(Vector3(0.11 + j * 0.045, y, 0.363)), 0, 0, 0.0)


static func _server_aisle(k: MeshKit) -> void:
	k.slab(2.9, 2.4, "tile", 0.48)
	# Knee-deep water held by the raised kerb.
	for s: float in [-1.0, 1.0]:
		k.box(Vector3(2.98, 0.34, 0.09), "iron", MeshKit.at(Vector3(0, 0.12, 1.20 * s)), 0.02)
		k.box(Vector3(0.09, 0.34, 2.48), "iron", MeshKit.at(Vector3(1.45 * s, 0.12, 0)), 0.02)
	k.box(Vector3(2.84, 0.05, 2.34), "pond", MeshKit.at(Vector3(0, 0.22, 0)), 0.004, 0.5)
	for r: Array in [[-0.92, -0.72, 1.72, 0, false], [-0.22, -0.74, 1.72, 0, false], [0.50, -0.70, 1.72, 3, true]]:
		_rack(k.group(Vector3(r[0], 0, r[1]), Vector3(0, 0, r[3]), "Rack"), r[2], r[4])
	# One has given up and leans into the corner.
	_rack(k.group(Vector3(1.02, 0.10, 0.34), Vector3(-14, 24, -13), "RackFallen"), 1.15, true)
	for p: Array in [[-0.62, 0.02, 0.15, 0.20], [0.14, 0.10, 0.06, 0.16]]:
		k.ring(p[3], 0.010, "cyan_on", Transform3D(Basis.from_scale(Vector3(1, 1, 0.8)), Vector3(p[0], 0.248, p[1] + 0.35)), 26, 0.0)
	# Ceiling duct and hanging cables.
	k.cyl(0.13, 2.5, "steel", MeshKit.at(Vector3(-0.10, 2.02, -0.72), Vector3(0, 0, 90)), 20, 0.02)
	for x: float in [-1.0, -0.1, 0.8]:
		k.ring(0.145, 0.022, "iron", MeshKit.at(Vector3(x, 2.02, -0.72), Vector3(0, 0, 90)), 22, 0.7)
	for c: Array in [[-0.70, 0.9, "red"], [-0.05, 1.2, "blue"], [0.22, 0.8, "yellow"], [0.70, 1.0, "red"]]:
		k.tube(MeshKit.smooth_path([Vector3(c[0], 1.95, -0.60), Vector3(c[0] + 0.05, 1.60, -0.30), Vector3(c[0] + 0.14, 1.95 - c[1], -0.26), Vector3(c[0] + 0.22, 1.50, -0.34)]), 0.018, c[2], 1.0, 8, false, 0.7)
	# Planks laid by the player, and lilies that moved in on their own.
	for i in 2:
		k.box(Vector3(0.26, 0.05, 1.28), "wood", MeshKit.at(Vector3(-0.62 + i * 0.29, 0.30, 0.48), Vector3(0, -4 + i * 7, 0)), 0.012, 1.0, 0.004)
	for z: float in [0.10, 0.90]:
		k.box(Vector3(0.66, 0.06, 0.10), "wood_dark", MeshKit.at(Vector3(-0.48, 0.265, z)), 0.012, 0.8)
	for p: Array in [[0.34, 0.58, 0.17], [0.66, 0.84, 0.13], [0.10, 0.92, 0.11], [-1.14, 0.44, 0.13]]:
		var poly := PackedVector2Array([Vector2.ZERO])
		for i in 13:
			poly.append(Vector2.from_angle(0.35 + (TAU - 0.7) * i / 12) * p[2])
		k.prism(poly, 0.022, 0.004, "leaf", MeshKit.at(Vector3(p[0], 0.26, p[1]), Vector3(-90, 0, k.rng.randf() * 360)), PackedByteArray(), Vector3.ONE, 0.7)
	for i in 9:
		var a := TAU * i / 9
		k.blade(Vector3(0.36, 0.27, 0.58), Vector3(cos(a), 0.9, sin(a)), 0.12, 0.030, 0.02, "petal_pink", 0.5, 0.5)
	k.light(Vector3(-0.30, 0.95, 0.10), "5fe8ff", 2.0, 2.2)
	k.light(Vector3(0.65, 0.70, 0.75), "ffa24a", 0.9, 1.4)


static func _power_junction(k: MeshKit) -> void:
	k.slab(2.1, 1.7, "tile", 0.42)
	# Back wall with the board on it.
	k.box(Vector3(2.0, 1.9, 0.14), "brick", MeshKit.at(Vector3(0, 0.95, -0.66)), 0.03, 1.1)
	k.box(Vector3(2.08, 0.10, 0.22), "granite", MeshKit.at(Vector3(0, 1.93, -0.66)), 0.025)
	k.box(Vector3(1.46, 1.24, 0.16), "teal", MeshKit.at(Vector3(-0.06, 1.12, -0.53)), 0.04)
	k.box(Vector3(1.32, 1.10, 0.02), "iron", MeshKit.at(Vector3(-0.06, 1.12, -0.445)), 0.006, 0.8)
	# Three routes. Only one can be live.
	var tones := ["lens_red", "amber_on", "lens_red"]
	for i in 3:
		var x := -0.50 + i * 0.44
		k.cyl(0.095, 0.05, "brass", MeshKit.at(Vector3(x, 1.52, -0.42), Vector3(90, 0, 0)), 20, 0.010)
		k.ball(Vector3(0.072, 0.072, 0.045), tones[i], MeshKit.at(Vector3(x, 1.52, -0.395)), 0, 0, 0.5)
		k.cyl(0.085, 0.05, "black", MeshKit.at(Vector3(x, 1.24, -0.42), Vector3(90, 0, 0)), 18, 0.012)
		k.ring(0.088, 0.016, "steel", MeshKit.at(Vector3(x, 1.24, -0.395), Vector3(90, 0, 0)), 22, 0.7)
		k.box(Vector3(0.03, 0.14, 0.012), "amber_on" if i == 1 else "iron", MeshKit.at(Vector3(x, 1.38, -0.43)), 0.003, 0.3)
		# Little door icons, one per route.
		k.box(Vector3(0.16, 0.20, 0.015), "cream", MeshKit.at(Vector3(x, 0.72, -0.43)), 0.006, 0.7)
		k.box(Vector3(0.07, 0.12, 0.010), ["red", "pumpkin", "blue"][i], MeshKit.at(Vector3(x, 0.70, -0.418)), 0.003, 0.3)
	# Cable in the middle socket, two more waiting on the floor.
	k.cyl(0.066, 0.14, "red", MeshKit.at(Vector3(-0.06, 1.24, -0.33), Vector3(90, 0, 0)), 16, 0.012)
	k.tube(MeshKit.smooth_path([Vector3(-0.06, 1.24, -0.27), Vector3(-0.04, 1.14, 0.02), Vector3(0.10, 0.60, 0.16), Vector3(0.30, 0.08, 0.20), Vector3(0.66, 0.05, 0.02), Vector3(0.80, 0.30, -0.24)]), 0.036, "red")
	for c: Array in [["blue", -0.66, 0.46, 0.5], ["yellow", -0.10, 0.60, -0.4]]:
		var p0 := Vector3(c[1], 0.07, c[2])
		k.tube(MeshKit.smooth_path([p0, p0 + Vector3(0.22, -0.02, 0.10), p0 + Vector3(0.34, -0.02, -0.16), p0 + Vector3(0.02, 0.0, -0.30), p0 + Vector3(-0.22, 0.02, -0.52)]), 0.034, c[0])
		k.cyl(0.060, 0.13, c[0], Transform3D(MeshKit.between(Vector3.ZERO, Vector3(-1, 0.05, -0.3)).basis, p0 + Vector3(-0.06, 0.01, -0.02)), 16, 0.012)
		for s: float in [-1.0, 1.0]:
			k.rod(p0 + Vector3(-0.11, 0.01, -0.03 + 0.022 * s), p0 + Vector3(-0.18, 0.015, -0.05 + 0.022 * s), 0.009, "brass", 1.0, 0.5)
	# The big lever, at hand height.
	k.box(Vector3(0.20, 0.56, 0.12), "steel", MeshKit.at(Vector3(0.84, 1.06, -0.53)), 0.03)
	k.box(Vector3(0.05, 0.40, 0.02), "black", MeshKit.at(Vector3(0.84, 1.06, -0.465)), 0.004, 0.5)
	k.rod(Vector3(0.84, 1.04, -0.47), Vector3(0.84, 1.24, -0.20), 0.024, "steel")
	k.ball(Vector3.ONE * 0.062, "red", MeshKit.at(Vector3(0.84, 1.26, -0.17)))
	# Transformer humming in the corner.
	k.box(Vector3(0.42, 0.50, 0.36), "iron", MeshKit.at(Vector3(0.80, 0.27, -0.30)), 0.03)
	for i in 5:
		k.box(Vector3(0.02, 0.38, 0.40), "steel", MeshKit.at(Vector3(0.64 + i * 0.08, 0.27, -0.30)), 0.005, 0.5)
	for i in 3:
		k.lathe([Vector2(0, 0), Vector2(0.045, 0), Vector2(0.030, 0.03), Vector2(0.045, 0.06), Vector2(0.030, 0.09), Vector2(0.02, 0.13), Vector2(0, 0.13)], "cream", MeshKit.at(Vector3(0.68 + i * 0.12, 0.52, -0.30)), 14, 0.006, 0.8)
	k.light(Vector3(-0.06, 1.44, 0.02), "ffa83a", 1.9, 1.7)
	k.light(Vector3(0.10, 0.50, 0.70), "ff8a4a", 0.5, 1.3)


static func _buried_barrel(k: MeshKit) -> void:
	k.plinth(Vector2(1.15, 1.0), 9)
	# A ring of thrown-up earth round the hole.
	k.cyl(0.52, 0.03, "black", MeshKit.at(Vector3(-0.05, 0.02, 0.0)), 28, 0.004)
	for i in 34:
		var a := TAU * i / 34
		var r := k.rng.randf_range(0.50, 0.68)
		k.rock(k.rng.randf_range(0.07, 0.13), Vector3(-0.05 + cos(a) * r, 0.05, sin(a) * r * 0.92), "soil_rich")
	var b := k.group(Vector3(-0.05, 0.16, -0.02), Vector3(16, 0, -17), "Barrel")
	b.lathe([Vector2(0.0, -0.35), Vector2(0.33, -0.35), Vector2(0.335, -0.02), Vector2(0.362, 0.01), Vector2(0.362, 0.05), Vector2(0.335, 0.08), Vector2(0.335, 0.38), Vector2(0.362, 0.41), Vector2(0.362, 0.46), Vector2(0.325, 0.47), Vector2(0.315, 0.34), Vector2(0, 0.34)], "orange", Transform3D.IDENTITY, 34, 0.012, 1.2)
	b.cyl(0.31, 0.02, "black", MeshKit.at(Vector3(0, 0.35, 0)), 28, 0.003)
	# Faded warning stripe.
	for i in 7:
		var a := deg_to_rad(38 + i * 15)
		b.box(Vector3(0.05, 0.13, 0.012), "black" if i % 2 else "cream", Transform3D(Basis(Vector3.UP, PI * 0.5 - a) * Basis(Vector3.BACK, 0.4), Vector3(cos(a) * 0.338, 0.23, sin(a) * 0.338)), 0.003, 0.3)
	# What was inside: board, gears, coil, bulb, somebody's radio.
	b.box(Vector3(0.30, 0.34, 0.022), "board", MeshKit.at(Vector3(-0.10, 0.50, -0.06), Vector3(-10, 18, 14)), 0.006)
	for t: Array in [[-0.16, 0.58, 0.07, 0.05], [-0.06, 0.50, 0.08, 0.08]]:
		b.box(Vector3(t[2], t[3], 0.05), "black", MeshKit.at(Vector3(t[0], t[1], -0.055), Vector3(-10, 18, 14)), 0.005, 0.5)
	_gear(b, MeshKit.at(Vector3(0.14, 0.50, 0.06), Vector3(70, 0, -24)), 0.13, "brass")
	b.tube(MeshKit.smooth_path([Vector3(0.10, 0.34, -0.14), Vector3(0.16, 0.66, -0.16), Vector3(0.30, 0.64, -0.10), Vector3(0.42, 0.40, -0.06), Vector3(0.44, 0.20, -0.02)]), 0.016, "red", 1.0, 8, false, 0.7)
	b.tube(MeshKit.smooth_path([Vector3(0.02, 0.34, 0.16), Vector3(0.0, 0.58, 0.20), Vector3(-0.10, 0.60, 0.30), Vector3(-0.18, 0.36, 0.38)]), 0.016, "cyan_on", 1.0, 8, false, 0.7)
	# Lid prised off and lying on the spoil.
	k.cyl(0.35, 0.045, "orange", MeshKit.at(Vector3(0.72, 0.16, 0.20), Vector3(12, 0, -26)), 32, 0.014)
	k.cyl(0.06, 0.03, "steel", MeshKit.at(Vector3(0.78, 0.17, 0.26), Vector3(12, 0, -26)), 14, 0.008)
	# The haul, set out on the grass.
	_gear(k, MeshKit.at(Vector3(0.30, 0.05, 0.72), Vector3(6, 0, 0)), 0.11, "copper")
	k.box(Vector3(0.28, 0.18, 0.10), "red", MeshKit.at(Vector3(-0.48, 0.10, 0.66), Vector3(-12, 24, 0)), 0.02)
	k.cyl(0.055, 0.02, "iron", MeshKit.at(Vector3(-0.49, 0.10, 0.725), Vector3(78, 24, 0)), 16, 0.004)
	k.box(Vector3(0.08, 0.025, 0.012), "window_on", MeshKit.at(Vector3(-0.395, 0.145, 0.68), Vector3(-12, 24, 0)), 0.002, 0.3)
	k.rod(Vector3(-0.58, 0.18, 0.66), Vector3(-0.66, 0.42, 0.62), 0.008, "steel", 1.0, 0.5)
	k.ball(Vector3(0.055, 0.055, 0.055), "moon_on", MeshKit.at(Vector3(0.04, 0.06, 0.78)), 0, 0, 0.8)
	k.cyl(0.030, 0.06, "brass", MeshKit.at(Vector3(0.10, 0.04, 0.80), Vector3(0, 0, 70)), 12, 0.006)
	# Spade standing in the heap.
	k.rod(Vector3(-0.72, 0.16, -0.18), Vector3(-0.90, 1.10, -0.30), 0.026, "wood")
	k.rod(Vector3(-0.96, 1.10, -0.22), Vector3(-0.84, 1.12, -0.38), 0.028, "wood")
	k.prism(PackedVector2Array([Vector2(-0.10, 0.20), Vector2(0.10, 0.20), Vector2(0.095, -0.04), Vector2(0, -0.14), Vector2(-0.095, -0.04)]), 0.025, 0.006, "steel", Transform3D(MeshKit.between(Vector3(-0.72, 0.16, -0.18), Vector3(-0.90, 1.10, -0.30)).basis * Basis(Vector3.UP, 0.6), Vector3(-0.71, 0.12, -0.17)))


static func _gear(k: MeshKit, xf: Transform3D, r: float, id: String) -> void:
	k.lathe([Vector2(r * 0.28, -0.022), Vector2(r * 0.84, -0.022), Vector2(r * 0.84, 0.022), Vector2(r * 0.28, 0.022), Vector2(r * 0.28, -0.022)], id, xf, 24, 0.006)
	for i in 9:
		var a := TAU * i / 9
		k.box(Vector3(r * 0.30, 0.042, r * 0.26), id, xf * Transform3D(Basis(Vector3.UP, -a), Vector3(cos(a), 0, sin(a)) * r * 0.92), 0.007, 0.8)


static func _fish(k: MeshKit, xf: Transform3D, s: float, id: String) -> void:
	k.lathe([Vector2(0, -0.30 * s), Vector2(0.045 * s, -0.24 * s), Vector2(0.095 * s, -0.06 * s), Vector2(0.088 * s, 0.10 * s), Vector2(0.045 * s, 0.22 * s), Vector2(0, 0.25 * s)], id, xf * MeshKit.at(Vector3.ZERO, Vector3(0, 0, -90)), 20, 0.0, 1.0, Vector2(1.25, 0.62))
	k.prism(PackedVector2Array([Vector2(-0.24, 0), Vector2(-0.42, 0.13), Vector2(-0.37, 0), Vector2(-0.42, -0.13)]), 0.02, 0.004, "red", xf * Transform3D(Basis.from_scale(Vector3(s, s, 1)), Vector3.ZERO), PackedByteArray(), Vector3.ONE, 0.8)
	k.prism(PackedVector2Array([Vector2(-0.12, 0.10), Vector2(0.10, 0.10), Vector2(-0.02, 0.20), Vector2(-0.14, 0.18)]), 0.016, 0.003, "red", xf * Transform3D(Basis.from_scale(Vector3(s, s, 1)), Vector3.ZERO), PackedByteArray(), Vector3.ONE, 0.8)
	for z: float in [-1.0, 1.0]:
		k.ball(Vector3(0.020, 0.020, 0.010) * s, "cloth_cream", xf * MeshKit.at(Vector3(0.155 * s, 0.025 * s, 0.048 * s * z)), 0, 0, 0.5)
		k.ball(Vector3(0.010, 0.010, 0.008) * s, "black", xf * MeshKit.at(Vector3(0.160 * s, 0.025 * s, 0.056 * s * z)), 0, 0, 0.0)


static func _fishing_jetty(k: MeshKit) -> void:
	# Bank at the back left, river everywhere else.
	var n := 30
	var poly := PackedVector2Array()
	for i in n:
		var a := TAU * i / n
		poly.append(Vector2(cos(a) * 1.55, sin(a) * 1.25) * k.rng.randf_range(0.97, 1.03))
	k.prism(poly, 0.34, 0.03, "soil", MeshKit.at(Vector3(0, -0.20, 0), Vector3(-90, 0, 0)), PackedByteArray(), Vector3.ONE, 1.5)
	k.prism(MeshKit._inset(poly, 0.06), 0.06, 0.012, "pond", MeshKit.at(Vector3(0, -0.01, 0), Vector3(-90, 0, 0)), PackedByteArray(), Vector3.ONE, 0.6)
	var bank := k.group(Vector3(-0.72, 0.12, -0.52), Vector3(0, 26, 0), "Bank")
	bank.plinth(Vector2(0.84, 0.52), 8)
	# Jetty.
	var j := k.group(Vector3(-0.30, 0, -0.18), Vector3(0, -24, 0), "Jetty")
	for x: float in [-0.10, 0.50, 1.10]:
		for s: float in [-1.0, 1.0]:
			j.cyl(0.050, 0.62, "wood_dark", MeshKit.at(Vector3(x, 0.18, 0.29 * s)), 12, 0.012)
	for s: float in [-1.0, 1.0]:
		j.beam(Vector3(-0.40, 0.25, 0.22 * s), Vector3(1.20, 0.25, 0.22 * s), 0.07, 0.06, "wood_dark")
	for i in 11:
		j.box(Vector3(0.135, 0.045, 0.62), "wood", MeshKit.at(Vector3(-0.36 + i * 0.148, 0.305, 0), Vector3(0, k.rng.randf_range(-2.5, 2.5), k.rng.randf_range(-1, 1))), 0.012, 0.8, 0.003)
	# Rod propped on a post, line out, float bobbing.
	j.rod(Vector3(0.74, 0.34, 0.10), Vector3(1.62, 1.28, 0.34), 0.020, "wood", 0.35)
	j.rod(Vector3(0.70, 0.30, 0.09), Vector3(0.88, 0.49, 0.14), 0.030, "red")
	j.cyl(0.045, 0.05, "brass", MeshKit.at(Vector3(0.90, 0.48, 0.19), Vector3(90, 0, 0)), 14, 0.008)
	j.tube(MeshKit.smooth_path([Vector3(1.62, 1.28, 0.34), Vector3(1.56, 0.80, 0.62), Vector3(1.44, 0.10, 0.84)]), 0.006, "cloth_cream", 1.0, 5, false, 0.0)
	var fl := j.root.transform * Vector3(1.44, 0.09, 0.84)
	k.ball(Vector3.ONE * 0.048, "red", MeshKit.at(fl))
	k.ball(Vector3(0.036, 0.022, 0.036), "cream", MeshKit.at(fl + Vector3(0, 0.040, 0)), 0, 0, 0.5)
	for r: float in [0.11, 0.18]:
		k.ring(r, 0.008, "water", Transform3D(Basis.from_scale(Vector3(1, 1, 0.9)), Vector3(fl.x, 0.028, fl.z)), 26, 0.0)
	# Bucket with today's first fish, stool, and yesterday's catch: a circuit board.
	var bu := MeshKit.at(Vector3(0.20, 0.33, 0.08))
	j.lathe([Vector2(0, 0), Vector2(0.11, 0), Vector2(0.14, 0.22), Vector2(0.125, 0.22), Vector2(0.11, 0.15), Vector2(0, 0.15)], "steel", bu, 20, 0.008)
	j.cyl(0.115, 0.02, "water", bu * MeshKit.at(Vector3(0, 0.17, 0)), 18, 0.002)
	_fish(j, bu * MeshKit.at(Vector3(0.02, 0.24, 0), Vector3(0, 0, -76)), 0.62, "blue")
	j.box(Vector3(0.20, 0.025, 0.15), "board", MeshKit.at(Vector3(0.52, 0.345, -0.12), Vector3(0, 28, 0)), 0.005, 0.8)
	for i in 2:
		j.box(Vector3(0.05, 0.03, 0.04), "black", MeshKit.at(Vector3(0.49 + i * 0.07, 0.365, -0.13 + i * 0.02), Vector3(0, 28, 0)), 0.004, 0.4)
	# A fish clears the water.
	_fish(k, MeshKit.at(Vector3(-0.44, 0.46, 0.84), Vector3(0, 10, 32)), 1.0, "pumpkin")
	k.ring(0.17, 0.014, "water", Transform3D(Basis.from_scale(Vector3(1, 1, 0.8)), Vector3(-0.66, 0.03, 0.84)), 24, 0.0)
	for p: Array in [[-0.16, 0.20, 0.84, 0.030], [-0.24, 0.30, 0.76, 0.024], [-0.04, 0.28, 0.88, 0.022], [-0.28, 0.16, 0.86, 0.020]]:
		k.drop(Vector3(p[0] - 0.52, p[1], p[2] + 0.04), p[3], Vector3(0.2, -1, 0))
	# Reeds and lilies coming back.
	for c: Array in [[-1.18, 0.34], [-0.96, 0.52], [1.02, -0.62]]:
		for i in 6:
			var b := Vector3(c[0] + k.rng.randf_range(-0.10, 0.10), 0, c[1] + k.rng.randf_range(-0.08, 0.08))
			var h := k.rng.randf_range(0.42, 0.68)
			if i % 2 == 0:
				k.rod(b, b + Vector3(0.03, h, 0), 0.010, "leaf_dark", 1.0, 0.6)
				k.ball(Vector3(0.026, 0.085, 0.026), "leather", MeshKit.at(b + Vector3(0.03, h, 0)), 0, 0, 0.8)
			else:
				k.blade(b, Vector3(k.rng.randf_range(-0.3, 0.3), 1, k.rng.randf_range(-0.2, 0.2)), h, 0.030, 0.05, "leaf", 0.3, 0.7)
	for p: Array in [[0.16, 0.92, 0.13], [-1.12, 0.66, 0.10], [0.72, -0.72, 0.14]]:
		var lp := PackedVector2Array([Vector2.ZERO])
		for i in 13:
			lp.append(Vector2.from_angle(0.35 + (TAU - 0.7) * i / 12) * p[2])
		k.prism(lp, 0.022, 0.004, "leaf", MeshKit.at(Vector3(p[0], 0.035, p[1]), Vector3(-90, 0, k.rng.randf() * 360)), PackedByteArray(), Vector3.ONE, 0.7)
