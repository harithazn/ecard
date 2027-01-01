class_name Folk
extends RefCounted
## Robots and villagers. Figures face +Z inside a group turned a little towards the camera.

const FACE := 20.0


## On a display stand figures turn towards the viewer. In the game they face straight ahead.
static func face_angle(k: MeshKit) -> float:
	return 0.0 if k.bare else FACE


static func _anvil(an: MeshKit) -> void:
	an.cyl(0.19, 0.34, "wood_dark", MeshKit.at(Vector3(0, 0.17, 0)), 18, 0.02)
	an.box(Vector3(0.20, 0.08, 0.16), "iron", MeshKit.at(Vector3(0, 0.38, 0)), 0.015)
	an.prism(PackedVector2Array([Vector2(-0.16, 0.42), Vector2(0.14, 0.42), Vector2(0.30, 0.50), Vector2(0.28, 0.54), Vector2(-0.18, 0.54)]), 0.15, 0.015, "iron")
	an.box(Vector3(0.20, 0.025, 0.05), "amber_on", MeshKit.at(Vector3(-0.02, 0.556, 0.0), Vector3(0, 18, 0)), 0.006, 0.6)


static func build(id: String, k: MeshKit) -> void:
	match id:
		"robot_asleep":
			k.plinth(Vector2(1.15, 1.15), 9)
			_ground_dressing_asleep(k)
			old_robot(k.group(Vector3(0, 0, -0.10), Vector3(0, FACE, 0), "Robot"), false)
		"robot_awake":
			k.plinth(Vector2(0.95, 0.85), 8)
			old_robot(k.group(Vector3.ZERO, Vector3(0, face_angle(k), 0), "Robot"), true)
		"shopkeeper_bot":
			k.slab(1.9, 1.5)
			shopkeeper(k.group(Vector3(0, 0, -0.10), Vector3(0, 12, 0), "Robot"), true)
		"tidy_bot": _tidy_bot(k)
		"delivery_drone": _delivery_drone(k)
		"newcomer": _newcomer(k)
		"baker": _baker(k)
		"carpenter": _carpenter(k)
		"smith": _smith(k)
		"gardener": _gardener(k)
		"cook": _cook(k)
		"fisher": _fisher(k)
		"librarian": _librarian(k)
		"shopkeeper": _shopkeeper_person(k)
		_: push_error("Unknown character: %s" % id)


## Two-segment arm or leg with a banded joint.
static func _limb(k: MeshKit, a: Vector3, b: Vector3, c: Vector3, r: float, id: String, joint: String) -> void:
	k.rod(a, b, r, id)
	k.rod(b, c, r, id, 0.9)
	k.ball(Vector3.ONE * r * 1.45, joint, MeshKit.at(b))


static func _claw(k: MeshKit, xf: Transform3D, s := 1.0) -> void:
	k.cyl(0.062 * s, 0.07 * s, "brass", xf, 14, 0.01)
	for i in 3:
		var a := TAU * i / 3 + 0.5
		var d := Vector3(cos(a), 0, sin(a))
		k.tube(MeshKit.smooth_path([xf * (d * 0.04 * s), xf * (d * 0.09 * s + Vector3(0, 0.08 * s, 0)), xf * (d * 0.045 * s + Vector3(0, 0.15 * s, 0))]), 0.020 * s, "iron", 0.7, 8, false, 0.8)


