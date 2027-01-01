class_name FarmItems
extends RefCounted
## The ten farm items. Each builder takes a MeshKit whose origin sits on the ground.



static func build(id: String) -> Node3D:
	var n := Node3D.new()
	n.name = id
	var k := MeshKit.new(n, hash(id) % 9973)
	match id:
		"seedling_table": _seedling_table(k)
		"drone_can": _drone_can(k)
		"fan_windmill": _fan_windmill(k)
		"wind_up_sprinkler": _sprinkler(k)
		"little_tractor": _tractor(k)
		"gumball_seeder": _seeder(k)
		"barrel_composter": _composter(k)
		"trolley_barrow": _barrow(k)
		"fridge_frame": _fridge_frame(k)
		"signal_lamp": _signal_lamp(k)
		_: push_error("Unknown item: %s" % id)
	return n


static func _arc(r0: float, r1: float, a0: float, a1: float, steps: int) -> PackedVector2Array:
	var p := PackedVector2Array()
	for i in steps + 1:
		p.append(Vector2.from_angle(deg_to_rad(lerpf(a0, a1, float(i) / steps))) * r1)
	for i in steps + 1:
		p.append(Vector2.from_angle(deg_to_rad(lerpf(a1, a0, float(i) / steps))) * r0)
	return p


## Wheel spinning about Z. Returns its group so it can be turned.
static func _wheel(k: MeshKit, pos: Vector3, r: float, w: float, hub: String, lugs := 0, spokes := 0) -> MeshKit:
	var g := k.group(pos, Vector3.ZERO, "Wheel")
	var lay := MeshKit.at(Vector3.ZERO, Vector3(90, 0, 0))
	var inner := r * (0.60 if spokes == 0 else 0.84)
	g.lathe([Vector2(inner, -w * 0.38), Vector2(r * 0.92, -w * 0.5), Vector2(r, -w * 0.3), Vector2(r, w * 0.3), Vector2(r * 0.92, w * 0.5), Vector2(inner, w * 0.38), Vector2(inner, -w * 0.38)], "rubber", lay, 36, 0.015)
	for i in lugs:
		var a := TAU * i / lugs
		for s: float in [-1.0, 1.0]:
			var b := Basis(Vector3.BACK, a + s * 0.07) * Basis(Vector3.UP, s * 0.5)
			g.box(Vector3(r * 0.10, r * 0.13, w * 0.52), "rubber", Transform3D(b, Vector3(cos(a + s * 0.07), sin(a + s * 0.07), 0) * r * 1.0 + Vector3(0, 0, s * w * 0.23)), 0.012, 0.6)
	if spokes == 0:
		g.lathe([Vector2(0, -w * 0.30), Vector2(inner, -w * 0.36), Vector2(inner, w * 0.36), Vector2(inner * 0.86, w * 0.36), Vector2(inner * 0.70, w * 0.16), Vector2(inner * 0.34, w * 0.16), Vector2(inner * 0.28, w * 0.42), Vector2(0, w * 0.42)], hub, lay, 30, 0.012)
		for i in 5:
			var a := TAU * i / 5 + 0.3
			g.cyl(r * 0.035, 0.03, "iron", MeshKit.at(Vector3(cos(a) * inner * 0.52, sin(a) * inner * 0.52, w * 0.17), Vector3(90, 0, 0)), 8, 0.004)
	else:
		g.ring(inner, r * 0.035, hub, lay, 36, 0.8)
		for i in spokes:
			var a := TAU * i / spokes
			g.rod(Vector3.ZERO, Vector3(cos(a), sin(a), 0) * inner, r * 0.028, hub, 1.0, 0.7)
		g.cyl(r * 0.15, w * 1.15, hub, lay, 16, 0.01)
	return g


static func _hat(k: MeshKit, xf: Transform3D, s := 1.0) -> void:
	k.lathe([Vector2(0, 0), Vector2(0.30 * s, 0.02 * s), Vector2(0.33 * s, 0.05 * s), Vector2(0.30 * s, 0.055 * s), Vector2(0.155 * s, 0.03 * s), Vector2(0.14 * s, 0.15 * s), Vector2(0.10 * s, 0.185 * s), Vector2(0, 0.17 * s)], "yellow", xf, 24, 0.008)
	k.ring(0.155 * s, 0.018 * s, "red", xf * MeshKit.at(Vector3(0, 0.055 * s, 0)), 24, 0.7)


static func _seedling_table(k: MeshKit) -> void:
	k.plinth(Vector2(1.25, 0.95))
	for x: float in [-0.72, 0.72]:
		for z: float in [-0.36, 0.36]:
			k.beam(Vector3(x * 1.06, 0, z * 1.1), Vector3(x, 0.74, z), 0.10, 0.10, "wood_teal")
		k.beam(Vector3(x, 0.24, -0.40), Vector3(x, 0.24, 0.40), 0.07, 0.05, "wood_teal")
	k.beam(Vector3(-0.78, 0.66, 0.40), Vector3(0.78, 0.66, 0.40), 0.12, 0.05, "wood_teal")
	k.beam(Vector3(0.77, 0.66, -0.40), Vector3(0.77, 0.66, 0.40), 0.05, 0.12, "wood_teal")
	for i in 4:
		k.box(Vector3(1.78, 0.07, 0.245), "wood", MeshKit.at(Vector3(k.rng.randf_range(-0.03, 0.03), 0.775, -0.375 + i * 0.25), Vector3(0, k.rng.randf_range(-0.6, 0.6), 0)), 0.018, 1.0, 0.004)
	for i in 4:
		k.box(Vector3(1.62, 0.04, 0.15), "wood_dark", MeshKit.at(Vector3(0, 0.27, -0.27 + i * 0.18)), 0.012, 0.8, 0.003)

	# Seed tray cut from a serving tray: soil cells and sprouts.
	k.box(Vector3(0.84, 0.10, 0.56), "orange", MeshKit.at(Vector3(-0.36, 0.865, -0.08)), 0.03)
	for x in 4:
		for z in 2:
			var p := Vector3(-0.66 + x * 0.20, 0.915, -0.205 + z * 0.25)
			k.box(Vector3(0.17, 0.04, 0.21), "soil_rich", MeshKit.at(p), 0.015, 0.6)
			k.sprout(p + Vector3(0, 0.01, 0), k.rng.randf_range(0.15, 0.27), 1 if (x + z) % 3 == 0 else 2)

	# Supermarket tomato, halved so the seeds can be scooped out.
	for i in 2:
		var xf := MeshKit.at(Vector3(0.25 + i * 0.27, 0.90, 0.28 - i * 0.05), Vector3(32, -25 + i * 62, 8))
		k.lathe([Vector2(0, -0.115), Vector2(0.07, -0.105), Vector2(0.12, -0.06), Vector2(0.135, 0), Vector2(0.115, 0.012), Vector2(0, 0.012)], "tomato", xf, 24, 0.006)
		k.cyl(0.108, 0.012, "flesh", xf * MeshKit.at(Vector3(0, 0.016, 0)), 24, 0.003)
		for c in 4:
			var a := TAU * c / 4 + 0.4
			k.ball(Vector3(0.030, 0.008, 0.040), "tomato", xf * MeshKit.at(Vector3(cos(a) * 0.062, 0.022, sin(a) * 0.062), Vector3(0, -rad_to_deg(a) + 90, 0)), 0, 0, 0.5)
			for s: float in [-1.0, 1.0]:
				k.ball(Vector3(0.010, 0.006, 0.014), "seed", xf * MeshKit.at(Vector3(cos(a + s * 0.25) * 0.066, 0.031, sin(a + s * 0.25) * 0.066)), 0, 0, 0.0)
	k.ball(Vector3(0.125, 0.11, 0.125), "tomato", MeshKit.at(Vector3(0.70, 0.925, 0.02)), 5, 0.10)
	for i in 5:
		var a := TAU * i / 5
		k.blade(Vector3(0.70, 1.02, 0.02), Vector3(cos(a), 0.35, sin(a)), 0.085, 0.018, 0.03, "leaf_dark")

	# Drying jars and a paper of loose seed.
	for i in 2:
		var p := Vector3(0.34 + i * 0.25, 0.81, -0.28)
		var h := 0.26 - i * 0.05
		k.cyl(0.075, h * 0.42, "seed" if i == 0 else "pumpkin", MeshKit.at(p + Vector3(0, h * 0.22 + 0.005, 0)), 18, 0.01)
		k.lathe([Vector2(0, 0), Vector2(0.095, 0), Vector2(0.10, h * 0.8), Vector2(0.075, h), Vector2(0.075, h + 0.02)], "glass", MeshKit.at(p), 22, 0.01)
		k.cyl(0.085, 0.045, "red" if i == 0 else "brass", MeshKit.at(p + Vector3(0, h + 0.035, 0)), 18, 0.01)
	k.box(Vector3(0.24, 0.012, 0.19), "cream", MeshKit.at(Vector3(-0.12, 0.818, 0.34), Vector3(0, 14, 0)), 0.003, 0.8)
	for i in 9:
		k.ball(Vector3(0.013, 0.008, 0.018), "pumpkin", MeshKit.at(Vector3(-0.12 + k.rng.randf_range(-0.08, 0.08), 0.832, 0.34 + k.rng.randf_range(-0.06, 0.06)), Vector3(0, k.rng.randf() * 360, 0)), 0, 0, 0.4)

	# Under-shelf: supermarket crate of fruit and a stack of pots.
	k.box(Vector3(0.52, 0.20, 0.36), "blue", MeshKit.at(Vector3(-0.30, 0.40, 0.03)), 0.025)
	for i in 6:
		k.ball(Vector3.ONE * 0.085, "tomato" if i % 2 == 0 else "pumpkin", MeshKit.at(Vector3(-0.46 + (i % 3) * 0.16, 0.515, -0.05 + (i / 3) * 0.16)), 5, 0.08, 0.8)
	for i in 3:
		k.lathe([Vector2(0, 0), Vector2(0.09, 0), Vector2(0.12, 0.13), Vector2(0.14, 0.13), Vector2(0.14, 0.18), Vector2(0.11, 0.18), Vector2(0.10, 0.08), Vector2(0, 0.08)], "copper", MeshKit.at(Vector3(0.40, 0.295 + i * 0.07, 0.03), Vector3(0, 0, i * 3)), 20, 0.01)


