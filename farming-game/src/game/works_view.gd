class_name WorksView
extends Node3D
## One floor of the old works, on screen. The puzzle itself lives in Works.

const FLOOR := [["5d5684", "342c5c", "7c77a8"], ["2c3f72", "1a2450", "4668a0"], ["8ba2c8", "566a9c", "d8e6fa"]]
const GLOW := ["ffb45a", "5fd8ff", "bfeaff"]

var hero: Hero
var main: Node
var plan: Works
var floor_nodes := {}
var bulbs := []
var levers := []
var bots := []
var hatch: Node3D
var sun := DirectionalLight3D.new()
var env := Environment.new()
var cursor: MeshInstance3D
var caught := false


func open(depth: int, game_main: Node) -> void:
	main = game_main
	plan = Works.new(depth, Game.rng.randi())
	var band := Works.band(depth)
	sun.rotation_degrees = Vector3(-58, -38, 0)
	RenderingServer.global_shader_parameter_set("sun_dir", sun.basis.z)
	sun.light_color = Color(["c8a8ff", "7fa0ff", "cfe4ff"][band])
	sun.light_energy = [0.85, 0.72, 0.95][band] * Art.sun_scale
	sun.shadow_enabled = true
	sun.directional_shadow_mode = DirectionalLight3D.SHADOW_ORTHOGONAL
	sun.directional_shadow_max_distance = 60.0
	add_child(sun)
	env.background_mode = Environment.BG_COLOR
	env.tonemap_exposure = Art.exposure
	env.background_color = Color(["120a20", "070c20", "1a2644"][band])
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(["54449c", "3a50a8", "7088c8"][band])
	env.ambient_light_energy = 0.72 * Art.shade_scale
	env.glow_enabled = true
	env.glow_intensity = 0.55
	env.glow_hdr_threshold = 1.0
	env.glow_blend_mode = Environment.GLOW_BLEND_MODE_SCREEN
	var w := WorldEnvironment.new()
	w.environment = env
	add_child(w)
	RenderingServer.global_shader_parameter_set("night", 1.0)
	RenderingServer.global_shader_parameter_set("rim_light", [Vector4(0.9, 0.5, 0.25, 0.45), Vector4(0.15, 0.8, 1.0, 0.75), Vector4(0.7, 0.9, 1.0, 0.5)][band])
	_floor(band)
	for t: Vector2i in plan.walls:
		var outer := t.x in [0, Works.W - 1] or t.y in [0, Works.H - 1]
		_put("%s_%d" % ["edge" if outer else "wall", band], t)
	for t: Vector2i in plan.nodes:
		floor_nodes[t] = _put("crate" if plan.nodes[t].t == "crate" else "heap_%d" % band, t, randf() * 30.0)
	_put("stairs", plan.entry + Vector2i(-1, 0), 90)
	_hatch()
	for i in plan.levers.size():
		levers.append(_put("lever", plan.levers[i].t))
	_bulbs()
	if plan.special.x > 0:
		_put("special_%d" % depth, plan.special)
	for b: Dictionary in plan.bots:
		_bot(b)
	for p in [Vector3(4.5, 1.9, 3.0), Vector3(12.5, 1.9, 3.5), Vector3(8.5, 1.9, 7.5), Vector3(3.0, 1.9, 9.5), Vector3(14, 1.9, 9)]:
		var l := OmniLight3D.new()
		l.position = p
		l.light_color = Color(GLOW[band] as String)
		l.light_energy = 1.15
		l.omni_range = 5.5
		l.omni_attenuation = 1.1
		add_child(l)
	hero = Hero.new()
	hero.level = self
	add_child(hero)
	hero.zoom = 10.0
	hero.place_at(Vector2(plan.entry.x + 0.5, plan.entry.y + 0.5))
	hero.actor.hold(Game.held().get("id", ""))
	Game.changed.connect(_on_changed)


func _on_changed(what: String) -> void:
	if what == "bag":
		hero.actor.hold(Game.held().get("id", ""))