## The mentor. Also cast in granite and bronze for the monument.
static func old_robot(k: MeshKit, awake: bool) -> void:
	var b := k.group(Vector3.ZERO if awake else Vector3(0, -0.44, -0.16), Vector3.ZERO if awake else Vector3(-7, 0, 5), "Body")
	# Legs and boots.
	for s: float in [-1.0, 1.0]:
		if awake and k.rig:
			var lg := k.group(Vector3(0.16 * s, 0.56, 0), Vector3.ZERO, "LegL" if s > 0 else "LegR")
			_limb(lg, Vector3.ZERO, Vector3(0.02 * s, -0.22, 0.03), Vector3(0.02 * s, -0.44, 0), 0.062, "rubber", "steel")
			lg.box(Vector3(0.22, 0.13, 0.34), "red", MeshKit.at(Vector3(0.03 * s, -0.495, 0.05), Vector3(0, 8 * s, 0)), 0.035)
			lg.box(Vector3(0.23, 0.05, 0.12), "iron", MeshKit.at(Vector3(0.04 * s, -0.515, 0.19), Vector3(0, 8 * s, 0)), 0.015, 0.8)
		elif awake:
			_limb(k, Vector3(0.15 * s, 0.56, 0), Vector3(0.18 * s, 0.34, 0.03), Vector3(0.18 * s, 0.12, 0), 0.062, "rubber", "steel")
			k.box(Vector3(0.22, 0.13, 0.34), "red", MeshKit.at(Vector3(0.19 * s, 0.065, 0.05), Vector3(0, 8 * s, 0)), 0.035)
			k.box(Vector3(0.23, 0.05, 0.12), "iron", MeshKit.at(Vector3(0.20 * s, 0.045, 0.19), Vector3(0, 8 * s, 0)), 0.015, 0.8)
		else:
			_limb(k, Vector3(0.17 * s, 0.13, 0.05), Vector3(0.22 * s, 0.22, 0.34), Vector3(0.27 * s, 0.10, 0.62), 0.062, "rubber", "steel")
			k.box(Vector3(0.22, 0.34, 0.13), "red", MeshKit.at(Vector3(0.28 * s, 0.17, 0.70), Vector3(-12, 14 * s, 0)), 0.035)
	# Enamel body, like a kitchen appliance that was built to last.
	b.lathe([Vector2(0, 0.50), Vector2(0.27, 0.50), Vector2(0.37, 0.57), Vector2(0.385, 0.74), Vector2(0.36, 0.94), Vector2(0.28, 1.12), Vector2(0.16, 1.20), Vector2(0, 1.20)], "enamel", Transform3D.IDENTITY, 36, 0.014, 1.2, Vector2(1, 0.86))
	b.lathe([Vector2(0.375, 0.585), Vector2(0.398, 0.60), Vector2(0.402, 0.65), Vector2(0.385, 0.665)], "brass", Transform3D.IDENTITY, 36, 0.006, 1.0, Vector2(1, 0.86))
	for i in 9:
		var a := deg_to_rad(-10 + i * 25)
		b.ball(Vector3.ONE * 0.016, "iron", MeshKit.at(Vector3(cos(a) * 0.405, 0.625, sin(a) * 0.348)), 0, 0, 0.4)
	# Pressure dial, service plate, and the drawer where he keeps a seedling.
	var dial := MeshKit.at(Vector3(0.15, 0.98, 0.262), Vector3(72, 24, 0))
	b.cyl(0.082, 0.04, "brass", dial, 22, 0.008)
	b.cyl(0.064, 0.012, "cream", dial * MeshKit.at(Vector3(0, 0.022, 0)), 20, 0.002)
	b.box(Vector3(0.012, 0.01, 0.06), "red", dial * MeshKit.at(Vector3(0.014, 0.032, -0.014), Vector3(0, -40, 0)), 0.002, 0.0)
	b.box(Vector3(0.17, 0.13, 0.03), "copper", MeshKit.at(Vector3(-0.19, 0.95, 0.262), Vector3(-16, -32, 4)), 0.01, 0.8)
	b.box(Vector3(0.33, 0.20, 0.05), "iron", MeshKit.at(Vector3(0, 0.77, 0.315)), 0.015)
	if awake:
		b.box(Vector3(0.28, 0.15, 0.22), "wood", MeshKit.at(Vector3(0, 0.765, 0.41)), 0.014)
		b.box(Vector3(0.23, 0.02, 0.17), "soil_rich", MeshKit.at(Vector3(0, 0.838, 0.41)), 0.004, 0.5)
		b.ball(Vector3.ONE * 0.022, "brass", MeshKit.at(Vector3(0, 0.765, 0.53)), 0, 0, 0.7)
		b.sprout(Vector3(0, 0.84, 0.42), 0.17)
	else:
		b.box(Vector3(0.28, 0.15, 0.04), "wood", MeshKit.at(Vector3(0, 0.77, 0.345)), 0.014)
		b.ball(Vector3.ONE * 0.022, "brass", MeshKit.at(Vector3(0, 0.77, 0.375)), 0, 0, 0.7)
	# Scarf someone knitted him a very long time ago.
	b.ring(0.165, 0.062, "cloth_red", MeshKit.at(Vector3(0, 1.20, 0.01), Vector3(6, 0, 0)), 26)
	b.leaf(MeshKit.smooth_path([Vector3(-0.10, 1.20, 0.19), Vector3(-0.15, 1.08, 0.30), Vector3(-0.17, 0.92, 0.35), Vector3(-0.16, 0.74, 0.40)]), 0.065, "cloth_red", 0.7, Vector3(0, 0.3, 1), 1.0)
	b.rod(Vector3(0, 1.18, 0), Vector3(0, 1.33, 0), 0.07, "rubber")

	var h := b.group(Vector3(0, 1.48, 0.02), Vector3.ZERO if awake else Vector3(26, -8, 10), "Head")
	# Head: an enamel capsule on its side with a dial at each ear.
	h.lathe([Vector2(0, -0.30), Vector2(0.13, -0.29), Vector2(0.205, -0.23), Vector2(0.225, -0.10), Vector2(0.225, 0.10), Vector2(0.205, 0.23), Vector2(0.13, 0.29), Vector2(0, 0.30)], "enamel", MeshKit.at(Vector3.ZERO, Vector3(0, 0, 90)), 32, 0.014, 1.2)
	for s: float in [-1.0, 1.0]:
		h.cyl(0.085, 0.06, "brass", MeshKit.at(Vector3(0.305 * s, 0, 0), Vector3(0, 0, 90)), 20, 0.012)
		# Two lenses that no longer match.
		var r := 0.108 if s < 0 else 0.086
		var eye := MeshKit.at(Vector3(0.115 * s, 0.035, 0.185), Vector3(90, 0, 0))
		h.lathe([Vector2(0, 0), Vector2(r, 0), Vector2(r, 0.07), Vector2(r * 0.78, 0.085), Vector2(r * 0.74, 0.055), Vector2(0, 0.055)], "brass" if s < 0 else "steel", eye, 24, 0.008)
		h.ball(Vector3(r * 0.74, 0.024, r * 0.74), "amber_on" if awake else "lens_off", eye * MeshKit.at(Vector3(0, 0.055, 0)), 0, 0, 0.5)
		# Bushy metal brows and a moustache that is really his speaker.
		h.prism(PackedVector2Array([Vector2(-0.10, -0.012), Vector2(0.085, -0.028), Vector2(0.11, 0.0), Vector2(0.05, 0.034), Vector2(-0.07, 0.032)]), 0.05, 0.008, "iron", MeshKit.at(Vector3(0.125 * s, 0.168 if awake else 0.145, 0.225), Vector3(0, 0, (-10 if awake else -24) * s)) * Transform3D(Basis.from_scale(Vector3(s, 1, 1)), Vector3.ZERO))
		h.leaf(MeshKit.smooth_path([Vector3(0.0, -0.078, 0.262), Vector3(0.09 * s, -0.082, 0.278), Vector3(0.18 * s, -0.125, 0.25), Vector3(0.235 * s, -0.20, 0.215)]), 0.055, "brass", 0.38, Vector3(0, 0.25, 1), 1.0)
		for i in 4:
			h.box(Vector3(0.008, 0.045, 0.012), "black", MeshKit.at(Vector3((0.045 + i * 0.034) * s, -0.090 - i * 0.008, 0.290 - i * 0.005), Vector3(0, 0, 14 * s)), 0.001, 0.0)
	h.ball(Vector3(0.036, 0.042, 0.04), "copper", MeshKit.at(Vector3(0, -0.030, 0.25)), 0, 0, 0.8)
	h.tube(MeshKit.smooth_path([Vector3(0.10, 0.21, 0), Vector3(0.12, 0.34, -0.01), Vector3(0.07, 0.43, 0), Vector3(0.13, 0.52, 0.01)]), 0.012, "steel", 0.8, 8, false, 0.8)
	h.ball(Vector3.ONE * 0.034, "red", MeshKit.at(Vector3(0.13, 0.54, 0.01)))

	for s: float in [-1.0, 1.0]:
		b.ball(Vector3.ONE * 0.095, "steel", MeshKit.at(Vector3(0.355 * s, 1.03, 0)))
	if awake:
		# Right hand on an old hoe, left hand open, mid-explanation.
		_limb(b, Vector3(-0.38, 1.02, 0), Vector3(-0.55, 0.80, 0.10), Vector3(-0.58, 0.98, 0.34), 0.046, "rubber", "steel")
		b.rod(Vector3(-0.60, 0.0, 0.40), Vector3(-0.56, 1.62, 0.36), 0.026, "wood")
		b.box(Vector3(0.05, 0.05, 0.10), "iron", MeshKit.at(Vector3(-0.56, 1.63, 0.38)), 0.01, 0.8)
		b.prism(PackedVector2Array([Vector2(-0.11, -0.10), Vector2(0.11, -0.10), Vector2(0.08, 0.05), Vector2(-0.08, 0.05)]), 0.025, 0.006, "steel", MeshKit.at(Vector3(-0.56, 1.57, 0.45), Vector3(-24, 0, 0)))
		b.ball(Vector3(0.062, 0.075, 0.062), "iron", MeshKit.at(Vector3(-0.578, 1.00, 0.37)))
		_limb(b, Vector3(0.38, 1.02, 0), Vector3(0.58, 0.86, 0.12), Vector3(0.62, 1.10, 0.34), 0.046, "rubber", "steel")
		_claw(b, MeshKit.at(Vector3(0.63, 1.14, 0.36), Vector3(25, 0, -12)))
	else:
		_limb(b, Vector3(-0.38, 1.00, 0), Vector3(-0.55, 0.78, 0.14), Vector3(-0.50, 0.56, 0.34), 0.046, "rubber", "steel")
		_claw(b, MeshKit.at(Vector3(-0.49, 0.53, 0.36), Vector3(150, 0, 0)))
		_limb(b, Vector3(0.38, 1.00, 0), Vector3(0.48, 0.78, 0.20), Vector3(0.24, 0.70, 0.46), 0.046, "rubber", "steel")
		_claw(b, MeshKit.at(Vector3(0.21, 0.69, 0.48), Vector3(0, 0, 110)))
		# Notebook, open on his lap.
		for s: float in [-1.0, 1.0]:
			k.box(Vector3(0.17, 0.03, 0.24), "leather", MeshKit.at(Vector3(0.02 + 0.085 * s, 0.315, 0.40), Vector3(14, 0, 10 * s)), 0.006)
			k.box(Vector3(0.15, 0.022, 0.21), "cloth_cream", MeshKit.at(Vector3(0.02 + 0.083 * s, 0.338, 0.402), Vector3(14, 0, 10 * s)), 0.004, 0.6)
			for i in 4:
				k.box(Vector3(0.10, 0.004, 0.010), "cloth_blue", MeshKit.at(Vector3(0.02 + 0.083 * s, 0.368 - i * 0.011, 0.335 + i * 0.042), Vector3(14, 0, 10 * s)), 0.001, 0.0)


static func _ground_dressing_asleep(k: MeshKit) -> void:
	# The crate he leans on, and the ivy that has found him.
	var g := k.group(Vector3.ZERO, Vector3(0, FACE, 0), "Crate")
	g.box(Vector3(1.05, 0.78, 0.40), "wood_dark", MeshKit.at(Vector3(0.05, 0.39, -0.62)), 0.02)
	for y: float in [0.10, 0.39, 0.68]:
		g.box(Vector3(1.09, 0.17, 0.44), "wood", MeshKit.at(Vector3(0.05, y, -0.62)), 0.018, 0.8, 0.003)
	var vine := MeshKit.smooth_path([Vector3(0.62, 0.02, 0.18), Vector3(0.50, 0.30, 0.02), Vector3(0.44, 0.62, 0.02), Vector3(0.30, 0.78, -0.10), Vector3(0.10, 0.84, -0.36), Vector3(-0.30, 0.84, -0.44), Vector3(-0.52, 0.55, -0.36), Vector3(-0.60, 0.18, -0.30)], 7)
	g.tube(vine, 0.016, "leaf_dark", 0.7, 8, false, 0.7)
	for i in range(1, vine.size(), 2):
		var a := i * 2.1
		g.blade(vine[i], Vector3(cos(a), 0.5, 0.5 + 0.5 * sin(a)), 0.12, 0.045, 0.05, "leaf" if i % 4 == 1 else "moss", 0.4, 0.6)
	k.sprout(Vector3(0.62, 0, 0.52), 0.24)
	k.flower(Vector3(-0.70, 0, 0.42), 0.26, "petal", 7, 0.055)
	k.flower(Vector3(-0.58, 0, 0.58), 0.19, "petal_pink", 7, 0.05)