static func _drone_can(k: MeshKit) -> void:
	k.plinth(Vector2(0.98, 0.78))
	var b := k.group(Vector3(-0.08, 0.02, 0), Vector3(0, 0, 0), "Can")
	# The drone's shell, now a tank.
	b.lathe([Vector2(0, 0), Vector2(0.34, 0), Vector2(0.40, 0.06), Vector2(0.43, 0.24), Vector2(0.40, 0.44), Vector2(0.30, 0.56), Vector2(0.20, 0.60), Vector2(0.20, 0.64), Vector2(0.165, 0.64), Vector2(0.165, 0.52), Vector2(0, 0.52)], "cream", Transform3D.IDENTITY, 36, 0.016)
	b.lathe([Vector2(0.424, 0.15), Vector2(0.444, 0.16), Vector2(0.446, 0.29), Vector2(0.426, 0.30)], "orange", Transform3D.IDENTITY, 36, 0.006)
	b.cyl(0.165, 0.02, "water", MeshKit.at(Vector3(0, 0.575, 0)), 24, 0.002)
	# Camera eye and landing skids.
	var eye := MeshKit.at(Vector3(0.19, 0.24, 0.395), Vector3(90, 0, -25))
	b.lathe([Vector2(0, 0), Vector2(0.115, 0), Vector2(0.115, 0.06), Vector2(0.085, 0.08), Vector2(0.075, 0.05), Vector2(0, 0.05)], "iron", eye, 24, 0.01)
	b.ball(Vector3(0.07, 0.035, 0.07), "teal", eye * MeshKit.at(Vector3(0, 0.05, 0)), 0, 0, 0.6)
	b.ball(Vector3(0.018, 0.01, 0.018), "white_hot", eye * MeshKit.at(Vector3(0.024, 0.083, -0.02)), 0, 0, 0.0)
	# Two rotor arms kept: one guard is a side grip, the rest came off.
	for s: float in [-1.0, 1.0]:
		var hub := Vector3(-0.46, 0.40, 0.44 * s)
		b.tube(MeshKit.smooth_path([Vector3(-0.22, 0.30, 0.22 * s), Vector3(-0.36, 0.36, 0.34 * s), hub]), 0.045, "iron", 0.85)
		b.ring(0.20, 0.026, "orange", MeshKit.at(hub + Vector3(0, 0.02, 0)), 30)
		b.cyl(0.05, 0.10, "iron", MeshKit.at(hub + Vector3(0, 0.03, 0)), 14)
		for i in 2:
			var a := TAU * i / 2 + 0.5
			b.rod(hub + Vector3(0, 0.0, 0), hub + Vector3(cos(a + 1.57) * 0.19, 0.01, sin(a + 1.57) * 0.19), 0.014, "iron", 1.0, 0.7)
			b.prism(PackedVector2Array([Vector2(0.03, -0.02), Vector2(0.10, -0.045), Vector2(0.17, -0.03), Vector2(0.175, 0.01), Vector2(0.10, 0.025), Vector2(0.03, 0.02)]), 0.014, 0.004, "cream", Transform3D(Basis(Vector3.UP, -a) * Basis(Vector3.RIGHT, -PI * 0.5 + 0.2), hub + Vector3(0, 0.095, 0)), PackedByteArray(), Vector3.ONE, 0.7)
	# Carry handle wrapped in cloth.
	var h := MeshKit.smooth_path([Vector3(0.20, 0.54, 0), Vector3(0.20, 0.80, 0), Vector3(-0.02, 0.97, 0), Vector3(-0.34, 0.90, 0), Vector3(-0.50, 0.62, 0), Vector3(-0.40, 0.34, 0)], 7)
	b.tube(h, 0.034, "brass", 1.0, 12)
	b.tube(h.slice(11, 22), 0.050, "red", 1.0, 12)
	# Spout, with a rotor grille for the rose.
	b.tube(MeshKit.smooth_path([Vector3(0.34, 0.14, 0), Vector3(0.56, 0.26, 0), Vector3(0.76, 0.52, 0), Vector3(0.93, 0.70, 0)]), 0.075, "brass", 0.55, 14)
	b.rod(Vector3(0.28, 0.54, 0), Vector3(0.74, 0.50, 0), 0.018, "brass", 1.0, 0.8)
	var rose := Transform3D(MeshKit.between(Vector3.ZERO, Vector3(0.66, 0.72, 0)).basis, Vector3(0.93, 0.70, 0))
	b.lathe([Vector2(0.03, 0), Vector2(0.13, 0.11), Vector2(0.14, 0.14), Vector2(0.12, 0.15), Vector2(0, 0.17)], "copper", rose, 26, 0.008)
	for i in 10:
		var a := TAU * i / 7 if i < 7 else TAU * i / 3
		var r := 0.085 if i < 7 else 0.035
		b.ball(Vector3(0.012, 0.006, 0.012), "black", rose * MeshKit.at(Vector3(cos(a) * r, 0.160, sin(a) * r)), 0, 0, 0.0)
	# A few drops on their way to the seedlings.
	for d in [[1.08, 0.66, 0.10, 0.030], [1.10, 0.50, -0.06, 0.026], [1.02, 0.52, 0.03, 0.022], [1.06, 0.34, 0.12, 0.028], [1.13, 0.30, -0.02, 0.024]]:
		b.drop(Vector3(d[0], d[1], d[2]), d[3])
	k.sprout(Vector3(0.78, 0, 0.18), 0.22)
	k.sprout(Vector3(0.72, 0, -0.22), 0.16)
	k.ball(Vector3(0.13, 0.006, 0.09), "water", MeshKit.at(Vector3(0.58, 0.004, 0.34)), 0, 0, 0.6)


