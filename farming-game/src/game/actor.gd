class_name Actor
extends Node3D
## A figure with arms and legs that swing. Used for the player, the villagers, the old robot and the animals.

var model: Node3D
var limbs := {}
var rest := {}
var speed := 0.0
var phase := 0.0
var swing := 0.0
var swing_kind := ""
var held: Node3D
var held_id := ""
var face := 0.0
var shown_face := 0.0
var carry := false
var idle_seed := randf() * 10.0


func setup(id: String) -> Actor:
	model = Art.model(id)
	add_child(model)
	for n: String in ["LegL", "LegR", "LegBL", "LegBR", "ArmL", "ArmR", "Head"]:
		var x := model.find_child(n, true, false) as Node3D
		if x:
			limbs[n] = x
			rest[n] = x.rotation
	return self


func hold(id: String) -> void:
	if id == held_id:
		return
	held_id = id
	if held:
		held.queue_free()
		held = null
	carry = false
	if id == "" or not limbs.has("ArmR"):
		return
	if DB.TOOLS.has(id):
		held = Art.model("tool_%s_%d" % [id, Game.S.tools.get(id, 0)])
		held.position = Vector3(-0.085, -0.52, 0.10)
		held.rotation = Vector3(1.15, 0, 0) if id != "can" else Vector3(0.1, 0, 0)
		limbs.ArmR.add_child(held)
	else:
		var m := "item_" + id
		if DB.item(id).k == "place" and Art.has_model(id):
			m = id
		elif not Art.has_model(m):
			return
		held = Art.model(m)
		held.scale = Vector3.ONE * (0.40 if m != id else 0.50)
		held.position = Vector3(0, 1.0, 0.42)
		add_child(held)
		carry = true


func strike(kind: String) -> void:
	swing = 1.0
	swing_kind = kind


func look_towards(dir: Vector2) -> void:
	if dir.length_squared() > 0.0001:
		face = atan2(dir.x, dir.y)


func _process(delta: float) -> void:
	shown_face = lerp_angle(shown_face, face, minf(1.0, delta * 14.0))
	rotation.y = shown_face
	phase += delta * speed * 3.1
	var amount := clampf(speed / 3.0, 0.0, 1.0)
	var s := sin(phase) * 0.62 * amount
	_turn("LegL", s)
	_turn("LegR", -s)
	_turn("LegBL", -s)
	_turn("LegBR", s)
	var t := Time.get_ticks_msec() * 0.001 + idle_seed
	var breath := sin(t * 1.9) * 0.022
	model.position.y = absf(sin(phase)) * 0.045 * amount + breath * 0.25
	model.rotation.z = sin(phase) * 0.030 * amount
	_turn("Head", sin(t * 0.7) * 0.03 * (1.0 - amount), sin(t * 0.43) * 0.10 * (1.0 - amount))
	if carry:
		_turn("ArmL", -1.15)
		_turn("ArmR", -1.15)
	else:
		_turn("ArmL", -s * 0.85 + breath)
		var r := s * 0.85 - breath
		if swing > 0.0:
			swing = maxf(0.0, swing - delta * (3.4 if swing_kind != "pour" else 1.9))
			var k := 1.0 - swing
			match swing_kind:
				"pour": r = -1.0 - 0.25 * sin(k * PI)
				"cut": r = -0.9 + sin(k * PI) * 0.3
				"cast": r = lerpf(-2.6, -0.9, smoothstep(0.35, 0.6, k))
				_: r = lerpf(-2.5, -0.55, smoothstep(0.25, 0.5, k)) if k < 0.75 else lerpf(-0.55, s * 0.85, (k - 0.75) * 4.0)
			if swing_kind == "cut" and limbs.has("ArmR"):
				limbs.ArmR.rotation = rest.ArmR + Vector3(r, lerpf(-0.9, 1.1, smoothstep(0.15, 0.6, k)), 0)
				return
		elif held_id == "can":
			r = -0.35 + s * 0.3
		_turn("ArmR", r)


func _turn(n: String, x: float, y := 0.0) -> void:
	if limbs.has(n):
		limbs[n].rotation = rest[n] + Vector3(x, y, 0)