## Strict, spotless, and not interested in questions.
static func shopkeeper(k: MeshKit, with_counter: bool) -> void:
	k.lathe([Vector2(0, 0.02), Vector2(0.27, 0.02), Vector2(0.29, 0.07), Vector2(0.20, 0.14), Vector2(0.09, 0.20), Vector2(0.075, 0.55), Vector2(0.13, 0.62), Vector2(0.22, 0.78), Vector2(0.245, 1.00), Vector2(0.20, 1.20), Vector2(0.10, 1.27), Vector2(0, 1.27)], "shell", Transform3D.IDENTITY, 32, 0.012, 1.1, Vector2(1, 0.85))
	k.lathe([Vector2(0.215, 0.76), Vector2(0.232, 0.78), Vector2(0.24, 0.84), Vector2(0.236, 0.85)], "blue", Transform3D.IDENTITY, 32, 0.004, 0.8, Vector2(1, 0.85))
	k.cyl(0.05, 0.10, "steel", MeshKit.at(Vector3(0, 1.30, 0)), 14)
	var h := k.group(Vector3(0, 1.48, 0.02), Vector3(6, 0, 0), "Head")
	h.box(Vector3(0.50, 0.32, 0.22), "shell", Transform3D.IDENTITY, 0.07, 1.1)
	h.box(Vector3(0.42, 0.24, 0.02), "black", MeshKit.at(Vector3(0, 0, 0.112)), 0.006, 0.7)
	for s: float in [-1.0, 1.0]:
		h.box(Vector3(0.10, 0.030, 0.012), "cyan_on", MeshKit.at(Vector3(0.10 * s, 0.022, 0.126)), 0.004, 0.0)
	h.box(Vector3(0.12, 0.014, 0.012), "cyan_on", MeshKit.at(Vector3(0, -0.062, 0.126)), 0.003, 0.0)
	h.box(Vector3(0.28, 0.05, 0.16), "blue", MeshKit.at(Vector3(0, 0.185, -0.01)), 0.015)
	# Bow tie: company uniform.
	for s: float in [-1.0, 1.0]:
		k.prism(PackedVector2Array([Vector2(0, -0.014), Vector2(0.085, -0.045), Vector2(0.085, 0.045), Vector2(0, 0.014)]), 0.03, 0.006, "red", MeshKit.at(Vector3(0, 1.17, 0.20), Vector3(-20, 0, 0)) * Transform3D(Basis.from_scale(Vector3(s, 1, 1)), Vector3.ZERO))
	var desk := 0.95 if with_counter else 0.80
	for s: float in [-1.0, 1.0]:
		k.ball(Vector3.ONE * 0.062, "steel", MeshKit.at(Vector3(0.245 * s, 1.08, 0)))
		_limb(k, Vector3(0.25 * s, 1.08, 0), Vector3(0.46 * s, 0.94, 0.12), Vector3(0.33 * s, desk + 0.10, 0.44), 0.032, "shell", "steel")
		k.ball(Vector3(0.055, 0.045, 0.07), "shell", MeshKit.at(Vector3(0.32 * s, desk + 0.09, 0.47)))
	k.box(Vector3(0.07, 0.15, 0.07), "iron", MeshKit.at(Vector3(-0.32, desk + 0.14, 0.50), Vector3(20, 0, 0)), 0.015)
	k.box(Vector3(0.09, 0.05, 0.14), "iron", MeshKit.at(Vector3(-0.32, desk + 0.23, 0.50), Vector3(20, 0, 0)), 0.015)
	k.box(Vector3(0.06, 0.02, 0.01), "red", MeshKit.at(Vector3(-0.32, desk + 0.205, 0.578), Vector3(20, 0, 0)), 0.002, 0.0)
	if not with_counter:
		return
	k.box(Vector3(1.60, 0.72, 0.46), "shell", MeshKit.at(Vector3(0.04, 0.38, 0.56)), 0.05, 1.1)
	k.box(Vector3(1.68, 0.07, 0.54), "steel", MeshKit.at(Vector3(0.04, 0.775, 0.56)), 0.02)
	k.box(Vector3(1.50, 0.05, 0.02), "cyan_on", MeshKit.at(Vector3(0.04, 0.60, 0.795)), 0.006, 0.0)
	k.box(Vector3(0.02, 0.05, 0.38), "cyan_on", MeshKit.at(Vector3(0.845, 0.60, 0.56)), 0.006, 0.0)
	# Stock: every tomato the same, every gap the same.
	for i in 5:
		k.ball(Vector3(0.072, 0.066, 0.072), "tomato", MeshKit.at(Vector3(-0.14 + i * 0.175, 0.872, 0.66)))
		k.box(Vector3(0.035, 0.014, 0.035), "leaf_dark", MeshKit.at(Vector3(-0.14 + i * 0.175, 0.938, 0.66)), 0.003, 0.5)
	k.box(Vector3(0.24, 0.16, 0.03), "black", MeshKit.at(Vector3(-0.56, 0.90, 0.68), Vector3(-15, 14, 0)), 0.01)
	k.box(Vector3(0.15, 0.030, 0.01), "cyan_on", MeshKit.at(Vector3(-0.555, 0.915, 0.700), Vector3(-15, 14, 0)), 0.002, 0.0)
	k.box(Vector3(0.10, 0.018, 0.01), "cyan_on", MeshKit.at(Vector3(-0.57, 0.875, 0.712), Vector3(-15, 14, 0)), 0.002, 0.0)


static func _tidy_bot(k: MeshKit) -> void:
	k.slab(1.9, 1.6)
	var b := k.group(Vector3.ZERO if k.bare else Vector3(-0.05, 0, 0), Vector3(0, face_angle(k), 0), "Robot")
	for s: float in [-1.0, 1.0]:
		for z: float in [-0.28, 0.20]:
			b.cyl(0.13, 0.12, "rubber", MeshKit.at(Vector3(0.44 * s, 0.13, z), Vector3(0, 0, 90)), 18)
		# Twin brushes.
		var c := Vector3(0.30 * s, 0.05, 0.56)
		b.cyl(0.07, 0.08, "orange", MeshKit.at(c + Vector3(0, 0.05, 0)), 16)
		for i in 16:
			var a := TAU * i / 16
			b.rod(c + Vector3(cos(a) * 0.05, 0.03, sin(a) * 0.05), c + Vector3(cos(a) * 0.23, -0.035, sin(a) * 0.23), 0.014, "cyan_on" if i % 4 == 0 else "steel", 1.5, 0.6)
	b.lathe([Vector2(0, 0.10), Vector2(0.46, 0.10), Vector2(0.52, 0.17), Vector2(0.52, 0.30), Vector2(0.46, 0.42), Vector2(0.30, 0.52), Vector2(0.12, 0.56), Vector2(0, 0.56)], "shell", Transform3D.IDENTITY, 40, 0.014, 1.2)
	b.lathe([Vector2(0.515, 0.18), Vector2(0.532, 0.19), Vector2(0.532, 0.27), Vector2(0.515, 0.28)], "orange", Transform3D.IDENTITY, 40, 0.006, 0.8)
	# One wide scanning eye.
	b.prism(FarmItems._arc(0.44, 0.50, 52, 128, 14), 0.13, 0.01, "black", MeshKit.at(Vector3(0, 0.37, -0.02), Vector3(90, 0, 0)))
	b.ball(Vector3(0.055, 0.035, 0.03), "cyan_on", MeshKit.at(Vector3(0.05, 0.375, 0.478)), 0, 0, 0.0)
	# Beacon.
	b.cyl(0.09, 0.05, "iron", MeshKit.at(Vector3(0, 0.58, -0.05)), 18)
	b.lathe([Vector2(0, 0), Vector2(0.066, 0), Vector2(0.066, 0.08), Vector2(0.04, 0.12), Vector2(0, 0.13)], "amber_on", MeshKit.at(Vector3(0, 0.60, -0.05)), 18, 0.008)
	# Hopper on its back, already full of things worth keeping.
	b.box(Vector3(0.56, 0.36, 0.26), "steel", MeshKit.at(Vector3(0, 0.56, -0.40), Vector3(-10, 0, 0)), 0.03)
	b.box(Vector3(0.48, 0.04, 0.18), "black", MeshKit.at(Vector3(0, 0.735, -0.43), Vector3(-10, 0, 0)), 0.006, 0.5)
	b.box(Vector3(0.16, 0.22, 0.05), "leather", MeshKit.at(Vector3(-0.13, 0.80, -0.42), Vector3(0, 20, 18)), 0.01)
	b.lathe([Vector2(0, 0), Vector2(0.06, 0), Vector2(0.09, 0.13), Vector2(0, 0.13)], "copper", MeshKit.at(Vector3(0.10, 0.75, -0.40), Vector3(0, 0, -24)), 16, 0.008)
	# It has picked a flower and is taking it to the bin.
	_limb(b, Vector3(0.46, 0.36, 0.14), Vector3(0.68, 0.56, 0.24), Vector3(0.60, 0.80, 0.42), 0.032, "steel", "orange")
	_claw(b, MeshKit.at(Vector3(0.595, 0.83, 0.44), Vector3(20, 0, 10)), 0.8)
	b.flower(Vector3(0.585, 0.80, 0.47), 0.34, "petal", 8, 0.085)
	for i in 3:
		b.rock(0.03, Vector3(0.55 + i * 0.05, 0.02, 0.62 + i * 0.07), "soil_rich")
	_limb(b, Vector3(-0.46, 0.36, 0.14), Vector3(-0.68, 0.44, 0.30), Vector3(-0.62, 0.24, 0.54), 0.032, "steel", "orange")
	b.box(Vector3(0.30, 0.03, 0.22), "orange", MeshKit.at(Vector3(-0.64, 0.10, 0.62), Vector3(16, 0, 0)), 0.01)
	b.box(Vector3(0.30, 0.12, 0.03), "orange", MeshKit.at(Vector3(-0.64, 0.17, 0.52), Vector3(16, 0, 0)), 0.01)