static func _fan_windmill(k: MeshKit) -> void:
	k.plinth(Vector2(1.15, 1.05))
	var top := 1.80
	var tw := k.group(Vector3.ZERO, Vector3(0, 32, 0), "Tower")
	for x: float in [-1.0, 1.0]:
		for z: float in [-1.0, 1.0]:
			tw.beam(Vector3(x * 0.46, 0, z * 0.46), Vector3(x * 0.15, top, z * 0.15), 0.085, 0.085, "wood")
	for lv: Array in [[0.45, 1.15], [1.15, 1.72]]:
		var w0 := lerpf(0.46, 0.15, lv[0] / top)
		var w1 := lerpf(0.46, 0.15, lv[1] / top)
		for s in 4:
			var r := Basis(Vector3.UP, s * PI * 0.5)
			tw.beam(r * Vector3(-w1, lv[1], w1), r * Vector3(w1, lv[1], w1), 0.06, 0.05, "wood_dark")
			tw.rod(r * Vector3(-w0, lv[0], w0), r * Vector3(w1, lv[1], w1), 0.014, "steel", 1.0, 0.7)
			tw.rod(r * Vector3(w0, lv[0], w0), r * Vector3(-w1, lv[1], w1), 0.014, "steel", 1.0, 0.7)
	tw.box(Vector3(0.46, 0.07, 0.46), "wood_dark", MeshKit.at(Vector3(0, top + 0.02, 0)), 0.015)

	# Server fan housing: square frame, round mouth, seven blades.
	var head := k.group(Vector3(0, top + 0.68, 0), Vector3(0, -14, 0), "Head")
	head.root.scale = Vector3.ONE * 1.22
	var c := 0.52
	for s in 4:
		var poly := PackedVector2Array()
		for i in 9:
			poly.append(Vector2.from_angle(deg_to_rad(-45 + 90.0 * i / 8)) * 0.47)
		poly.append_array([Vector2(c - 0.07, c), Vector2(c, c - 0.07), Vector2(c, -c + 0.07), Vector2(c - 0.07, -c)])
		head.prism(poly, 0.26, 0.018, "teal", Transform3D(Basis(Vector3.BACK, s * PI * 0.5), Vector3(0, 0, 0.12)))
		var q := Vector2.from_angle(PI * 0.25 + s * PI * 0.5) * 0.62
		head.cyl(0.035, 0.03, "brass", MeshKit.at(Vector3(q.x, q.y, 0.255), Vector3(90, 0, 0)), 10, 0.006)
	head.ring(0.475, 0.022, "brass", MeshKit.at(Vector3(0, 0, 0.25), Vector3(90, 0, 0)), 40, 0.8)
	for s in 4:
		var d := Vector2.from_angle(PI * 0.25 + s * PI * 0.5)
		head.rod(Vector3(d.x * 0.1, d.y * 0.1, -0.02), Vector3(d.x * 0.5, d.y * 0.5, -0.02), 0.022, "iron")
	var fan := head.group(Vector3(0, 0, 0.235), Vector3(0, 0, 9), "Fan")
	for i in 7:
		var a := TAU * i / 7
		var pts := PackedVector2Array([Vector2(0.10, -0.05), Vector2(0.26, -0.11), Vector2(0.415, -0.10), Vector2(0.43, 0.02), Vector2(0.40, 0.13), Vector2(0.25, 0.10), Vector2(0.10, 0.06)])
		fan.prism(pts, 0.028, 0.008, "orange" if i == 0 else "cream", Transform3D(Basis(Vector3.BACK, a) * Basis(Vector3.RIGHT, 0.45), Vector3.ZERO))
	fan.lathe([Vector2(0, -0.07), Vector2(0.13, -0.07), Vector2(0.13, 0.06), Vector2(0.09, 0.10), Vector2(0, 0.11)], "iron", MeshKit.at(Vector3.ZERO, Vector3(90, 0, 0)), 24)
	fan.cyl(0.055, 0.02, "red", MeshKit.at(Vector3(0, 0, 0.11), Vector3(90, 0, 0)), 16, 0.005)

	# Tail vane cut from a circuit board.
	head.rod(Vector3(0, 0, 0), Vector3(0, 0.06, -1.30), 0.03, "iron")
	var vane := Transform3D(Basis(Vector3.UP, PI * 0.5), Vector3(0, 0.08, -1.38))
	head.prism(PackedVector2Array([Vector2(-0.28, -0.10), Vector2(0.25, -0.30), Vector2(0.38, -0.30), Vector2(0.38, 0.30), Vector2(0.25, 0.30), Vector2(-0.28, 0.10)]), 0.03, 0.01, "board", vane)
	for t: Array in [[-0.08, 0.05, 0.12, 0.07], [0.20, 0.13, 0.12, 0.12], [0.18, -0.12, 0.16, 0.08], [0.02, -0.08, 0.06, 0.06]]:
		head.box(Vector3(t[2], t[3], 0.05), "black" if t[2] > 0.1 else "brass", vane * MeshKit.at(Vector3(t[0], t[1], 0.0)), 0.006, 0.6)

	# Pump, and the hand valve that someone has to open.
	k.rod(Vector3(0, 0.60, 0), Vector3(0, top + 0.1, 0), 0.022, "steel")
	k.lathe([Vector2(0, 0), Vector2(0.16, 0), Vector2(0.16, 0.05), Vector2(0.10, 0.07), Vector2(0.10, 0.50), Vector2(0.13, 0.52), Vector2(0.13, 0.60), Vector2(0.05, 0.64), Vector2(0, 0.64)], "red", Transform3D.IDENTITY, 24, 0.01)
	k.tube(MeshKit.smooth_path([Vector3(0.05, 0.42, 0.06), Vector3(0.26, 0.44, 0.28), Vector3(0.42, 0.44, 0.46), Vector3(0.47, 0.34, 0.52)]), 0.05, "red", 0.9, 12)
	k.rod(Vector3(0.27, 0.46, 0.29), Vector3(0.27, 0.60, 0.29), 0.018, "brass")
	k.ring(0.085, 0.016, "yellow", MeshKit.at(Vector3(0.27, 0.60, 0.29)), 20)
	k.rod(Vector3(0.19, 0.60, 0.29), Vector3(0.35, 0.60, 0.29), 0.012, "yellow", 1.0, 0.6)
	k.rod(Vector3(0.27, 0.60, 0.21), Vector3(0.27, 0.60, 0.37), 0.012, "yellow", 1.0, 0.6)
	var tub := MeshKit.at(Vector3(0.56, 0, 0.62))
	k.lathe([Vector2(0, 0), Vector2(0.24, 0), Vector2(0.30, 0.24), Vector2(0.265, 0.24), Vector2(0.25, 0.14), Vector2(0, 0.14)], "wood", tub, 20, 0.01)
	k.ring(0.262, 0.016, "iron", tub * MeshKit.at(Vector3(0, 0.07, 0)), 28, 0.7)
	k.ring(0.290, 0.016, "iron", tub * MeshKit.at(Vector3(0, 0.18, 0)), 28, 0.7)
	k.cyl(0.255, 0.02, "water", tub * MeshKit.at(Vector3(0, 0.19, 0)), 24, 0.002)
	k.tube(MeshKit.smooth_path([Vector3(0.47, 0.34, 0.52), Vector3(0.49, 0.26, 0.55), Vector3(0.50, 0.19, 0.56)]), 0.032, "water", 0.8, 8, false, 0.5)