func _put(id: String, t: Vector2i, yaw := 0.0) -> Node3D:
	var n := Art.model(id)
	n.position = Vector3(t.x + 0.5, 0, t.y + 0.5)
	n.rotation.y = deg_to_rad(yaw)
	add_child(n)
	return n


func _floor(band: int) -> void:
	var m := ShaderMaterial.new()
	m.shader = preload("res://shaders/ground.gdshader")
	m.set_shader_parameter("grain", Baker.grain_texture())
	var img := Image.create(2, 2, false, Image.FORMAT_RGBA8)
	img.fill(Color(0, 0, 0, 0))
	m.set_shader_parameter("map", ImageTexture.create_from_image(img))
	for i in 3:
		m.set_shader_parameter(["grass", "grass_dark", "grass_light"][i], Color(FLOOR[band][i] as String))
	for cx in 2:
		for cz in 2:
			var q := PlaneMesh.new()
			q.size = Vector2(Works.W * 0.5, Works.H * 0.5)
			var n := MeshInstance3D.new()
			n.mesh = q
			n.material_override = m
			n.position = Vector3((cx + 0.5) * Works.W * 0.5, 0, (cz + 0.5) * Works.H * 0.5)
			add_child(n)
	# Inked tile joints.
	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for x in range(1, Works.W):
		_strip(st, Vector3(x, 0.01, 0.5), Vector3(x, 0.01, Works.H - 0.5))
	for z in range(1, Works.H):
		_strip(st, Vector3(0.5, 0.01, z), Vector3(Works.W - 0.5, 0.01, z))
	var lm := StandardMaterial3D.new()
	lm.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	lm.albedo_color = Color(Color(FLOOR[band][1] as String).darkened(0.55), 0.55)
	lm.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	var j := MeshInstance3D.new()
	j.mesh = st.commit()
	j.material_override = lm
	add_child(j)


func _strip(st: SurfaceTool, a: Vector3, b: Vector3) -> void:
	var s := Vector3(b.z - a.z, 0, a.x - b.x).normalized() * 0.018
	for v: Vector3 in [a - s, a + s, b + s, a - s, b + s, b - s]:
		st.add_vertex(v)


func _hatch() -> void:
	if hatch:
		hatch.queue_free()
	hatch = _put("hatch_open" if plan.open else "hatch_shut", plan.door)


func _bulbs() -> void:
	for b: Node3D in bulbs:
		b.queue_free()
	bulbs.clear()
	# One lamp per circuit, in a row along the top of the hatch wall.
	for i in plan.lamps.size():
		var b := Art.model("bulb_on" if plan.lamps[i] else "bulb_off")
		b.position = Vector3(plan.door.x + 0.5 - 2.6 - (plan.lamps.size() - 1 - i) * 0.62, 1.98, 0.62)
		b.scale = Vector3.ONE * 1.35
		add_child(b)
		bulbs.append(b)


func _bot(b: Dictionary) -> void:
	var n := Art.model("tidy_bot")
	n.scale = Vector3.ONE * 0.78
	n.position = Vector3(b.a.x + 0.5, 0, b.a.y + 0.5)
	add_child(n)
	# What it can see, painted on the floor.
	var m := StandardMaterial3D.new()
	m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	m.cull_mode = BaseMaterial3D.CULL_DISABLED
	m.albedo_color = Color(1.0, 0.72, 0.25, 0.20)
	var c := MeshInstance3D.new()
	c.mesh = _fan_mesh()
	c.material_override = m
	c.position.y = 0.04
	c.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	n.add_child(c)
	bots.append({"node": n, "a": n.position, "b": Vector3(b.b.x + 0.5, 0, b.b.y + 0.5), "to_b": true, "pause": randf() * 1.5, "junk": null, "busy": 0.0, "cone": m})


func _fan_mesh() -> Mesh:
	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for i in 12:
		var a := lerpf(-0.62, 0.62, i / 12.0)
		var b := lerpf(-0.62, 0.62, (i + 1) / 12.0)
		for v: Vector3 in [Vector3.ZERO, Vector3(sin(a), 0, cos(a)) * 3.6, Vector3(sin(b), 0, cos(b)) * 3.6]:
			st.add_vertex(v)
	return st.commit()


