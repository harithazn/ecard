extends SceneTree
## Renders the same noon and dusk scenes so the two renderers can be compared.
## Run once plainly and once with --rendering-method gl_compatibility. Optional: -- tag sun shade


func _initialize() -> void:
	var a := OS.get_cmdline_user_args()
	var tag: String = a[0] if a.size() > 0 else RenderingServer.get_current_rendering_method()
	var G := root.get_node("Game")
	var art: GDScript = load("res://src/game/art.gd")
	art.setup()
	if a.size() > 2:
		art.sun_scale = float(a[1])
		art.shade_scale = float(a[2])
	if a.size() > 3:
		art.exposure = float(a[3])
	G.new_game(8, "T", "T", 4)
	G.S.flags = {"robot_awake": true, "found_robot": true}
	G.S.min = 660.0
	var w: Node3D = load("res://src/game/world.gd").new()
	w.main = Node.new()
	root.add_child(w)
	await process_frame
	w.hero.place_at(Vector2(13.5, 23.5))
	w.hero.frozen = true
	for m: float in [660.0, 1130.0]:
		G.S.min = m
		for i in 3:
			await RenderingServer.frame_post_draw
		root.get_texture().get_image().save_png("user://light_%s_%d.png" % [tag, int(m)])
	quit()