static func _sprinkler(k: MeshKit) -> void:
	k.plinth(Vector2(1.15, 0.95))
	# Tripod and riser.
	for i in 3:
		var a := TAU * i / 3 + 0.5
		k.rod(Vector3(0, 0.50, 0), Vector3(cos(a) * 0.42, 0.02, sin(a) * 0.42), 0.032, "steel", 0.8)
		k.ball(Vector3(0.055, 0.04, 0.055), "rubber", MeshKit.at(Vector3(cos(a) * 0.43, 0.025, sin(a) * 0.43)))
	k.cyl(0.055, 0.74, "brass", MeshKit.at(Vector3(0, 0.49, 0)), 16)
	k.lathe([Vector2(0, -0.06), Vector2(0.09, -0.06), Vector2(0.11, 0), Vector2(0.09, 0.06), Vector2(0, 0.06)], "copper", MeshKit.at(Vector3(0, 0.50, 0)), 8)
	# Kitchen timer on the feed: wind it, it ticks down, it stops.
	var t := MeshKit.at(Vector3(0.10, 0.27, 0.20), Vector3(68, 25, 0))
	k.lathe([Vector2(0, -0.09), Vector2(0.17, -0.09), Vector2(0.20, -0.03), Vector2(0.20, 0.03), Vector2(0.18, 0.05), Vector2(0, 0.05)], "red", t, 30, 0.012)
	k.cyl(0.155, 0.012, "cream", t * MeshKit.at(Vector3(0, 0.055, 0)), 28, 0.003)
	for i in 12:
		var a := TAU * i / 12
		k.box(Vector3(0.010, 0.006, 0.034), "black", t * Transform3D(Basis(Vector3.UP, a), Basis(Vector3.UP, a) * Vector3(0, 0.064, 0.128)), 0.001, 0.0)
	k.cyl(0.055, 0.06, "red", t * MeshKit.at(Vector3(0, 0.08, 0)), 16)
	k.box(Vector3(0.026, 0.03, 0.13), "brass", t * MeshKit.at(Vector3(0, 0.115, 0), Vector3(0, 38, 0)), 0.008, 0.8)
	# Impact head with its spring arm.
	var h := k.group(Vector3(0, 0.88, 0), Vector3(0, -18, 0), "Head")
	h.lathe([Vector2(0, 0), Vector2(0.085, 0), Vector2(0.085, 0.05), Vector2(0.06, 0.07), Vector2(0.06, 0.20), Vector2(0, 0.20)], "brass", Transform3D.IDENTITY, 18)
	h.tube(MeshKit.smooth_path([Vector3(0, 0.11, 0), Vector3(0.16, 0.17, 0), Vector3(0.34, 0.27, 0)]), 0.055, "brass", 0.62, 14)
	h.cyl(0.046, 0.06, "red", Transform3D(MeshKit.between(Vector3.ZERO, Vector3(0.18, 0.10, 0)).basis, Vector3(0.34, 0.27, 0)), 14)
	h.prism(PackedVector2Array([Vector2(-0.30, 0.28), Vector2(-0.20, 0.25), Vector2(0.22, 0.34), Vector2(0.40, 0.33), Vector2(0.42, 0.37), Vector2(0.22, 0.395), Vector2(-0.20, 0.31), Vector2(-0.32, 0.35)]), 0.05, 0.008, "copper")
	h.cyl(0.02, 0.24, "steel", MeshKit.at(Vector3(0, 0.28, 0)), 10)
	var sp := PackedVector3Array()
	for i in 41:
		sp.append(Vector3(cos(i * 0.78) * 0.045, 0.195 + i * 0.0022, sin(i * 0.78) * 0.045))
	h.tube(sp, 0.009, "steel", 1.0, 6, false, 0.5)
	# The jet, breaking into drops.
	var d := Basis(Vector3.UP, deg_to_rad(-18))
	var jet := PackedVector3Array()
	for i in 10:
		var s := i / 9.0 * 0.50
		jet.append(Vector3(0, 0.88, 0) + d * Vector3(0.37 + s, 0.285 + s * 0.62 - s * s * 0.75, 0))
	k.tube(jet, 0.030, "water", 0.45, 8, false, 0.7)
	for i in 11:
		var s := 0.54 + i * 0.045
		var p := Vector3(0, 0.88, 0) + d * Vector3(0.37 + s, 0.285 + s * 0.62 - s * s * 0.95 + k.rng.randf_range(-0.07, 0.06), k.rng.randf_range(-0.06, 0.06))
		if p.y > 0.1:
			k.drop(p, k.rng.randf_range(0.020, 0.036), d * Vector3(-0.5, 0.8 - i * 0.2, 0))
	# Hose coiled on the ground.
	var hose := PackedVector3Array()
	for i in 61:
		var a := i * 0.30
		hose.append(Vector3(-0.50 + cos(a) * (0.27 - i * 0.0006), 0.045 + i * 0.0024, 0.28 + sin(a) * (0.24 - i * 0.0006)))
	k.tube(hose, 0.040, "hose", 1.0, 10)
	k.tube(MeshKit.smooth_path([Vector3(-0.23, 0.045, 0.28), Vector3(-0.14, 0.04, 0.10), Vector3(-0.04, 0.06, 0.02), Vector3(0, 0.14, 0)]), 0.040, "hose")
	for p in [Vector3(0.62, 0, 0.42), Vector3(0.80, 0, 0.06), Vector3(0.42, 0, 0.62)]:
		k.lettuce(p, 0.17)


