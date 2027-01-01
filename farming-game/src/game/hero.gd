class_name Hero
extends Node3D
## The player's body: movement, collision, which tile is in reach, and the camera that follows.

const RADIUS := 0.27
const YAW := 32.0

var level: Node
var actor: Actor
var cam := Camera3D.new()
var frozen := false
var facing := Vector2i(0, 1)
var zoom := 10.5
var shown_zoom := 10.5
var pitch := 43.0
var look := Vector3.ZERO
var mouse_tile := Vector2i(-999, -999)
var mouse_age := 99.0
var stick := Vector2.ZERO
var riding := false
var mount: Node3D
var step_timer := 0.0
var shake := 0.0


func _ready() -> void:
	actor = Actor.new().setup("who_newcomer")
	add_child(actor)
	cam.fov = 18.0
	cam.top_level = true
	add_child(cam)
	cam.current = true


func tile() -> Vector2i:
	return Vector2i(floori(position.x), floori(position.z))


func place_at(p: Vector2, snap := true) -> void:
	position = Vector3(p.x, 0, p.y)
	if snap:
		look = position
		_aim_camera(1.0)


## The tile that tools and hands act on.
func target() -> Vector2i:
	if mouse_age < 2.5:
		var d := mouse_tile - tile()
		if maxi(absi(d.x), absi(d.y)) <= 1:
			return mouse_tile
	return Vector2i(floori(position.x + facing.x * 0.80), floori(position.z + facing.y * 0.80))


func aim_dir() -> Vector2i:
	var d := target() - tile()
	if d == Vector2i.ZERO:
		return facing
	return Vector2i(signi(d.x), 0) if absi(d.x) >= absi(d.y) else Vector2i(0, signi(d.y))


func face_target() -> void:
	var t := target()
	actor.look_towards(Vector2(t.x + 0.5 - position.x, t.y + 0.5 - position.z))


func _process(delta: float) -> void:
	mouse_age += delta
	var v := stick
	if not frozen and v == Vector2.ZERO:
		v = Input.get_vector("left", "right", "up", "down")
	if frozen or actor.swing > 0.35:
		v = Vector2.ZERO
	v = v.limit_length(1.0)
	var pace := 0.0
	if v.length() > 0.12:
		var y := deg_to_rad(YAW)
		var d := Vector2(v.x * cos(y) + v.y * sin(y), -v.x * sin(y) + v.y * cos(y))
		pace = (4.3 if Game.S.energy > 0.0 else 2.4) * (1.45 if riding else 1.0) * (1.0 if level.on_road(tile()) else 0.93)
		var moved := _slide(d * pace * delta)
		actor.look_towards(d)
		facing = Vector2i(signi(roundi(d.x * 1.01)), 0) if absf(d.x) > absf(d.y) else Vector2i(0, signi(roundi(d.y * 1.01)))
		if facing == Vector2i.ZERO:
			facing = Vector2i(0, 1)
		if moved > 0.0005:
			step_timer -= delta * pace
			if step_timer <= 0.0:
				step_timer = 1.55
				level.footstep(tile())
		else:
			pace = 0.0
	actor.speed = 0.0 if riding else pace
	if mount:
		mount.rotation.y = lerp_angle(mount.rotation.y, actor.face, minf(1.0, delta * 6.0))
		for w: Node in mount.find_children("Wheel*", "Node3D", true, false):
			(w as Node3D).rotate_object_local(Vector3.BACK, -delta * pace * 2.2)
	_aim_camera(1.0 - exp(-delta * 7.0))


func _slide(step: Vector2) -> float:
	var from := position
	if _fits(position.x + step.x, position.z):
		position.x += step.x
	elif absf(step.x) > 0.001 and absf(step.y) < absf(step.x) * 0.9:
		_round_corner(Vector2(step.x, 0))
	if _fits(position.x, position.z + step.y):
		position.z += step.y
	elif absf(step.y) > 0.001 and absf(step.x) < absf(step.y) * 0.9:
		_round_corner(Vector2(0, step.y))
	return from.distance_to(position)


## Catching the edge of a tree should slide you round it, not stop you dead.
func _round_corner(step: Vector2) -> void:
	var side := Vector2(step.y, step.x).abs().normalized() * step.length() * 0.8
	for s: float in [1.0, -1.0]:
		var ahead := Vector2(position.x, position.z) + side * s * 9.0 / maxf(0.02, step.length()) * 0.02
		if _fits(ahead.x + signf(step.x) * 0.25, ahead.y + signf(step.y) * 0.25) and _fits(position.x + side.x * s, position.z + side.y * s):
			position.x += side.x * s
			position.z += side.y * s
			return


func _fits(x: float, z: float) -> bool:
	for o: Vector2 in [Vector2(-RADIUS, -RADIUS), Vector2(RADIUS, -RADIUS), Vector2(-RADIUS, RADIUS), Vector2(RADIUS, RADIUS)]:
		var t := Vector2i(floori(x + o.x), floori(z + o.y))
		# Standing inside something already (a tree grew, a day began): let them walk out.
		if level.is_blocked(t) and t != tile():
			return false
	return true


func _aim_camera(k: float) -> void:
	look = look.lerp(position + Vector3(facing.x, 0, facing.y) * 0.35, k)
	shown_zoom = lerpf(shown_zoom, zoom, k * 0.6 if k < 1.0 else 1.0)
	var dist := shown_zoom * 0.5 / tan(deg_to_rad(cam.fov * 0.5))
	var b := Basis.from_euler(Vector3(deg_to_rad(-pitch), deg_to_rad(YAW), 0))
	var c: Vector3 = level.clamp_look(look) if level else look
	if shake > 0.0:
		shake = maxf(0.0, shake - 0.06)
		c += Vector3(randf() - 0.5, 0, randf() - 0.5) * shake * 0.25
	cam.transform = Transform3D(b, c + Vector3(0, 0.7, 0) + b.z * dist)
	cam.near = maxf(1.0, dist - 22.0)
	cam.far = dist + 40.0
	RenderingServer.global_shader_parameter_set("focus", Vector4(position.x, 0.9, position.z, 1.0))


func mouse_to_tile(at: Vector2) -> void:
	var from := cam.project_ray_origin(at)
	var dir := cam.project_ray_normal(at)
	if absf(dir.y) > 0.01:
		var p := from - dir * (from.y / dir.y)
		mouse_tile = Vector2i(floori(p.x), floori(p.z))
		mouse_age = 0.0


func ride(on: bool) -> void:
	riding = on
	if on and mount == null:
		mount = Art.model("tractor")
		add_child(mount)
		mount.rotation.y = actor.face
	elif not on and mount:
		mount.queue_free()
		mount = null
	actor.position = Vector3(0, 0.55, 0) if on else Vector3.ZERO