static func _delivery_drone(k: MeshKit) -> void:
	k.plinth(Vector2(0.95, 0.85), 8)
	# Landing pad nobody uses, parcels nobody opened.
	k.cyl(0.46, 0.04, "steel", MeshKit.at(Vector3(0, 0.02, 0)), 32, 0.01)
	k.ring(0.34, 0.016, "orange", MeshKit.at(Vector3(0, 0.045, 0)), 32, 0.4)
	for p: Array in [[-0.46, 0.12, 0.30, 0.26, 18], [-0.50, 0.33, 0.27, 0.18, -12], [0.50, 0.10, -0.30, 0.22, 40]]:
		_parcel(k, MeshKit.at(Vector3(p[0], p[1], p[2]), Vector3(0, p[4], 0)), Vector3(p[3], p[3] * 0.82, p[3] * 0.9))
	k.tuft(Vector3(-0.28, 0, 0.56), 0.18)
	var b := k.group(Vector3(0, 1.30, 0), Vector3(7, FACE - 4, -6), "Drone")
	b.lathe([Vector2(0, -0.22), Vector2(0.17, -0.20), Vector2(0.27, -0.10), Vector2(0.29, 0.02), Vector2(0.25, 0.13), Vector2(0.14, 0.20), Vector2(0, 0.21)], "cream", Transform3D.IDENTITY, 34, 0.014, 1.2)
	b.lathe([Vector2(0.276, -0.06), Vector2(0.296, -0.05), Vector2(0.302, 0.02), Vector2(0.285, 0.035)], "orange", Transform3D.IDENTITY, 34, 0.006, 0.8)
	var eye := MeshKit.at(Vector3(0, -0.01, 0.255), Vector3(90, 0, 0))
	b.lathe([Vector2(0, 0), Vector2(0.105, 0), Vector2(0.105, 0.05), Vector2(0.08, 0.07), Vector2(0.072, 0.045), Vector2(0, 0.045)], "iron", eye, 24, 0.008)
	b.ball(Vector3(0.070, 0.03, 0.070), "cyan_on", eye * MeshKit.at(Vector3(0, 0.045, 0)), 0, 0, 0.5)
	for i in 4:
		var a := TAU * i / 4 + PI / 4
		var hub := Vector3(cos(a) * 0.60, 0.12, sin(a) * 0.60)
		b.tube(MeshKit.smooth_path([Vector3(cos(a) * 0.20, 0.04, sin(a) * 0.20), Vector3(cos(a) * 0.40, 0.06, sin(a) * 0.40), hub]), 0.040, "iron", 0.85)
		b.ring(0.235, 0.024, "orange", MeshKit.at(hub + Vector3(0, 0.03, 0)), 30)
		b.cyl(0.05, 0.11, "iron", MeshKit.at(hub + Vector3(0, 0.02, 0)), 14)
		var f := b.group(hub + Vector3(0, 0.09, 0), Vector3(0, 30 + i * 47, 0), "Rotor")
		for s: float in [-1.0, 1.0]:
			f.prism(PackedVector2Array([Vector2(0.03, -0.02), Vector2(0.11, -0.045), Vector2(0.20, -0.03), Vector2(0.21, 0.01), Vector2(0.11, 0.025), Vector2(0.03, 0.02)]), 0.014, 0.004, "steel", Transform3D(Basis(Vector3.UP, 0.0 if s > 0 else PI) * Basis(Vector3.RIGHT, -PI * 0.5 + 0.2), Vector3.ZERO), PackedByteArray(), Vector3.ONE, 0.7)
		for s: float in [-1.0, 1.0]:
			if i < 2:
				b.rod(hub + Vector3(0.0, 0.03, 0), hub + Vector3(0.22 * s, 0.03, 0), 0.012, "iron", 1.0, 0.6)
	for s: float in [-1.0, 1.0]:
		b.tube(MeshKit.smooth_path([Vector3(0.12 * s, -0.16, 0), Vector3(0.24 * s, -0.28, 0), Vector3(0.19 * s, -0.42, 0)]), 0.024, "steel")
	_parcel(b, MeshKit.at(Vector3(0, -0.42, 0)), Vector3(0.34, 0.28, 0.30))


static func _parcel(k: MeshKit, xf: Transform3D, size: Vector3) -> void:
	k.box(size, "card", xf, 0.012)
	k.box(Vector3(size.x * 0.16, size.y + 0.012, size.z + 0.012), "mint", xf, 0.004, 0.5)
	k.box(Vector3(size.x * 0.24, size.y * 0.28, 0.01), "cream", xf * MeshKit.at(Vector3(size.x * 0.26, size.y * 0.14, size.z * 0.5)), 0.001, 0.5)


# People -----------------------------------------------------------------------

## Shared body. Keys: skin, hair, top, legs, boots, bulk, height, l/r = [elbow, hand], sleeve = "long" or "rolled".
static func _person(k: MeshKit, o: Dictionary) -> MeshKit:
	var w: float = o.get("bulk", 1.0)
	for s: float in [-1.0, 1.0]:
		var step: float = 0.0 if k.rig else 0.05 * s
		if k.rig:
			_rig_leg(k.group(Vector3(0.095 * s * w, 0.84, 0), Vector3.ZERO, "LegL" if s > 0 else "LegR"), s, w, o)
			continue
		k.tube(MeshKit.smooth_path([Vector3(0.095 * s * w, 0.84, 0), Vector3(0.125 * s * w, 0.48, 0.04 + step), Vector3(0.135 * s * w, 0.14, step * 1.4)], 4), 0.108 * w, o.legs, 0.72, 14)
		k.lathe([Vector2(0, 0), Vector2(0.095, 0), Vector2(0.090, 0.12), Vector2(0.105, 0.22), Vector2(0, 0.22)], o.boots, MeshKit.at(Vector3(0.137 * s * w, 0.03, step * 1.4)), 16, 0.012)
		k.ball(Vector3(0.088, 0.072, 0.15), o.boots, MeshKit.at(Vector3(0.142 * s * w, 0.065, 0.075 + step * 1.4), Vector3(0, 9 * s, 0)))
		k.box(Vector3(0.17, 0.035, 0.30), "black", MeshKit.at(Vector3(0.142 * s * w, 0.012, 0.055 + step * 1.4), Vector3(0, 9 * s, 0)), 0.01, 0.8)
	k.lathe([Vector2(0, 0.74), Vector2(0.19 * w, 0.74), Vector2(0.205 * w, 0.84), Vector2(0.185 * w, 1.00), Vector2(0.225 * w, 1.19), Vector2(0.222 * w, 1.24), Vector2(0.20 * w, 1.29), Vector2(0.155 * w, 1.33), Vector2(0.10, 1.355), Vector2(0, 1.37)], o.top, Transform3D.IDENTITY, 28, 0.012, 1.1, Vector2(1, 0.74))
	for side: String in ["l", "r"]:
		var s := 1.0 if side == "l" else -1.0
		var arm: Array = o[side]
		var sh := Vector3(0.205 * s * w, 1.255, 0)
		var body := k
		if k.rig:
			k = k.group(sh, Vector3.ZERO, "ArmL" if s > 0 else "ArmR")
			sh = Vector3.ZERO
			arm = [Vector3(0.075 * s, -0.25, 0.01), Vector3(0.085 * s, -0.47, 0.08)]
		k.ball(Vector3.ONE * 0.088 * w, o.top, MeshKit.at(sh))
		k.tube(MeshKit.smooth_path([sh, (sh + arm[0]) * 0.5 + Vector3(0.012 * s, 0, 0), arm[0]], 4), 0.074 * w, o.top, 0.95, 12)
		var rolled: bool = o.get("sleeve", "long") == "rolled"
		k.tube(PackedVector3Array([arm[0], arm[0].lerp(arm[1], 0.5), arm[1]]), 0.060 * w if rolled else 0.070 * w, o.skin if rolled else o.top, 0.80, 12)
		if rolled:
			k.ball(Vector3.ONE * 0.080 * w, o.top, MeshKit.at(arm[0]))
		var d: Vector3 = (arm[1] - arm[0]).normalized()
		k.ball(Vector3(0.056, 0.066, 0.050), o.skin, Transform3D(MeshKit.between(Vector3.ZERO, d).basis, arm[1] + d * 0.03))
		k.ball(Vector3(0.020, 0.040, 0.020), o.skin, MeshKit.at(arm[1] + Vector3(-0.045 * s, 0.035, 0.03)), 0, 0, 0.7)
		k = body
	k.cyl(0.066, 0.13, o.skin, MeshKit.at(Vector3(0, 1.385, 0.005)), 14, 0.004)
	var h := k.group(Vector3(0, 1.42, 0.01), o.get("tilt", Vector3.ZERO), "Head")
	_face(h, o)
	return h