static func _tractor(k: MeshKit) -> void:
	k.plinth(Vector2(1.95, 1.35), 12)
	# Chassis, gearbox, axles.
	k.box(Vector3(1.75, 0.24, 0.30), "iron", MeshKit.at(Vector3(0.15, 0.56, 0)), 0.03)
	k.box(Vector3(0.55, 0.42, 0.46), "iron", MeshKit.at(Vector3(-0.62, 0.66, 0)), 0.04)
	k.rod(Vector3(-0.70, 0.64, -0.80), Vector3(-0.70, 0.64, 0.80), 0.07, "iron")
	k.rod(Vector3(0.92, 0.38, -0.62), Vector3(0.92, 0.38, 0.62), 0.05, "iron")
	k.box(Vector3(0.20, 0.26, 0.34), "iron", MeshKit.at(Vector3(0.92, 0.48, 0)), 0.02)
	# Bonnet, drawn side-on and extruded.
	k.prism(PackedVector2Array([Vector2(-0.16, 0.68), Vector2(1.06, 0.68), Vector2(1.15, 0.78), Vector2(1.11, 1.12), Vector2(1.00, 1.20), Vector2(-0.16, 1.28)]), 0.52, 0.045, "red")
	k.prism(PackedVector2Array([Vector2(-0.08, 0.94), Vector2(1.00, 0.91), Vector2(1.00, 0.97), Vector2(-0.08, 1.03)]), 0.545, 0.008, "cream", Transform3D.IDENTITY, PackedByteArray(), Vector3.ONE, 0.6)
	for i in 5:
		k.box(Vector3(0.05, 0.13, 0.55), "black", MeshKit.at(Vector3(0.12 + i * 0.11, 0.80, 0), Vector3(0, 0, -12)), 0.01, 0.4)
	k.box(Vector3(0.05, 0.34, 0.38), "black", MeshKit.at(Vector3(1.13, 0.94, 0), Vector3(0, 0, 6)), 0.02)
	for i in 5:
		k.box(Vector3(0.04, 0.025, 0.36), "steel", MeshKit.at(Vector3(1.155 - i * 0.006, 0.82 + i * 0.06, 0)), 0.006, 0.5)
	for s: float in [-1.0, 1.0]:
		var hl := MeshKit.at(Vector3(1.02, 1.02, 0.36 * s), Vector3(0, 0, -90))
		k.lathe([Vector2(0, -0.10), Vector2(0.06, -0.08), Vector2(0.105, 0.02), Vector2(0.115, 0.05), Vector2(0.09, 0.05), Vector2(0, 0.04)], "red", hl, 20, 0.008)
		k.ball(Vector3(0.088, 0.03, 0.088), "white_hot", hl * MeshKit.at(Vector3(0, 0.045, 0)), 0, 0, 0.5)
	# Exhaust stack.
	k.cyl(0.045, 0.62, "iron", MeshKit.at(Vector3(0.56, 1.50, 0.10)), 14)
	k.cyl(0.075, 0.26, "steel", MeshKit.at(Vector3(0.56, 1.46, 0.10)), 16)
	k.cyl(0.055, 0.02, "iron", MeshKit.at(Vector3(0.53, 1.84, 0.10), Vector3(0, 0, 32)), 14, 0.004)
	k.cyl(0.06, 0.05, "brass", MeshKit.at(Vector3(0.20, 1.27, 0)), 14)
	# Dash, steering wheel, seat.
	k.box(Vector3(0.10, 0.40, 0.46), "red", MeshKit.at(Vector3(-0.19, 1.14, 0), Vector3(0, 0, 8)), 0.03)
	k.rod(Vector3(-0.18, 1.20, 0), Vector3(-0.42, 1.46, 0), 0.024, "iron")
	var sw := Transform3D(MeshKit.between(Vector3(-0.18, 1.20, 0), Vector3(-0.42, 1.46, 0)).basis, Vector3(-0.43, 1.47, 0))
	k.ring(0.205, 0.024, "black", sw, 30)
	for i in 3:
		var a := TAU * i / 3
		k.rod(sw.origin, sw * Vector3(cos(a) * 0.2, 0, sin(a) * 0.2), 0.014, "steel", 1.0, 0.6)
	k.box(Vector3(0.62, 0.05, 0.62), "iron", MeshKit.at(Vector3(-0.42, 0.90, 0)), 0.01)
	k.tube(MeshKit.smooth_path([Vector3(-0.70, 0.86, 0), Vector3(-0.84, 0.98, 0), Vector3(-0.80, 1.10, 0)]), 0.03, "steel")
	k.box(Vector3(0.40, 0.09, 0.44), "yellow", MeshKit.at(Vector3(-0.80, 1.14, 0), Vector3(0, 0, -4)), 0.035)
	k.box(Vector3(0.09, 0.36, 0.44), "yellow", MeshKit.at(Vector3(-1.01, 1.31, 0), Vector3(0, 0, 12)), 0.035)
	_hat(k, MeshKit.at(Vector3(-0.62, 1.405, 0.64), Vector3(3, 30, -5)), 0.80)
	# Mudguards and wheels.
	for s: float in [-1.0, 1.0]:
		k.prism(_arc(0.70, 0.765, 18, 158, 14), 0.38, 0.018, "red", MeshKit.at(Vector3(-0.70, 0.64, 0.62 * s)))
		_wheel(k, Vector3(-0.70, 0.64, 0.64 * s), 0.64, 0.32, "yellow", 16)
		_wheel(k, Vector3(0.92, 0.36, 0.60 * s), 0.36, 0.22, "yellow", 12)
	# Single plough at the back and the furrow it has cut.
	k.beam(Vector3(-1.00, 0.52, 0), Vector3(-1.62, 0.44, 0), 0.08, 0.10, "blue")
	k.beam(Vector3(-1.42, 0.48, 0), Vector3(-1.36, 0.10, 0.02), 0.07, 0.08, "blue")
	k.prism(PackedVector2Array([Vector2(-0.24, 0.0), Vector2(0.22, -0.04), Vector2(0.14, 0.18), Vector2(-0.20, 0.30)]), 0.05, 0.012, "steel", MeshKit.at(Vector3(-1.44, 0.04, 0.10), Vector3(-18, 20, 0)))
	for i in 5:
		k.rock(0.085 + 0.02 * (i % 2), Vector3(-1.38 - (i % 3) * 0.12, 0.03, 0.30 + (i % 2) * 0.13), "soil_rich")


static func _seeder(k: MeshKit) -> void:
	k.plinth(Vector2(1.5, 0.85), 9)
	_wheel(k, Vector3(0.62, 0.33, 0), 0.33, 0.12, "red", 0, 8)
	for s: float in [-1.0, 1.0]:
		var z := 0.15 * s
		k.rod(Vector3(0.62, 0.33, z), Vector3(-0.16, 0.44, z), 0.026, "iron")
		k.tube(MeshKit.smooth_path([Vector3(0.34, 0.38, z), Vector3(-0.20, 0.72, z * 1.3), Vector3(-0.80, 1.06, z * 1.75), Vector3(-1.10, 1.14, z * 1.9)]), 0.032, "wood", 1.0, 12)
		k.rod(Vector3(-0.96, 1.11, z * 1.83), Vector3(-1.17, 1.155, z * 1.93), 0.044, "red")
	k.rod(Vector3(-0.50, 0.89, -0.23), Vector3(-0.50, 0.89, 0.23), 0.022, "steel")
	k.box(Vector3(0.34, 0.20, 0.26), "red", MeshKit.at(Vector3(0.02, 0.47, 0)), 0.03)
	# Gumball machine: globe full of seed, chrome collar, coin crank that drops one seed a click.
	k.lathe([Vector2(0, 0), Vector2(0.20, 0), Vector2(0.20, 0.06), Vector2(0.15, 0.09), Vector2(0.15, 0.13), Vector2(0, 0.13)], "steel", MeshKit.at(Vector3(0.02, 0.56, 0)), 28, 0.01)
	var gp := Vector3(0.02, 0.90, 0)
	for i in 46:
		var y := k.rng.randf_range(-0.20, 0.03)
		var r := sqrt(maxf(0.0, 0.23 * 0.23 - y * y)) * (1.0 if i % 3 > 0 else 0.6)
		var a := i * 2.4
		k.ball(Vector3.ONE * k.rng.randf_range(0.032, 0.044), ["seed", "pumpkin", "purple", "leaf", "tomato", "seed"][i % 6], MeshKit.at(gp + Vector3(cos(a) * r, y, sin(a) * r)), 0, 0, 0.55)
	k.ball(Vector3.ONE * 0.28, "glass", MeshKit.at(gp))
	k.lathe([Vector2(0, 0), Vector2(0.15, 0), Vector2(0.17, 0.03), Vector2(0.13, 0.08), Vector2(0.05, 0.10), Vector2(0.05, 0.14), Vector2(0, 0.15)], "red", MeshKit.at(gp + Vector3(0, 0.245, 0)), 26, 0.01)
	var cr := MeshKit.at(Vector3(0.02, 0.47, 0.135), Vector3(90, 0, 0))
	k.cyl(0.080, 0.03, "steel", cr, 20, 0.008)
	k.box(Vector3(0.15, 0.04, 0.035), "brass", cr * MeshKit.at(Vector3(0, 0.03, 0), Vector3(0, 35, 0)), 0.01)
	# Drop tube, opener and the chain that drags soil back over.
	k.rod(Vector3(0.0, 0.40, 0), Vector3(-0.06, 0.08, 0), 0.045, "copper", 0.8)
	k.prism(PackedVector2Array([Vector2(-0.07, 0.24), Vector2(0.06, 0.24), Vector2(0.12, 0.02), Vector2(0.02, -0.04)]), 0.05, 0.01, "steel", MeshKit.at(Vector3(-0.02, 0.02, 0)))
	for i in 7:
		k.ring(0.032, 0.010, "iron", MeshKit.at(Vector3(-0.20 - i * 0.055, 0.30 - i * 0.045 if i < 6 else 0.03, 0.02 * (i % 2)), Vector3(90 if i % 2 == 0 else 20, 0, 40)), 12, 0.6)
	# The row behind: covered, then up.
	for i in 7:
		k.rock(0.07, Vector3(-0.38 - i * 0.145, 0.005, k.rng.randf_range(-0.02, 0.02)), "soil_rich")
	for i in 3:
		k.sprout(Vector3(-0.78 - i * 0.24, 0.04, 0), 0.10 + i * 0.05)
	for i in 3:
		k.ball(Vector3(0.028, 0.022, 0.034), "seed", MeshKit.at(Vector3(-0.14 - i * 0.10, 0.03, 0.06 + i * 0.01)), 0, 0, 0.5)


