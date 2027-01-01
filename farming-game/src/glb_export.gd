class_name GlbExport
extends RefCounted
## Writes an item as a plain GLB (base colours and bevel mask, no custom shaders) for other tools.


static func save(item: Node3D, path: String) -> void:
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(path.get_base_dir()))
	var mats := {}
	for mi: MeshInstance3D in item.find_children("*", "MeshInstance3D", true, false):
		if not mi.has_meta("mat"):
			mi.get_parent().remove_child(mi)
			mi.free()
			continue
		var id: String = mi.get_meta("mat")
		if not mats.has(id):
			var m := StandardMaterial3D.new()
			m.resource_name = id
			m.albedo_color = Color(MeshKit.PALETTE[id][1] as String)
			m.metallic = 0.8 if MeshKit.PALETTE[id][0] == MeshKit.METAL else 0.0
			m.roughness = 0.6
			if MeshKit.PALETTE[id][0] == MeshKit.GLASS:
				m.albedo_color.a = 0.3
				m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
			elif MeshKit.PALETTE[id][0] == MeshKit.LIQUID:
				m.emission_enabled = true
				m.emission = m.albedo_color
			mats[id] = m
		var src := mi.mesh as ArrayMesh
		var arr := src.surface_get_arrays(0)
		arr[Mesh.ARRAY_CUSTOM0] = null
		var out := ArrayMesh.new()
		out.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arr)
		out.surface_set_material(0, mats[id])
		mi.mesh = out
	var doc := GLTFDocument.new()
	var state := GLTFState.new()
	var err := doc.append_from_scene(item, state)
	if err == OK:
		err = doc.write_to_filesystem(state, ProjectSettings.globalize_path(path))
	print("%s %s" % [path, error_string(err)])
	item.free()