static func _rig_leg(k: MeshKit, s: float, w: float, o: Dictionary) -> void:
	k.tube(MeshKit.smooth_path([Vector3.ZERO, Vector3(0.02 * s, -0.36, 0.01), Vector3(0.03 * s, -0.70, 0)], 4), 0.108 * w, o.legs, 0.72, 14)
	k.lathe([Vector2(0, 0), Vector2(0.095, 0), Vector2(0.090, 0.12), Vector2(0.105, 0.22), Vector2(0, 0.22)], o.boots, MeshKit.at(Vector3(0.035 * s, -0.81, 0)), 16, 0.012)
	k.ball(Vector3(0.088, 0.072, 0.15), o.boots, MeshKit.at(Vector3(0.04 * s, -0.775, 0.075), Vector3(0, 7 * s, 0)))
	k.box(Vector3(0.17, 0.035, 0.30), "black", MeshKit.at(Vector3(0.04 * s, -0.823, 0.055), Vector3(0, 7 * s, 0)), 0.01, 0.8)


static func _face(h: MeshKit, o: Dictionary) -> void:
	h.lathe([Vector2(0, 0.0), Vector2(0.062, 0.006), Vector2(0.118, 0.055), Vector2(0.158, 0.15), Vector2(0.170, 0.25), Vector2(0.150, 0.345), Vector2(0.09, 0.41), Vector2(0, 0.43)], o.skin, Transform3D.IDENTITY, 28, 0.0, 1.1, Vector2(0.97, 1.0))
	h.prism(PackedVector2Array([Vector2(-0.010, 0.05), Vector2(0.006, 0.05), Vector2(0.046, -0.030), Vector2(0.034, -0.042), Vector2(-0.012, -0.040)]), 0.042, 0.010, o.skin, Transform3D(Basis(Vector3.UP, -PI * 0.5), Vector3(0, 0.185, 0.155)), PackedByteArray(), Vector3.ONE, 0.6)
	for s: float in [-1.0, 1.0]:
		h.ball(Vector3(0.032, 0.046, 0.020), o.skin, MeshKit.at(Vector3(0.166 * s, 0.185, -0.005)), 0, 0, 0.8)
		h.ball(Vector3(0.034, 0.027, 0.012), "cloth_cream", MeshKit.at(Vector3(0.066 * s, 0.205, 0.140), Vector3(0, 24 * s, 0)), 0, 0, 0.6)
		h.ball(Vector3(0.018, 0.024, 0.008), "black", MeshKit.at(Vector3(0.062 * s, 0.204, 0.152), Vector3(0, 20 * s, 0)), 0, 0, 0.0)
		h.ball(Vector3.ONE * 0.0055, "white_hot", MeshKit.at(Vector3(0.062 * s - 0.006, 0.213, 0.162)), 0, 0, 0.0)
		h.prism(PackedVector2Array([Vector2(-0.040, -0.006), Vector2(0.034, -0.012), Vector2(0.046, 0.0), Vector2(0.018, 0.016), Vector2(-0.036, 0.012)]), 0.022, 0.003, o.get("brow", o.hair), MeshKit.at(Vector3(0.068 * s, 0.258, 0.146), Vector3(0, 22 * s, -7 * s)) * Transform3D(Basis.from_scale(Vector3(s, 1, 1)), Vector3.ZERO), PackedByteArray(), Vector3.ONE, 0.4)
	h.tube(MeshKit.smooth_path([Vector3(-0.042, 0.098, 0.124), Vector3(0, 0.086, 0.137), Vector3(0.046, 0.102, 0.123)]), 0.0065, "black", 1.0, 6, false, 0.0)


static func _hair_cap(h: MeshKit, id: String, back := 0.0) -> void:
	h.ball(Vector3(0.186, 0.185, 0.185), id, MeshKit.at(Vector3(0, 0.275, -0.040), Vector3(-14, 0, 0)))
	for i in 7:
		var x := -0.13 + i * 0.043
		h.blade(Vector3(x, 0.415 - absf(x) * 0.5, 0.06), Vector3(x * 2.0 + 0.25, -0.15, 1.0), 0.13, 0.034, 0.075, id, 0.4, 0.7)
	# Locks combed out from the crown.
	for row in 2:
		for i in 13:
			var a := PI * 0.86 + PI * 1.28 * i / 12 + row * 0.1
			var top := Vector3(cos(a) * 0.05, 0.462 - row * 0.03, sin(a) * 0.05 - 0.045)
			var path := PackedVector3Array()
			for j in 6:
				var t := j / 5.0
				path.append(top + Vector3(cos(a) * 0.165 * sin(t * PI * 0.5), -0.25 * (1.0 - cos(t * PI * 0.5)) + 0.01 * row, sin(a) * 0.165 * sin(t * PI * 0.5)))
			h.leaf(path, 0.052, id, 0.55, Vector3.UP, 0.5)
	if back > 0.0:
		for i in 9:
			var a := PI + PI * i / 8
			h.blade(Vector3(cos(a) * 0.15, 0.27, sin(a) * 0.14 - 0.03), Vector3(cos(a) * 0.35, -1, sin(a) * 0.35), back, 0.055, 0.0, id, 0.4, 0.8)


static func _newcomer(k: MeshKit) -> void:
	k.plinth(Vector2(0.80, 0.75), 7)
	k = k.group(Vector3.ZERO, Vector3(0, face_angle(k), 0), "Person")
	var h := _person(k, {"skin": "skin_tan", "hair": "hair_dark", "top": "cloth_blue", "legs": "cloth_grey", "boots": "cream", "tilt": Vector3(5, 10, 0),
		"r": [Vector3(-0.38, 1.02, 0.06), Vector3(-0.22, 1.02, 0.30)], "l": [Vector3(0.36, 0.98, -0.04), Vector3(0.40, 0.74, 0.10)]})
	_hair_cap(h, "hair_dark", 0.16)
	# City jacket: hood down, lit seams that are starting to fail.
	k.ring(0.145, 0.060, "cloth_blue", MeshKit.at(Vector3(0, 1.345, -0.035), Vector3(-16, 0, 0)), 24)
	k.tube(MeshKit.smooth_path([Vector3(0.0, 1.31, 0.145), Vector3(0.0, 1.16, 0.172), Vector3(0.0, 0.98, 0.145), Vector3(0.0, 0.76, 0.150)]), 0.010, "cyan_on", 1.0, 6, false, 0.3)
	k.ring(0.206, 0.020, "cloth_grey", Transform3D(Basis.from_scale(Vector3(1, 1, 0.75)), Vector3(0, 0.77, 0)), 28, 0.8)
	# Rucksack with a bedroll.
	k.box(Vector3(0.34, 0.44, 0.20), "cloth_gold", MeshKit.at(Vector3(0, 1.06, -0.25)), 0.05)
	k.box(Vector3(0.24, 0.17, 0.08), "leather", MeshKit.at(Vector3(0, 0.96, -0.37)), 0.02)
	k.cyl(0.085, 0.48, "cloth_red", MeshKit.at(Vector3(0, 1.345, -0.26), Vector3(0, 0, 90)), 18, 0.02)
	for s: float in [-1.0, 1.0]:
		k.tube(MeshKit.smooth_path([Vector3(0.12 * s, 1.34, -0.10), Vector3(0.135 * s, 1.345, 0.07), Vector3(0.145 * s, 1.16, 0.168), Vector3(0.15 * s, 0.94, 0.10), Vector3(0.16 * s, 0.90, -0.12)]), 0.022, "leather", 1.0, 8, false, 0.8)
	if k.rig:
		return
	# The photo of the farm.
	var ph := MeshKit.at(Vector3(-0.17, 1.09, 0.355), Vector3(-28, 16, 6))
	k.box(Vector3(0.20, 0.16, 0.008), "cloth_cream", ph, 0.002, 0.9)
	k.box(Vector3(0.17, 0.065, 0.004), "window_on", ph * MeshKit.at(Vector3(0, 0.032, 0.006)), 0.0005, 0.0)
	k.box(Vector3(0.17, 0.060, 0.004), "grass", ph * MeshKit.at(Vector3(0, -0.030, 0.006)), 0.0005, 0.0)
	k.box(Vector3(0.05, 0.045, 0.004), "red", ph * MeshKit.at(Vector3(0.03, 0.012, 0.010)), 0.0005, 0.0)