static func _composter(k: MeshKit) -> void:
	k.plinth(Vector2(1.3, 1.15), 9)
	k = k.group(Vector3.ZERO, Vector3(0, -30, 0), "Turned")
	# A-frame.
	for z: float in [-0.56, 0.56]:
		k.beam(Vector3(-0.46, 0, z), Vector3(0.05, 0.98, z), 0.09, 0.07, "wood")
		k.beam(Vector3(0.46, 0, z), Vector3(-0.05, 0.98, z), 0.09, 0.07, "wood")
		k.beam(Vector3(-0.36, 0.24, z), Vector3(0.36, 0.24, z), 0.07, 0.05, "wood_dark")
	k.beam(Vector3(-0.33, 0.24, -0.60), Vector3(-0.33, 0.24, 0.60), 0.06, 0.06, "wood_dark")
	# The dug-up barrel, turning on a pipe.
	var b := k.group(Vector3(0, 0.84, 0), Vector3.ZERO, "Barrel")
	var lay := MeshKit.at(Vector3.ZERO, Vector3(90, 0, 0))
	var hl := 0.46
	b.lathe([Vector2(0, -hl), Vector2(0.34, -hl), Vector2(0.34, -hl - 0.03), Vector2(0.385, -hl - 0.03), Vector2(0.39, -hl + 0.03), Vector2(0.375, -0.20), Vector2(0.405, -0.17), Vector2(0.405, -0.13), Vector2(0.375, -0.10), Vector2(0.375, 0.10), Vector2(0.405, 0.13), Vector2(0.405, 0.17), Vector2(0.375, 0.20), Vector2(0.39, hl - 0.03), Vector2(0.385, hl + 0.03), Vector2(0.34, hl + 0.03), Vector2(0.34, hl), Vector2(0, hl)], "blue", lay, 36, 0.012)
	b.cyl(0.05, 0.05, "brass", MeshKit.at(Vector3(0.17, 0.12, hl + 0.01), Vector3(90, 0, 0)), 12, 0.008)
	b.cyl(0.10, 0.03, "iron", MeshKit.at(Vector3(0, 0, hl + 0.015), Vector3(90, 0, 0)), 18, 0.008)
	# Hatch, open, with compost heaped inside.
	var hx := Transform3D(Basis(Vector3.BACK, deg_to_rad(8)), Vector3.ZERO)
	b.box(Vector3(0.10, 0.36, 0.44), "black", hx * MeshKit.at(Vector3(0.345, 0, 0)), 0.01, 1.0)
	b.box(Vector3(0.05, 0.05, 0.50), "iron", hx * MeshKit.at(Vector3(0.385, 0.20, 0)), 0.01, 0.8)
	b.box(Vector3(0.05, 0.05, 0.50), "iron", hx * MeshKit.at(Vector3(0.385, -0.20, 0)), 0.01, 0.8)
	b.box(Vector3(0.05, 0.42, 0.05), "iron", hx * MeshKit.at(Vector3(0.385, 0, 0.24)), 0.01, 0.8)
	b.box(Vector3(0.05, 0.42, 0.05), "iron", hx * MeshKit.at(Vector3(0.385, 0, -0.24)), 0.01, 0.8)
	b.prism(_arc(0.385, 0.41, -22, 22, 6), 0.46, 0.008, "blue", Transform3D(Basis(Vector3.BACK, deg_to_rad(78)), Vector3(0.09, 0.29, 0)))
	for i in 20:
		b.rock(k.rng.randf_range(0.055, 0.085), hx * Vector3(0.375 + k.rng.randf_range(0, 0.03), -0.15 + 0.048 * (i / 5) + k.rng.randf_range(-0.02, 0.02), -0.17 + 0.085 * (i % 5)), "soil_rich")
	for i in 5:
		b.blade(hx * Vector3(0.43, -0.10 + 0.045 * i, -0.16 + 0.08 * ((i * 2) % 5)), hx.basis * Vector3(0.5, 0.5, k.rng.randf_range(-1, 1)), 0.12, 0.032, 0.05, ["leaf", "orange", "yellow", "leaf", "purple"][i])
	# Crank: nothing turns unless you do.
	k.rod(Vector3(0, 0.84, -0.72), Vector3(0, 0.84, 0.76), 0.032, "steel")
	var c := k.group(Vector3(0, 0.84, 0.76), Vector3(0, 0, 62), "Crank")
	c.box(Vector3(0.46, 0.08, 0.045), "steel", MeshKit.at(Vector3(0.19, 0, 0)), 0.012)
	c.rod(Vector3(0.39, 0, 0), Vector3(0.39, 0, 0.24), 0.046, "red")
	# Finished compost spilling into a heap, with a fork.
	for i in 22:
		var a := k.rng.randf() * TAU
		var r := k.rng.randf() * 0.26
		k.rock(k.rng.randf_range(0.06, 0.10), Vector3(0.66 + cos(a) * r, 0.02 + (0.26 - r) * 0.55, 0.10 + sin(a) * r), "soil_rich")
	k.sprout(Vector3(0.68, 0.18, 0.12), 0.20)
	k.blade(Vector3(0.52, 0.12, 0.28), Vector3(0.6, 0.3, 0.6), 0.17, 0.045, 0.06, "orange")
	k.blade(Vector3(0.82, 0.10, -0.02), Vector3(0.7, 0.4, -0.2), 0.16, 0.040, 0.06, "yellow")
	k.blade(Vector3(0.60, 0.16, -0.06), Vector3(-0.3, 0.5, 0.5), 0.14, 0.035, 0.05, "pumpkin")
	k.rod(Vector3(0.92, 0.22, 0.30), Vector3(1.10, 1.08, 0.46), 0.026, "wood")
	k.rod(Vector3(1.05, 1.09, 0.38), Vector3(1.15, 1.07, 0.54), 0.030, "wood")
	for s in 4:
		var o := Vector3(-0.06 + s * 0.04, 0, -0.075 + s * 0.05)
		k.tube(MeshKit.smooth_path([Vector3(0.92, 0.24, 0.30), Vector3(0.91, 0.19, 0.30) + o, Vector3(0.86, 0.02, 0.26) + o]), 0.014, "steel", 0.7, 8, false, 0.7)