func _process(delta: float) -> void:
	if not visible or hero.frozen:
		return
	for b: Dictionary in bots:
		_drive(b, delta)


func _drive(b: Dictionary, delta: float) -> void:
	var n: Node3D = b.node
	var goal: Vector3 = b.b if b.to_b else b.a
	if b.junk:
		goal = b.junk.position
	var d := goal - n.position
	d.y = 0
	var see: Color = Color(0.45, 0.95, 1.0, 0.10) if b.busy > 0.0 or b.junk else Color(1.0, 0.72, 0.25, 0.20)
	(b.cone as StandardMaterial3D).albedo_color = see
	if b.busy > 0.0:
		b.busy -= delta
		n.rotation.y += delta * 3.0
		return
	if b.pause > 0.0:
		b.pause -= delta
	elif d.length() < 0.12:
		if b.junk:
			b.junk.queue_free()
			b.junk = null
			b.busy = 4.0
			Sound.play("bot_happy", -4.0)
		else:
			b.to_b = not b.to_b
			b.pause = 1.1
	else:
		n.position += d.normalized() * delta * (1.5 if b.junk else 1.15)
		n.rotation.y = lerp_angle(n.rotation.y, atan2(d.x, d.z), minf(1.0, delta * 5.0))
	if b.junk or caught:
		return
	var h := hero.position - n.position
	h.y = 0
	var ahead := Vector3(sin(n.rotation.y), 0, cos(n.rotation.y))
	var dist := h.length()
	if dist < 0.75 or dist < 2.7 and ahead.dot(h.normalized()) > 0.81 and _clear(n.position, hero.position):
		_tidied()


func _clear(a: Vector3, b: Vector3) -> bool:
	for i in range(1, 12):
		var p := a.lerp(b, i / 12.0)
		var t := Vector2i(floori(p.x), floori(p.z))
		if plan.walls.has(t) or plan.nodes.has(t):
			return false
	return true


func _tidied() -> void:
	caught = true
	hero.frozen = true
	Sound.play("caught")
	Game.S.energy = maxf(0.0, Game.S.energy - 6.0)
	Game.S.min += 15
	Game.changed.emit("energy")
	await main.ui.blink("You have been tidied")
	hero.place_at(Vector2(plan.entry.x + 0.5, plan.entry.y + 0.5))
	await get_tree().create_timer(0.25).timeout
	hero.frozen = false
	await get_tree().create_timer(1.5).timeout
	caught = false


# Level interface --------------------------------------------------------------

func is_blocked(t: Vector2i) -> bool:
	return plan.blocked(t) or t == plan.entry + Vector2i(-1, 0)


func on_road(_t: Vector2i) -> bool:
	return true


func footstep(_t: Vector2i) -> void:
	Sound.play("step_stone", -14.0, 0.12)


func clamp_look(p: Vector3) -> Vector3:
	return Vector3(clampf(p.x, 6.0, Works.W - 6.0), p.y, clampf(p.z, 4.5, Works.H - 3.5))


func nearby() -> Dictionary:
	var at := Vector2(hero.position.x, hero.position.z)
	for i in plan.levers.size():
		if at.distance_to(Vector2(plan.levers[i].t) + Vector2(0.5, 0.5)) < 1.4:
			var n: Array = plan.levers[i].flips.map(func(x: int) -> String: return str(x + 1))
			return {"kind": "lever", "i": i, "label": "Pull the lever (lamp%s %s)" % ["s" if n.size() > 1 else "", " and ".join(n)]}
	if at.distance_to(Vector2(plan.door) + Vector2(0.5, 0.5)) < 1.6:
		if not plan.open:
			return {"kind": "shut", "label": "Shut. Light every lamp to open it"}
		return {"kind": "down", "label": "Go down to floor %d" % (plan.depth + 1) if plan.depth < Works.LAST else "That is the bottom. Go back up"}
	if plan.special.x > 0 and at.distance_to(Vector2(plan.special) + Vector2(0.5, 0.5)) < 1.6:
		return {"kind": "special", "label": "Open it"}
	if at.distance_to(Vector2(plan.entry) + Vector2(-0.3, 0.5)) < 1.15:
		return {"kind": "up", "label": "Climb back to the valley"}
	return {}