static func _apron(k: MeshKit, id: String, w: float) -> void:
	k.prism(PackedVector2Array([Vector2(-0.17 * w, 0.46), Vector2(0.17 * w, 0.46), Vector2(0.185 * w, 0.92), Vector2(0.12 * w, 1.26), Vector2(-0.12 * w, 1.26), Vector2(-0.185 * w, 0.92)]), 0.03, 0.010, id, MeshKit.at(Vector3(0, 0, 0.168 * w), Vector3(0, 0, 0)))
	k.ring(0.204 * w, 0.016, id, Transform3D(Basis.from_scale(Vector3(1, 1, 0.80)), Vector3(0, 0.93, 0)), 28, 0.7)
	k.ring(0.100, 0.014, id, MeshKit.at(Vector3(0, 1.345, 0.03), Vector3(34, 0, 0)), 20, 0.7)


static func _baker(k: MeshKit) -> void:
	k.plinth(Vector2(0.82, 0.78), 7)
	k = k.group(Vector3.ZERO, Vector3(0, face_angle(k), 0), "Person")
	var h := _person(k, {"skin": "skin_deep", "hair": "hair_dark", "top": "cloth_plum", "legs": "cloth_grey", "boots": "leather", "bulk": 1.18, "sleeve": "rolled",
		"r": [Vector3(-0.42, 0.98, 0.04), Vector3(-0.26, 1.00, 0.34)], "l": [Vector3(0.42, 0.98, 0.04), Vector3(0.26, 1.00, 0.34)]})
	_apron(k, "cloth_cream", 1.18)
	# Headscarf, knotted on top.
	h.ball(Vector3(0.192, 0.165, 0.190), "cloth_gold", MeshKit.at(Vector3(0, 0.325, -0.025), Vector3(-16, 0, 0)))
	h.ring(0.168, 0.026, "cloth_red", MeshKit.at(Vector3(0, 0.300, -0.008), Vector3(-10, 0, 0)), 26, 0.8)
	h.ball(Vector3(0.050, 0.042, 0.042), "cloth_gold", MeshKit.at(Vector3(0.03, 0.47, 0.07)))
	h.blade(Vector3(0.04, 0.47, 0.07), Vector3(1, 0.7, 0.2), 0.20, 0.075, 0.02, "cloth_gold", 0.6)
	h.blade(Vector3(0.02, 0.47, 0.07), Vector3(-0.8, 0.9, 0.2), 0.19, 0.075, 0.02, "cloth_gold", 0.6)
	for s: float in [-1.0, 1.0]:
		h.ball(Vector3.ONE * 0.016, "brass", MeshKit.at(Vector3(0.175 * s, 0.13, 0.0)), 0, 0, 0.6)
	if k.rig:
		return
	# Tray of loaves, still steaming.
	k.box(Vector3(0.66, 0.035, 0.36), "wood", MeshKit.at(Vector3(0, 1.00, 0.52)), 0.012)
	for p: Array in [[-0.20, 0.50, 20], [0.02, 0.46, 12], [0.22, 0.52, 28], [-0.08, 0.60, 15]]:
		var xf := MeshKit.at(Vector3(p[0], 1.07, p[1]), Vector3(0, p[2], 0))
		k.ball(Vector3(0.072, 0.058, 0.125), "crust", xf)
		for c in 3:
			k.box(Vector3(0.075, 0.010, 0.014), "cloth_cream", xf * MeshKit.at(Vector3(0, 0.055 - absf(c - 1.0) * 0.009, (c - 1) * 0.055), Vector3(0, 28, 0)), 0.002, 0.3)


static func _carpenter(k: MeshKit) -> void:
	k.plinth(Vector2(0.90, 0.78), 7)
	k = k.group(Vector3.ZERO, Vector3(0, face_angle(k), 0), "Person")
	var h := _person(k, {"skin": "skin_light", "hair": "hair_rust", "top": "cloth_green", "legs": "cloth_blue", "boots": "leather", "bulk": 1.02, "sleeve": "rolled", "tilt": Vector3(0, 6, -3),
		"r": [Vector3(-0.40, 1.06, 0.14), Vector3(-0.30, 1.34, 0.20)], "l": [Vector3(0.40, 0.99, -0.02), Vector3(0.30, 0.82, 0.18)]})
	_hair_cap(h, "hair_rust")
	# Plait over one shoulder, pencil behind the ear.
	for i in 6:
		k.ball(Vector3(0.048, 0.050, 0.046) * (1.0 - i * 0.07), "hair_rust", MeshKit.at(Vector3(0.135 + i * 0.006, 1.47 - i * 0.068, 0.02 + i * 0.030)))
	k.ring(0.030, 0.012, "red", MeshKit.at(Vector3(0.165, 1.10, 0.19), Vector3(20, 0, 0)), 14, 0.6)
	h.rod(Vector3(0.185, 0.20, 0.14), Vector3(0.170, 0.25, -0.08), 0.011, "yellow", 1.0, 0.7)
	# Plank on the shoulder.
	if not k.rig:
		k.box(Vector3(0.18, 0.055, 1.9), "wood", MeshKit.at(Vector3(-0.27, 1.425, 0.10), Vector3(-4, 10, 4)), 0.012, 1.0, 0.004)
	# Tool belt.
	k.ring(0.212, 0.026, "leather", Transform3D(Basis.from_scale(Vector3(1, 1, 0.76)), Vector3(0, 0.84, 0)), 28)
	k.box(Vector3(0.06, 0.055, 0.02), "brass", MeshKit.at(Vector3(0, 0.84, 0.185)), 0.008, 0.8)
	k.box(Vector3(0.13, 0.15, 0.07), "leather", MeshKit.at(Vector3(-0.17, 0.76, 0.135), Vector3(0, -34, 0)), 0.02)
	k.rod(Vector3(-0.19, 0.80, 0.14), Vector3(-0.20, 0.96, 0.16), 0.014, "red", 1.0, 0.7)
	k.rod(Vector3(-0.15, 0.80, 0.16), Vector3(-0.145, 0.92, 0.18), 0.012, "steel", 1.0, 0.7)
	if k.rig:
		return
	# Hand saw hanging from the left hand.
	k.box(Vector3(0.035, 0.13, 0.09), "wood_dark", MeshKit.at(Vector3(0.30, 0.77, 0.22)), 0.012)
	k.prism(PackedVector2Array([Vector2(-0.055, 0.0), Vector2(0.055, 0.0), Vector2(0.025, -0.46), Vector2(-0.025, -0.46)]), 0.012, 0.003, "steel", Transform3D(Basis(Vector3.UP, 0.9), Vector3(0.30, 0.71, 0.22)))


static func _smith(k: MeshKit) -> void:
	k.plinth(Vector2(0.90, 0.82), 7)
	# Stump anvil beside them.
	if not k.rig:
		_anvil(k.group(Vector3(0.52, 0, 0.26), Vector3(0, -20, 0), "Anvil"))
		k.light(Vector3(0.50, 0.78, 0.36), "ff8a3c", 1.1, 1.0)
	k = k.group(Vector3.ZERO if k.rig else Vector3(-0.10, 0, -0.08), Vector3(0, face_angle(k), 0), "Person")
	var h := _person(k, {"skin": "skin_brown", "hair": "hair_dark", "top": "cloth_cream", "legs": "cloth_grey", "boots": "black", "bulk": 1.28, "sleeve": "rolled",
		"r": [Vector3(-0.47, 1.04, 0.02), Vector3(-0.42, 1.34, 0.18)], "l": [Vector3(0.46, 0.98, -0.02), Vector3(0.34, 0.80, 0.22)]})
	_apron(k, "leather", 1.28)
	# Full beard, short hair, goggles pushed up.
	h.ball(Vector3(0.178, 0.150, 0.178), "hair_dark", MeshKit.at(Vector3(0, 0.315, -0.030), Vector3(-10, 0, 0)))
	h.ball(Vector3(0.128, 0.098, 0.088), "hair_dark", MeshKit.at(Vector3(0, 0.045, 0.072)))
	for s: float in [-1.0, 1.0]:
		h.leaf(MeshKit.smooth_path([Vector3(0.004 * s, 0.128, 0.168), Vector3(0.05 * s, 0.122, 0.166), Vector3(0.105 * s, 0.085, 0.130)]), 0.026, "hair_dark", 0.4, Vector3(0, 0.3, 1), 0.6)
		h.ball(Vector3(0.022, 0.050, 0.030), "hair_dark", MeshKit.at(Vector3(0.150 * s, 0.135, 0.045)), 0, 0, 0.6)
		var g := MeshKit.at(Vector3(0.064 * s, 0.345, 0.135), Vector3(62, 18 * s, 0))
		h.lathe([Vector2(0, 0), Vector2(0.054, 0), Vector2(0.054, 0.035), Vector2(0.040, 0.045), Vector2(0, 0.035)], "brass", g, 18, 0.005, 0.8)
		h.ball(Vector3(0.038, 0.012, 0.038), "teal", g * MeshKit.at(Vector3(0, 0.038, 0)), 0, 0, 0.3)
	h.ring(0.176, 0.016, "leather", MeshKit.at(Vector3(0, 0.330, -0.02), Vector3(-8, 0, 0)), 26, 0.6)
	if k.rig:
		return
	# Hammer, raised.
	k.rod(Vector3(-0.43, 1.28, 0.16), Vector3(-0.38, 1.74, 0.28), 0.022, "wood")
	k.box(Vector3(0.12, 0.12, 0.28), "steel", MeshKit.at(Vector3(-0.375, 1.77, 0.29), Vector3(-14, 8, -6)), 0.022)