static func _barrow(k: MeshKit) -> void:
	k.plinth(Vector2(1.55, 0.95), 9)
	_wheel(k, Vector3(0.82, 0.32, 0), 0.32, 0.10, "steel", 0, 10)
	for s: float in [-1.0, 1.0]:
		k.beam(Vector3(0.86, 0.32, 0.10 * s), Vector3(-1.22, 0.66, 0.30 * s), 0.065, 0.055, "wood")
		k.rod(Vector3(-1.00, 0.625, 0.279 * s), Vector3(-1.25, 0.665, 0.303 * s), 0.046, "red")
		k.beam(Vector3(-0.42, 0.54, 0.25 * s), Vector3(-0.56, 0.0, 0.30 * s), 0.06, 0.05, "wood_dark")
	k.beam(Vector3(-0.50, 0.24, -0.29), Vector3(-0.50, 0.24, 0.29), 0.05, 0.04, "wood_dark")
	# Shopping trolley basket in wire, red child-seat flap and all.
	var lo := [Vector3(-0.44, 0.60, 0.24), Vector3(0.46, 0.50, 0.20), Vector3(0.46, 0.50, -0.20), Vector3(-0.44, 0.60, -0.24)]
	var hi := [Vector3(-0.62, 1.08, 0.36), Vector3(0.68, 0.96, 0.29), Vector3(0.68, 0.96, -0.29), Vector3(-0.62, 1.08, -0.36)]
	for i in 4:
		var j := (i + 1) % 4
		k.rod(hi[i], hi[j], 0.026, "steel")
		k.rod(lo[i], lo[j], 0.020, "steel", 1.0, 0.8)
		k.rod(lo[i], hi[i], 0.020, "steel", 1.0, 0.8)
		var n: int = 11 if i % 2 == 0 else 6
		for w in range(1, n):
			var t := float(w) / n
			k.rod(lo[i].lerp(lo[j], t), hi[i].lerp(hi[j], t), 0.009, "steel", 1.0, 0.25)
		for v: float in [0.33, 0.66]:
			k.rod(lo[i].lerp(hi[i], v), lo[j].lerp(hi[j], v), 0.011, "steel", 1.0, 0.25)
	for w in range(1, 7):
		var t := w / 7.0
		k.rod(lo[0].lerp(lo[1], t), lo[3].lerp(lo[2], t), 0.010, "steel", 1.0, 0.25)
	k.rod(Vector3(-0.70, 1.12, -0.34), Vector3(-0.70, 1.12, 0.34), 0.038, "red")
	for s: float in [-1.0, 1.0]:
		k.rod(Vector3(-0.62, 1.08, 0.33 * s), Vector3(-0.70, 1.12, 0.33 * s), 0.024, "red")
	# The harvest.
	k = k.group(Vector3(0, 0.07, 0), Vector3.ZERO, "Load")
	k.box(Vector3(0.86, 0.06, 0.38), "wood_dark", MeshKit.at(Vector3(0.0, 0.64, 0), Vector3(0, 0, -6)), 0.01, 0.6)
	k.ball(Vector3(0.25, 0.19, 0.25), "pumpkin", MeshKit.at(Vector3(-0.30, 0.94, 0.02), Vector3(8, 0, 6)), 9, 0.16)
	k.tube(MeshKit.smooth_path([Vector3(-0.29, 1.10, 0.02), Vector3(-0.27, 1.19, 0.03), Vector3(-0.20, 1.23, 0.05)]), 0.03, "leaf_dark", 0.7)
	k.lettuce(Vector3(0.16, 0.88, 0.13), 0.24, "leaf_dark", "cabbage")
	k.ball(Vector3(0.12, 0.11, 0.12), "cabbage", MeshKit.at(Vector3(0.16, 0.99, 0.13)), 5, 0.1, 0.8)
	k.ball(Vector3.ONE * 0.11, "tomato", MeshKit.at(Vector3(0.02, 0.88, -0.17)), 5, 0.1)
	k.ball(Vector3.ONE * 0.10, "tomato", MeshKit.at(Vector3(0.24, 0.90, -0.15)), 5, 0.1)
	k.ball(Vector3(0.10, 0.13, 0.10), "purple", MeshKit.at(Vector3(0.44, 0.84, -0.06), Vector3(0, 0, 25)))
	for i in 4:
		var a := Vector3(0.40 + i * 0.05, 0.86, 0.17 - i * 0.07)
		var d := Vector3(0.28, 0.13 + 0.03 * (i % 2), 0.05 - i * 0.03)
		k.rod(a - d * 0.3, a + d * 0.8, 0.020, "orange", 2.4, 0.9)
		for f in 3:
			k.blade(a + d * 0.8, d.normalized() + Vector3(0, 0.25 * f, 0.5 - f * 0.45), 0.22, 0.028, 0.06, "leaf")


static func _fridge_frame(k: MeshKit) -> void:
	k.plinth(Vector2(1.45, 1.1), 10)
	# Box with a raked lid line: tall at the back, low at the front.
	var side := PackedVector2Array([Vector2(-0.56, 0), Vector2(0.56, 0), Vector2(0.56, 0.30), Vector2(-0.56, 0.58)])
	for s: float in [-1.0, 1.0]:
		k.prism(side, 0.07, 0.015, "wood_teal", Transform3D(Basis(Vector3.UP, -PI * 0.5), Vector3(0.92 * s, 0, 0)), PackedByteArray(), Vector3(0.25, 1, 1))
	for i in 2:
		k.box(Vector3(1.80, 0.145, 0.07), "wood_teal", MeshKit.at(Vector3(0, 0.075 + i * 0.15, 0.56)), 0.015, 1.0, 0.003)
	for i in 4:
		k.box(Vector3(1.80, 0.14, 0.07), "wood_teal", MeshKit.at(Vector3(0, 0.075 + i * 0.145, -0.56)), 0.015)
	for s: float in [-1.0, 1.0]:
		k.box(Vector3(0.09, 0.34, 0.10), "wood_dark", MeshKit.at(Vector3(0.90 * s, 0.17, 0.56)), 0.015)
	k.box(Vector3(1.74, 0.12, 1.04), "soil_rich", MeshKit.at(Vector3(0, 0.07, 0)), 0.01, 0.5)
	for x in 4:
		for z in 3:
			var p := Vector3(-0.63 + x * 0.42, 0.13, -0.33 + z * 0.33)
			if (x + z) % 3 == 0:
				k.sprout(p, 0.22, 2)
			elif (x + z) % 3 == 1:
				k.lettuce(p, 0.18)
			else:
				k.lettuce(p, 0.18, "purple", "purple")
	# The fridge door itself, hinged at the back and propped open by hand.
	var lid := k.group(Vector3(0, 0.60, -0.58), Vector3(-66, 0, 0), "Lid")
	var w := 0.96
	var d := 1.20
	for s: float in [-1.0, 1.0]:
		lid.box(Vector3(0.11, 0.09, d), "cream", MeshKit.at(Vector3((w - 0.055) * s, 0, d * 0.5)), 0.03)
		lid.box(Vector3(w * 2.0 - 0.18, 0.09, 0.11), "cream", MeshKit.at(Vector3(0, 0, d * 0.5 + (d * 0.5 - 0.055) * s)), 0.03)
		lid.box(Vector3(0.14, 0.05, 0.12), "iron", MeshKit.at(Vector3(0.68 * s, -0.01, 0.0)), 0.01)
	lid.box(Vector3(w * 2.0 - 0.24, 0.025, d - 0.20), "pane", MeshKit.at(Vector3(0, 0.0, d * 0.5)), 0.004)
	lid.box(Vector3(0.07, 0.055, 0.50), "steel", MeshKit.at(Vector3(0.905, -0.12, 0.66)), 0.018)
	for z: float in [0.46, 0.86]:
		lid.cyl(0.024, 0.08, "steel", MeshKit.at(Vector3(0.905, -0.07, z)), 10, 0.004)
	# Price tags still on the shelf rail.
	for i in 5:
		lid.box(Vector3(0.17, 0.012, 0.085), ["yellow", "red", "yellow", "yellow", "red"][i], MeshKit.at(Vector3(-0.68 + i * 0.30, -0.052, d - 0.055), Vector3(0, [0, 3, -2, 9, 0][i], 0)), 0.002, 0.7)
	for z: float in [0.42, 0.76]:
		lid.rod(Vector3(-0.84, -0.03, z), Vector3(0.84, -0.03, z), 0.014, "steel", 1.0, 0.6)
	var tip := lid.root.transform * Vector3(0.76, -0.05, 0.84)
	k.beam(Vector3(0.84, 0.36, 0.36), tip, 0.05, 0.045, "wood")
	# Trowel left in the soil.
	k.rod(Vector3(-0.50, 0.10, 0.78), Vector3(-0.62, 0.34, 0.84), 0.03, "red")
	k.prism(PackedVector2Array([Vector2(-0.055, 0.14), Vector2(0.055, 0.14), Vector2(0.05, -0.02), Vector2(0, -0.10), Vector2(-0.05, -0.02)]), 0.02, 0.005, "steel", Transform3D(MeshKit.between(Vector3(-0.50, 0.10, 0.78), Vector3(-0.62, 0.34, 0.84)).basis, Vector3(-0.465, 0.03, 0.765)))


