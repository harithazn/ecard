class_name Actor
extends Node3D
## Somebody drawn: flat pieces of one picture, jointed at the shoulder, hip and neck. Used for the player,
## the villagers, the old robot and the animals. tools/cast draws them, baked/cast.json says how they fit.

const PX := 0.0042
const LAYERS := ["ArmL", "LegBL", "LegR", "LegL", "LegBR", "Body", "Head", "ArmR"]
const ON_BODY := ["ArmL", "ArmR", "Head"]
const REST := ["ArmR", "ArmL", "Body", "Head", "LegL", "LegR"]

var who := ""
var speed := 0.0
var phase := 0.0
var swing := 0.0
var swing_kind := ""
var face := 0.0
var carry := false
var idle_seed := randf() * 10.0
var held_id := ""

var stand := Node3D.new()
var paper := Node3D.new()
var joints := {}
var pieces: Array[MeshInstance3D] = []
var rest := {}
var tool_piece: MeshInstance3D
var held: MeshInstance3D
var view := ""
var has_back := false
var side := 1.0
var turned := 1.0
var nod := 0.0
var _foot := Vector3.INF


func setup(id: String) -> Actor:
	who = id.trim_prefix("who_")
	var d: Dictionary = Art.cast(who)
	stand.rotation.y = deg_to_rad(Hero.YAW)
	# Upright cards look short from above. Stretching them by the camera's tilt puts that right.
	stand.scale.y = 1.0 / cos(deg_to_rad(Art.PITCH))
	add_child(stand)
	stand.add_child(paper)
	has_back = d.parts.has("BBody")
	for i in REST.size():
		rest[REST[i]] = -deg_to_rad(d.pose[i])
	for n: String in LAYERS:
		if not d.parts.has("F" + n):
			continue
		var j := Node3D.new()
		var m := _piece()
		j.add_child(m)
		joints[n] = {"node": j, "mesh": m, "z": LAYERS.find(n) * 0.006}
	for n: String in joints:
		var parent: Node3D = joints.Body.node if n in ON_BODY else paper
		parent.add_child(joints[n].node)
		var at := _spot(d.pins[n]) - (_spot(d.pins.Body) if n in ON_BODY else Vector2.ZERO)
		joints[n].node.position = Vector3(at.x, at.y, joints[n].z - (joints.Body.z if n in ON_BODY else 0.0))
	_show("F")
	_pose(0.0)
	return self


func _piece() -> MeshInstance3D:
	var m := MeshInstance3D.new()
	m.material_override = Art.cutout()
	pieces.append(m)
	return m


static func _spot(p: Array) -> Vector2:
	return Vector2(p[0] - Art.foot().x, Art.foot().y - p[1]) * PX


func _show(v: String) -> void:
	if v == view:
		return
	view = v
	for n: String in joints:
		joints[n].mesh.mesh = Art.cutout_mesh(who, v + n, n)


func hold(id: String) -> void:
	if id == held_id:
		return
	held_id = id
	for m: MeshInstance3D in [held, tool_piece]:
		if m:
			pieces.erase(m)
			m.queue_free()
	held = null
	tool_piece = null
	carry = false
	if id == "" or not joints.has("ArmR"):
		return
	if DB.TOOLS.has(id):
		var d: Dictionary = Art.cast(who)
		tool_piece = _piece()
		tool_piece.mesh = Art.cutout_mesh("tool_%s_%d" % [id, Game.S.tools.get(id, 0)], "F", "Grip")
		var at := _spot(d.pins.Hand) - _spot(d.pins.ArmR)
		tool_piece.position = Vector3(at.x, at.y, -0.002)
		joints.ArmR.node.add_child(tool_piece)
	elif Art.icon(id):
		held = _piece()
		held.mesh = Art.icon_mesh(id)
		held.material_override = Art.cutout(true)
		held.position = Vector3(0.30, 1.02, 0.045)
		paper.add_child(held)
		carry = true
	_foot = Vector3.INF


func strike(kind: String) -> void:
	swing = 1.0
	swing_kind = kind


func look_towards(dir: Vector2) -> void:
	if dir.length_squared() > 0.0001:
		face = atan2(dir.x, dir.y)


func _process(delta: float) -> void:
	# Which way that is on screen: across decides left or right, towards decides front or back.
	var a := face - deg_to_rad(Hero.YAW)
	var across := sin(a)
	var towards := cos(a)
	# Only a clear step left or right turns the paper over. Facing straight up or down the map does not.
	if absf(across) > 0.6:
		side = signf(across)
	if has_back:
		if towards > -0.25:
			_show("F")
		elif towards < -0.45:
			_show("B")
	turned = move_toward(turned, side, delta * 11.0)
	paper.scale.x = turned if absf(turned) > 0.12 else 0.12 * side
	if global_position != _foot:
		_foot = global_position
		for m in pieces:
			m.set_instance_shader_parameter("foot", _foot)
	_pose(delta)


func _pose(delta: float) -> void:
	phase += delta * speed * 3.1
	var amount := clampf(speed / 3.0, 0.0, 1.0)
	var s := sin(phase) * 0.62 * amount
	var t := Art.clock * 0.001 + idle_seed
	var breath := sin(t * 1.9) * 0.022
	paper.position.y = absf(sin(phase)) * 0.05 * amount
	_turn("LegL", s)
	_turn("LegR", -s)
	_turn("LegBL", -s)
	_turn("LegBR", s)
	# Leaning into the walk, and a shift of weight now and then when standing about.
	_turn("Body", -0.07 * amount + sin(t * 0.6) * 0.018 * (1.0 - amount))
	_turn("Head", 0.04 * amount + sin(t * 0.43) * 0.05 * (1.0 - amount) + sin(phase * 2.0) * 0.03 * amount)
	if carry:
		_turn("ArmL", 0.75)
		_turn("ArmR", 0.95)
		return
	_turn("ArmL", s * 0.8 + breath)
	var r := -s * 0.8 - breath
	if swing > 0.0:
		swing = maxf(0.0, swing - delta * (3.4 if swing_kind != "pour" else 1.9))
		var k := 1.0 - swing
		match swing_kind:
			"pour": r = 0.75 - 0.35 * sin(k * PI)
			"cut": r = lerpf(1.5, -0.7, smoothstep(0.15, 0.6, k))
			"cast": r = lerpf(2.5, 0.7, smoothstep(0.35, 0.6, k))
			_: r = lerpf(2.6, 0.0, smoothstep(0.25, 0.5, k)) if k < 0.75 else lerpf(0.0, -s * 0.8, (k - 0.75) * 4.0)
	elif held_id == "can":
		r = 0.35 - s * 0.3
	elif held_id == "rod":
		r = 0.55 - s * 0.3
	_turn("ArmR", r)


func _turn(n: String, by: float) -> void:
	if joints.has(n):
		joints[n].node.rotation.z = rest.get(n, 0.0) + by