static func _gardener(k: MeshKit) -> void:
	k.plinth(Vector2(0.85, 0.78), 7)
	if not k.rig:
		k.flower(Vector3(0.58, 0, 0.30), 0.34, "petal_pink", 8, 0.07)
		k.flower(Vector3(0.48, 0, 0.46), 0.24, "petal", 8, 0.06)
		k.flower(Vector3(-0.56, 0, 0.34), 0.28, "petal", 8, 0.065)
	k = k.group(Vector3.ZERO, Vector3(0, face_angle(k), 0), "Person")
	# Long skirt first, so the boots just show.
	var h := _person(k, {"skin": "skin_light", "hair": "hair_grey", "top": "cloth_cream", "legs": "cloth_red", "boots": "cloth_green", "bulk": 1.04, "sleeve": "rolled", "tilt": Vector3(3, 0, 6),
		"r": [Vector3(-0.37, 1.00, 0.08), Vector3(-0.18, 0.95, 0.33)], "l": [Vector3(0.39, 1.06, 0.10), Vector3(0.36, 1.26, 0.28)]})
	k.lathe([Vector2(0, 0.24), Vector2(0.30, 0.24), Vector2(0.305, 0.30), Vector2(0.20, 0.96), Vector2(0, 0.96)], "cloth_red", Transform3D.IDENTITY, 26, 0.014, 1.0, Vector2(1, 0.80))
	k.ring(0.300, 0.016, "cloth_gold", Transform3D(Basis.from_scale(Vector3(1, 1, 0.80)), Vector3(0, 0.34, 0)), 30, 0.5)
	_apron(k, "cloth_green", 1.06)
	h.ball(Vector3(0.190, 0.180, 0.180), "hair_grey", MeshKit.at(Vector3(0, 0.255, -0.045), Vector3(-10, 0, 0)))
	h.ball(Vector3(0.095, 0.085, 0.085), "hair_grey", MeshKit.at(Vector3(0, 0.15, -0.20)))
	for s: float in [-1.0, 1.0]:
		h.blade(Vector3(0.09 * s, 0.345, 0.115), Vector3(0.9 * s, -0.6, 0.15), 0.12, 0.034, 0.03, "hair_grey", 0.5, 0.6)
		h.ring(0.044, 0.006, "brass", MeshKit.at(Vector3(0.063 * s, 0.200, 0.168), Vector3(90, 0, 0)), 20, 0.0)
	FarmItems._hat(h, MeshKit.at(Vector3(0, 0.345, -0.02), Vector3(-9, 20, 3)), 1.08)
	h.flower(Vector3(0.17, 0.37, 0.08), 0.04, "petal_pink", 7, 0.05)
	if k.rig:
		return
	# Basket on the arm, cut flowers, secateurs.
	var bk := MeshKit.at(Vector3(-0.20, 0.74, 0.40), Vector3(0, 10, 0))
	k.lathe([Vector2(0, 0), Vector2(0.13, 0), Vector2(0.19, 0.14), Vector2(0.165, 0.14), Vector2(0.14, 0.08), Vector2(0, 0.08)], "wood", bk, 22, 0.012, 1.0, Vector2(1.15, 0.85))
	k.tube(MeshKit.smooth_path([bk * Vector3(-0.20, 0.13, 0), bk * Vector3(-0.13, 0.28, 0), bk * Vector3(0, 0.33, 0), bk * Vector3(0.13, 0.28, 0), bk * Vector3(0.20, 0.13, 0)]), 0.016, "wood_dark", 1.0, 8, false, 0.8)
	for i in 8:
		var a := TAU * i / 8
		k.flower(bk * Vector3(cos(a) * 0.10, 0.08, sin(a) * 0.06), 0.13 + 0.04 * (i % 3), ["petal", "petal_pink", "cloth_plum"][i % 3], 6, 0.05)
	for s: float in [-1.0, 1.0]:
		k.rod(Vector3(0.36, 1.24, 0.30), Vector3(0.36 + 0.035 * s, 1.14, 0.36), 0.013, "red", 1.0, 0.7)
		k.prism(PackedVector2Array([Vector2(0, 0), Vector2(0.028 * s, 0.05), Vector2(0.006 * s, 0.13)]), 0.012, 0.002, "steel", MeshKit.at(Vector3(0.36, 1.27, 0.29), Vector3(-20, 0, 0)), PackedByteArray(), Vector3.ONE, 0.6)


static func _cook(k: MeshKit) -> void:
	k.plinth(Vector2(0.82, 0.78), 7)
	k = k.group(Vector3.ZERO, Vector3(0, face_angle(k), 0), "Person")
	var h := _person(k, {"skin": "skin_tan", "hair": "hair_dark", "top": "cloth_cream", "legs": "cloth_navy", "boots": "black", "bulk": 0.98, "tilt": Vector3(-3, -8, 0),
		"r": [Vector3(-0.42, 1.03, 0.06), Vector3(-0.30, 1.20, 0.30)], "l": [Vector3(0.36, 0.98, 0.05), Vector3(0.20, 1.02, 0.28)]})
	_apron(k, "cloth_teal", 1.0)
	for i in 3:
		for s: float in [-1.0, 1.0]:
			k.ball(Vector3.ONE * 0.016, "brass", MeshKit.at(Vector3(0.045 * s, 1.30 - i * 0.02, 0.150 + i * 0.008)), 0, 0, 0.4)
	h.ball(Vector3(0.182, 0.150, 0.182), "hair_dark", MeshKit.at(Vector3(0, 0.275, -0.040), Vector3(-10, 0, 0)))
	# Tall hat, worn with conviction. Thin moustache, same.
	h.lathe([Vector2(0, 0.34), Vector2(0.165, 0.34), Vector2(0.165, 0.43), Vector2(0.205, 0.50), Vector2(0.215, 0.58), Vector2(0.16, 0.64), Vector2(0, 0.655)], "cloth_cream", MeshKit.at(Vector3(0, 0, -0.02), Vector3(-7, 0, 5)), 22, 0.014)
	for s: float in [-1.0, 1.0]:
		h.leaf(MeshKit.smooth_path([Vector3(0.006 * s, 0.130, 0.160), Vector3(0.055 * s, 0.132, 0.156), Vector3(0.098 * s, 0.160, 0.130)]), 0.012, "hair_dark", 0.35, Vector3(0, 0.3, 1), 0.5)
	k.ring(0.118, 0.030, "cloth_red", MeshKit.at(Vector3(0, 1.365, 0.01), Vector3(10, 0, 0)), 22)
	if k.rig:
		return
	k.rod(Vector3(-0.29, 1.18, 0.33), Vector3(-0.20, 1.50, 0.40), 0.016, "wood")
	k.ball(Vector3(0.05, 0.065, 0.025), "wood", MeshKit.at(Vector3(-0.19, 1.54, 0.41), Vector3(-10, 0, -14)))
	k.lathe([Vector2(0, 0), Vector2(0.12, 0), Vector2(0.16, 0.10), Vector2(0.145, 0.10), Vector2(0.11, 0.05), Vector2(0, 0.05)], "copper", MeshKit.at(Vector3(0.12, 1.02, 0.42)), 22, 0.008)
	k.cyl(0.13, 0.02, "tomato_purple", MeshKit.at(Vector3(0.12, 1.095, 0.42)), 20, 0.002)