static func _signal_lamp(k: MeshKit) -> void:
	k.plinth(Vector2(0.95, 0.85))
	k.beam(Vector3(0, -0.02, 0), Vector3(0, 2.05, 0), 0.14, 0.14, "wood", 0.02, 0.008)
	k.beam(Vector3(-0.02, 1.96, 0), Vector3(0.72, 1.96, 0), 0.10, 0.10, "wood")
	k.beam(Vector3(0.03, 1.48, 0), Vector3(0.44, 1.92, 0), 0.07, 0.07, "wood_dark")
	k.lathe([Vector2(0, 0), Vector2(0.13, 0), Vector2(0.13, 0.03), Vector2(0.02, 0.14), Vector2(0, 0.14)], "iron", MeshKit.at(Vector3(0, 2.04, 0)), 4, 0.01)
	for i in 6:
		var a := TAU * i / 6
		k.rock(0.11, Vector3(cos(a) * 0.17, 0.03, sin(a) * 0.17))
	# Hanging traffic light: the amber still works, rewired to a bicycle battery.
	k.ring(0.055, 0.014, "iron", MeshKit.at(Vector3(0.58, 1.86, 0), Vector3(90, 0, 0)), 16, 0.8)
	var h := k.group(Vector3(0.58, 1.36, 0), Vector3(-16, 26, 2), "Head")
	h.box(Vector3(0.34, 0.86, 0.26), "yellow", Transform3D.IDENTITY, 0.045)
	h.cyl(0.05, 0.08, "iron", MeshKit.at(Vector3(0, 0.46, 0)), 12)
	h.box(Vector3(0.28, 0.79, 0.03), "black", MeshKit.at(Vector3(0, 0, 0.135)), 0.02, 0.7)
	for i in 3:
		var y := 0.255 - i * 0.255
		var lens: String = ["lens_red", "amber_on", "lens_green"][i]
		h.lathe([Vector2(0.095, 0), Vector2(0.118, 0), Vector2(0.118, 0.04), Vector2(0.095, 0.04), Vector2(0.095, 0)], "iron", MeshKit.at(Vector3(0, y, 0.15), Vector3(90, 0, 0)), 24, 0.006)
		h.ball(Vector3(0.096, 0.045, 0.096), lens, MeshKit.at(Vector3(0, y, 0.155), Vector3(90, 0, 0)), 0, 0, 0.5)
		h.prism(_arc(0.118, 0.140, 25, 155, 12), 0.09, 0.006, "yellow", MeshKit.at(Vector3(0, y, 0.205), Vector3(4, 0, 0)))
	var glow := OmniLight3D.new()
	glow.name = "Glow"
	glow.position = Vector3(0, -0.30, 0.50)
	glow.light_color = Color("ffab3d")
	glow.light_energy = 2.2
	glow.light_cull_mask = 1
	glow.omni_range = 2.8
	glow.omni_attenuation = 1.1
	h.root.add_child(glow)
	var halo := MeshInstance3D.new()
	halo.name = "Halo"
	var quad := QuadMesh.new()
	quad.size = Vector2.ONE * 1.5
	quad.material = ShaderMaterial.new()
	(quad.material as ShaderMaterial).shader = preload("res://shaders/halo.gdshader")
	(quad.material as ShaderMaterial).set_shader_parameter("strength", 1.9)
	halo.mesh = quad
	halo.position = Vector3(0, 0, -0.16)
	halo.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var spill := OmniLight3D.new()
	spill.name = "Spill"
	spill.position = Vector3(-0.35, 0.25, 0.75)
	spill.light_color = Color("ffc06a")
	spill.light_energy = 1.1
	spill.omni_range = 1.6
	spill.light_cull_mask = 2
	h.root.add_child(spill)
	# The housing is on its own layer: the full-strength lamp would bleach it, so it gets a soft spill.
	for mi: MeshInstance3D in h.root.find_children("*", "MeshInstance3D", true, false):
		mi.layers = 2
	h.root.add_child(halo)
	# Knife switch at hand height, wire, battery box.
	k.box(Vector3(0.22, 0.34, 0.07), "wood_dark", MeshKit.at(Vector3(0.02, 1.06, 0.10)), 0.015)
	for y: float in [0.96, 1.15]:
		k.box(Vector3(0.09, 0.04, 0.05), "brass", MeshKit.at(Vector3(0.02, y, 0.155)), 0.008, 0.8)
	k.box(Vector3(0.035, 0.24, 0.02), "copper", MeshKit.at(Vector3(0.02, 1.08, 0.195), Vector3(14, 0, 0)), 0.005, 0.8)
	k.rod(Vector3(0.02, 1.18, 0.22), Vector3(0.02, 1.28, 0.25), 0.030, "red")
	k.tube(MeshKit.smooth_path([Vector3(0.02, 1.22, 0.09), Vector3(0.10, 1.50, 0.09), Vector3(0.20, 1.80, 0.08), Vector3(0.42, 1.84, 0.07), Vector3(0.56, 1.82, 0.04)]), 0.014, "black", 1.0, 8, false, 0.7)
	k.tube(MeshKit.smooth_path([Vector3(0.02, 0.90, 0.10), Vector3(-0.04, 0.60, 0.13), Vector3(-0.14, 0.38, 0.22), Vector3(-0.30, 0.34, 0.30)]), 0.014, "black", 1.0, 8, false, 0.7)
	k.box(Vector3(0.36, 0.26, 0.24), "teal", MeshKit.at(Vector3(-0.36, 0.14, 0.30), Vector3(0, 12, 0)), 0.03)
	k.box(Vector3(0.38, 0.05, 0.26), "steel", MeshKit.at(Vector3(-0.36, 0.28, 0.30), Vector3(0, 12, 0)), 0.012)
	k.cyl(0.03, 0.06, "red", MeshKit.at(Vector3(-0.26, 0.33, 0.28)), 10, 0.006)
	k.cyl(0.03, 0.06, "black", MeshKit.at(Vector3(-0.45, 0.33, 0.32)), 10, 0.006)
	# Night visitors.
	for m: Array in [[1.00, 1.62, 0.30, 20], [0.36, 1.06, 0.40, -30], [0.98, 1.10, 0.24, 65]]:
		var g := k.group(Vector3(m[0], m[1], m[2]), Vector3(20, m[3], 15), "Moth")
		g.ball(Vector3(0.010, 0.010, 0.030), "seed", Transform3D.IDENTITY, 0, 0, 0.5)
		for s: float in [-1.0, 1.0]:
			g.blade(Vector3.ZERO, Vector3(s, 0.55, 0.15), 0.075, 0.030, 0.0, "cream", 0.6)
	k.lettuce(Vector3(0.46, 0, 0.42), 0.18)
	k.sprout(Vector3(0.16, 0, 0.58), 0.18)