func interact() -> void:
	var n := nearby()
	match n.get("kind", ""):
		"lever":
			plan.pull(n.i)
			Sound.play("lever")
			var h := levers[n.i].find_child("Lever", true, false) as Node3D
			if h:
				var tw := create_tween()
				tw.tween_property(h, "rotation:x", 0.6 if h.rotation.x < 0.0 else -0.6, 0.16)
			_bulbs()
			if plan.open:
				Sound.play("open")
				_hatch()
				Game.xp("exploring", 14 + 3 * Works.band(plan.depth))
				hero.shake = 0.5
		"shut": Sound.play("no", -6.0)
		"down": main.go_deeper()
		"up": main.leave_works()
		"special":
			Sound.play("open")
			main.say("", plan.open_special(Game))


func use() -> void:
	var h := Game.held()
	var t := hero.target()
	hero.face_target()
	if h.is_empty():
		interact()
		return
	if DB.item(h.id).k == "junk":
		_throw(h.id)
		return
	if h.id in ["pick", "axe"] and plan.nodes.has(t):
		hero.actor.strike("hit")
		await get_tree().create_timer(0.16).timeout
		if not Game.spend(3.0, "salvage"):
			return
		var gone := plan.hit(t, Game)
		Sound.play("shatter" if gone else "crack", 0.0, 0.08)
		_burst(t, gone)
		if gone:
			floor_nodes[t].queue_free()
			floor_nodes.erase(t)
		else:
			hero.shake = 0.2
		return
	if DB.item(h.id).k == "tool":
		hero.actor.strike("hit")
		Sound.play("swish", -6.0, 0.1)
		return
	if DB.item(h.id).get("e", 0) > 0:
		main.ask_eat(Game.S.sel)
		return
	interact()


func _burst(t: Vector2i, big: bool) -> void:
	var p := CPUParticles3D.new()
	var b := BoxMesh.new()
	b.size = Vector3.ONE * 0.10
	var m := StandardMaterial3D.new()
	m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	m.albedo_color = Color("d8a868")
	b.material = m
	p.mesh = b
	p.one_shot = true
	p.explosiveness = 0.95
	p.amount = 24 if big else 9
	p.lifetime = 0.65
	p.direction = Vector3.UP
	p.spread = 70.0
	p.initial_velocity_min = 1.5
	p.initial_velocity_max = 4.0
	p.gravity = Vector3(0, -9, 0)
	p.position = Vector3(t.x + 0.5, 0.4, t.y + 0.5)
	add_child(p)
	p.emitting = true
	get_tree().create_timer(1.2).timeout.connect(p.queue_free)


func _throw(id: String) -> void:
	var d := hero.aim_dir()
	var land := hero.tile()
	for i in range(1, 5):
		if plan.walls.has(hero.tile() + d * i) or plan.nodes.has(hero.tile() + d * i):
			break
		land = hero.tile() + d * i
	Game.take_slot(Game.S.sel)
	hero.actor.strike("cast")
	var n := Art.model("item_" + id)
	n.scale = Vector3.ONE * 0.45
	n.position = hero.position + Vector3(0, 1.0, 0)
	add_child(n)
	var goal := Vector3(land.x + 0.5, 0.05, land.y + 0.5)
	var tw := create_tween()
	tw.tween_method(func(k: float) -> void:
		if is_instance_valid(n):
			n.position = (hero.position + Vector3(0, 1.0, 0)).lerp(goal, k) + Vector3(0, sin(k * PI) * 0.9, 0), 0.0, 1.0, 0.45)
	await tw.finished
	Sound.play("clatter")
	var best := {}
	for b: Dictionary in bots:
		if b.junk == null and b.busy <= 0.0 and (b.node as Node3D).position.distance_to(goal) < 8.0 and (best.is_empty() or b.node.position.distance_to(goal) < best.node.position.distance_to(goal)):
			best = b
	if best.is_empty():
		return
	best.junk = n


func give() -> void:
	pass
