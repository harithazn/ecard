extends Node
## Renders every item to a transparent PNG, and optionally exports GLB models.
## godot --path . res://scenes/render_items.tscn -- --size=1200 --out=res://renders/sprites [--sheet=folk] [--only=id,id] [--glb]


func _ready() -> void:
	var opt := {"size": "1200", "out": "res://renders/sprites", "only": "", "mood": "", "sheet": ""}
	var glb := false
	for a in OS.get_cmdline_user_args():
		if a == "--glb":
			glb = true
		elif a.begins_with("--") and "=" in a:
			opt[a.get_slice("=", 0).trim_prefix("--")] = a.get_slice("=", 1)
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(opt.out))
	var only := (opt.only as String).split(",", false)
	for item: Dictionary in Catalog.items():
		if opt.sheet != "" and item.sheet != opt.sheet:
			continue
		if only.size() > 0 and not item.id in only:
			continue
		if glb:
			GlbExport.save(Catalog.build(item), "res://renders/glb/%s.glb" % item.id)
			continue
		var vp := SubViewport.new()
		vp.size = Vector2i.ONE * int(opt.size)
		vp.own_world_3d = true
		vp.transparent_bg = true
		vp.msaa_3d = Viewport.MSAA_4X
		vp.render_target_update_mode = SubViewport.UPDATE_ALWAYS
		add_child(vp)
		vp.add_child(Stage.lights(opt.mood if opt.mood != "" else item.mood))
		var model := Catalog.build(item)
		vp.add_child(model)
		var cam := Camera3D.new()
		vp.add_child(cam)
		Stage.frame(cam, model)
		cam.current = true
		for i in 3:
			await RenderingServer.frame_post_draw
		var err := vp.get_texture().get_image().save_png("%s/%s.png" % [opt.out, item.id])
		print("%s %s" % [item.id, error_string(err)])
		vp.queue_free()
	get_tree().quit()