static func _fisher(k: MeshKit) -> void:
	k.plinth(Vector2(0.85, 0.78), 7)
	k = k.group(Vector3.ZERO, Vector3(0, face_angle(k), 0), "Person")
	var h := _person(k, {"skin": "skin_brown", "hair": "hair_grey", "top": "cloth_navy", "legs": "cloth_gold", "boots": "cloth_green", "bulk": 1.12, "tilt": Vector3(4, 0, 0),
		"r": [Vector3(-0.42, 1.00, 0.08), Vector3(-0.34, 1.02, 0.32)], "l": [Vector3(0.42, 0.97, -0.02), Vector3(0.36, 0.74, 0.10)]})
	# Waders with a bib, and a roll-neck jumper.
	k.prism(PackedVector2Array([Vector2(-0.19, 0.78), Vector2(0.19, 0.78), Vector2(0.14, 1.16), Vector2(-0.14, 1.16)]), 0.03, 0.010, "cloth_gold", MeshKit.at(Vector3(0, 0, 0.178)))
	k.ring(0.228, 0.045, "cloth_gold", Transform3D(Basis.from_scale(Vector3(1, 1, 0.76)), Vector3(0, 0.82, 0)), 28)
	for s: float in [-1.0, 1.0]:
		k.tube(MeshKit.smooth_path([Vector3(0.12 * s, 1.14, 0.19), Vector3(0.14 * s, 1.34, 0.09), Vector3(0.12 * s, 1.30, -0.12), Vector3(0.10 * s, 0.94, -0.17)]), 0.018, "leather", 1.0, 8, false, 0.7)
	k.ring(0.108, 0.045, "cloth_navy", MeshKit.at(Vector3(0, 1.365, 0.01), Vector3(6, 0, 0)), 22)
	# Grey beard, woollen hat with a hook stuck in it.
	h.ball(Vector3(0.135, 0.120, 0.100), "hair_grey", MeshKit.at(Vector3(0, 0.025, 0.066)))
	for s: float in [-1.0, 1.0]:
		h.leaf(MeshKit.smooth_path([Vector3(0.004 * s, 0.128, 0.170), Vector3(0.05 * s, 0.118, 0.168), Vector3(0.115 * s, 0.072, 0.130)]), 0.030, "hair_grey", 0.4, Vector3(0, 0.3, 1), 0.6)
		h.ball(Vector3(0.030, 0.070, 0.050), "hair_grey", MeshKit.at(Vector3(0.150 * s, 0.160, 0.005)), 0, 0, 0.6)
	h.ball(Vector3(0.188, 0.165, 0.188), "cloth_red", MeshKit.at(Vector3(0, 0.335, -0.030), Vector3(-10, 0, 0)))
	h.ring(0.172, 0.034, "cloth_red", MeshKit.at(Vector3(0, 0.290, -0.022), Vector3(-9, 0, 0)), 26, 0.8)
	h.ring(0.022, 0.006, "steel", MeshKit.at(Vector3(0.12, 0.335, 0.140), Vector3(90, 30, 0)), 12, 0.3)
	if k.rig:
		return
	k.rod(Vector3(-0.36, 0.92, 0.30), Vector3(-0.60, 2.05, 0.62), 0.018, "wood", 0.4)
	k.cyl(0.045, 0.05, "brass", MeshKit.at(Vector3(-0.38, 1.10, 0.40), Vector3(90, 0, 0)), 14, 0.008)
	k.lathe([Vector2(0, 0), Vector2(0.10, 0), Vector2(0.13, 0.20), Vector2(0.115, 0.20), Vector2(0, 0.14)], "steel", MeshKit.at(Vector3(0.38, 0.44, 0.12)), 18, 0.008)
	k.ball(Vector3(0.10, 0.06, 0.15), "leather", MeshKit.at(Vector3(0.38, 0.66, 0.12), Vector3(-50, 0, 0)))


static func _librarian(k: MeshKit) -> void:
	k.plinth(Vector2(0.80, 0.75), 7)
	k = k.group(Vector3.ZERO, Vector3(0, face_angle(k), 0), "Person")
	var h := _person(k, {"skin": "skin_light", "hair": "hair_dark", "top": "cloth_plum", "legs": "cloth_grey", "boots": "leather", "bulk": 0.94, "tilt": Vector3(6, -6, 0),
		"r": [Vector3(-0.35, 1.00, 0.06), Vector3(-0.12, 1.04, 0.28)], "l": [Vector3(0.35, 1.00, 0.06), Vector3(0.14, 1.00, 0.28)]})
	# Long cardigan over a cream collar.
	k.lathe([Vector2(0, 0.42), Vector2(0.235, 0.42), Vector2(0.240, 0.48), Vector2(0.198, 0.92), Vector2(0, 0.92)], "cloth_plum", Transform3D.IDENTITY, 24, 0.014, 1.0, Vector2(1, 0.80))
	k.tube(MeshKit.smooth_path([Vector3(0, 1.30, 0.145), Vector3(0, 1.14, 0.165), Vector3(0, 0.90, 0.160), Vector3(0, 0.46, 0.192)]), 0.016, "cloth_gold", 1.0, 6, false, 0.5)
	for s: float in [-1.0, 1.0]:
		k.prism(PackedVector2Array([Vector2(0, 0), Vector2(0.085 * s, 0.02), Vector2(0.05 * s, -0.075)]), 0.02, 0.004, "cloth_cream", MeshKit.at(Vector3(0.012 * s, 1.335, 0.118), Vector3(-25, 0, 0)), PackedByteArray(), Vector3.ONE, 0.6)
	# Hair up, pencil through it, big round glasses.
	h.ball(Vector3(0.188, 0.180, 0.186), "hair_dark", MeshKit.at(Vector3(0, 0.275, -0.040), Vector3(-12, 0, 0)))
	h.ball(Vector3(0.095, 0.085, 0.090), "hair_dark", MeshKit.at(Vector3(0.02, 0.475, -0.07)))
	h.rod(Vector3(-0.12, 0.46, -0.02), Vector3(0.16, 0.50, -0.10), 0.010, "yellow", 1.0, 0.7)
	for s: float in [-1.0, 1.0]:
		h.blade(Vector3(0.02 * s, 0.395, 0.100), Vector3(1.0 * s, -0.62, 0.30), 0.17, 0.040, 0.03, "hair_dark", 0.5, 0.6)
		h.ring(0.052, 0.0075, "brass", MeshKit.at(Vector3(0.067 * s, 0.203, 0.166), Vector3(90, 0, 0)), 22, 0.3)
	h.rod(Vector3(-0.016, 0.208, 0.172), Vector3(0.016, 0.208, 0.172), 0.006, "brass", 1.0, 0.3)
	if k.rig:
		return
	for i in 4:
		k.box(Vector3(0.30 - i * 0.02, 0.055, 0.22), ["cloth_red", "cloth_teal", "cloth_gold", "cloth_navy"][i], MeshKit.at(Vector3(0.01, 1.02 + i * 0.058, 0.36), Vector3(0, [0, 7, -5, 12][i], 0)), 0.010)


static func _shopkeeper_person(k: MeshKit) -> void:
	k.plinth(Vector2(0.80, 0.75), 7)
	k = k.group(Vector3.ZERO, Vector3(0, face_angle(k), 0), "Person")
	var h := _person(k, {"skin": "skin_deep", "hair": "hair_rust", "top": "cloth_cream", "legs": "cloth_navy", "boots": "red", "bulk": 0.94, "sleeve": "rolled", "tilt": Vector3(-4, 8, 4),
		"r": [Vector3(-0.38, 1.06, 0.06), Vector3(-0.44, 1.36, 0.18)], "l": [Vector3(0.36, 0.98, 0.05), Vector3(0.18, 0.98, 0.28)]})
	_apron(k, "cloth_navy", 0.96)
	for i in 4:
		k.box(Vector3(0.20, 0.018, 0.012), "cloth_cream", MeshKit.at(Vector3(0, 0.62 + i * 0.13, 0.183)), 0.002, 0.0)
	# The robot's bow tie, kept in use. A cloud of curls.
	for s: float in [-1.0, 1.0]:
		k.prism(PackedVector2Array([Vector2(0, -0.014), Vector2(0.085, -0.045), Vector2(0.085, 0.045), Vector2(0, 0.014)]), 0.03, 0.006, "red", MeshKit.at(Vector3(0, 1.315, 0.145), Vector3(-16, 0, 0)) * Transform3D(Basis.from_scale(Vector3(s, 1, 1)), Vector3.ZERO), PackedByteArray(), Vector3.ONE, 0.8)
	h.ball(Vector3(0.185, 0.165, 0.180), "hair_rust", MeshKit.at(Vector3(0, 0.290, -0.045)))
	for i in 24:
		var a := i * 2.4
		var v := 0.10 + 0.88 * i / 23.0
		var q := Vector3(cos(a) * sqrt(1.0 - v * v * 0.8), v, sin(a) * sqrt(1.0 - v * v * 0.8))
		if q.z > 0.55 and q.y < 0.55:
			continue
		h.ball(Vector3.ONE * 0.068, "hair_rust", MeshKit.at(Vector3(0, 0.27, -0.03) + q * Vector3(0.185, 0.185, 0.175)), 0, 0, 0.8)
	h.rod(Vector3(0.188, 0.235, 0.10), Vector3(0.182, 0.27, -0.06), 0.010, "yellow", 1.0, 0.6)
	if k.rig:
		return
	k.fruit(0.085, "tomato", Vector3(0.10, 1.05, 0.33), 5)
