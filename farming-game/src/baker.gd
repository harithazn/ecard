class_name Baker
extends RefCounted
## Folds a model made by MeshKit into one or two meshes that share the world materials.
## Groups whose names are listed in MOVING stay separate so they can be animated.

const MOVING := ["Fan", "Rotor", "Wheel", "LegL", "LegR", "LegBL", "LegBR", "ArmL", "ArmR", "Head", "Handle", "Lever", "Door", "WingL", "WingR", "Smoke", "Bell"]
const PAINT_SHADER := preload("res://shaders/ink_world.gdshader")
const LINE_SHADER := preload("res://shaders/ink_line_world.gdshader")
const GLASS_SHADER := preload("res://shaders/glass.gdshader")

static var _rows := {}


static func row_of(id: String) -> int:
	if _rows.is_empty():
		for k: String in MeshKit.PALETTE:
			_rows[k] = _rows.size()
	return _rows[id]


## Four columns per colour: base + glow, shade + kind, bevel, wear + window flag.
static func palette_image() -> Image:
	var img := Image.create(4, MeshKit.PALETTE.size(), false, Image.FORMAT_RGBA8)
	for id: String in MeshKit.PALETTE:
		var d: Array = MeshKit.PALETTE[id]
		var y := row_of(id)
		var kind: int = {MeshKit.LIQUID: MeshKit.ORGANIC, MeshKit.LEAF: 5}.get(d[0], d[0])
		var glow: float = MeshKit.GLOW.get(id, 1.5) if d[0] == MeshKit.LIQUID else 0.0
		for x in 4:
			var c := Color(d[x + 1] as String)
			c.a = [glow / 2.0, kind / 8.0, 1.0, 1.0 if id == "window_on" else 0.0][x]
			img.set_pixel(x, y, c)
	return img


## Tileable brush noise: broad in red, fine in green.
static func grain_slices(n := 32) -> Array[Image]:
	var out: Array[Image] = []
	var big := _tile_noise(n, [3, 6, 12], [0.55, 0.30, 0.15], 5)
	var fine := _tile_noise(n, [7, 14], [0.65, 0.35], 9)
	for z in n:
		var img := Image.create(n, n, false, Image.FORMAT_RG8)
		for y in n:
			for x in n:
				img.set_pixel(x, y, Color(big[z * n * n + y * n + x], fine[z * n * n + y * n + x], 0))
		out.append(img)
	return out


static func _tile_noise(n: int, freqs: Array, amps: Array, seed_value: int) -> PackedFloat32Array:
	var r := RandomNumberGenerator.new()
	r.seed = seed_value
	var out := PackedFloat32Array()
	out.resize(n * n * n)
	for o in freqs.size():
		var f: int = freqs[o]
		var lat := PackedFloat32Array()
		lat.resize(f * f * f)
		for i in lat.size():
			lat[i] = r.randf()
		for z in n:
			for y in n:
				for x in n:
					var p := Vector3(x, y, z) * f / n
					var i := Vector3i(p.floor())
					var t := p - p.floor()
					t = t * t * (Vector3.ONE * 3.0 - t * 2.0)
					var v := 0.0
					for c in 8:
						var d := Vector3i(c & 1, (c >> 1) & 1, (c >> 2) & 1)
						var q := (i + d) % f
						v += lat[q.z * f * f + q.y * f + q.x] * (t.x if d.x else 1.0 - t.x) * (t.y if d.y else 1.0 - t.y) * (t.z if d.z else 1.0 - t.z)
					out[z * n * n + y * n + x] += v * amps[o]
	return out


static func materials() -> Dictionary:
	var out := {}
	for f: String in ["paint", "line", "glass", "pane"]:
		out[f] = load("res://baked/mat_%s.tres" % f)
	return out


## Hands the palette and the brush noise to the shared paint material. Call once before drawing baked models.
static var _keep := []


static func ready_materials() -> void:
	# Held here for good. If it were released, models would load a fresh copy without these textures.
	var paint: ShaderMaterial = load("res://baked/mat_paint.tres")
	_keep.append(paint)
	paint.set_shader_parameter("palette", ImageTexture.create_from_image(palette_image()))
	paint.set_shader_parameter("grain", grain_texture())


static var _grain: ImageTexture3D


static func grain_texture() -> ImageTexture3D:
	if _grain == null:
		_grain = _make_grain()
	return _grain


static func _make_grain() -> ImageTexture3D:
	var strip: Image = (load("res://baked/grain.png") as Texture2D).get_image()
	strip.decompress()
	var n := strip.get_width()
	var slices: Array[Image] = []
	for z in n:
		var img := strip.get_region(Rect2i(0, z * n, n, n))
		img.convert(Image.FORMAT_RG8)
		slices.append(img)
	# 3D textures need their smaller copies spelled out.
	var all := slices.duplicate()
	var size := n
	var level := slices
	while size > 1:
		size /= 2
		var next: Array[Image] = []
		for z in size:
			var a := level[z * 2].duplicate() as Image
			var b := level[z * 2 + 1].duplicate() as Image
			a.resize(size, size, Image.INTERPOLATE_BILINEAR)
			b.resize(size, size, Image.INTERPOLATE_BILINEAR)
			for y in size:
				for x in size:
					a.set_pixel(x, y, a.get_pixel(x, y).lerp(b.get_pixel(x, y), 0.5))
			next.append(a)
		all.append_array(next)
		level = next
	var t := ImageTexture3D.new()
	t.create(Image.FORMAT_RG8, n, n, n, true, all)
	return t


static func bake(src: Node3D, mats: Dictionary) -> Node3D:
	var root := Node3D.new()
	root.name = src.name
	_fold(src, root, Transform3D.IDENTITY, root, mats)
	return root


static func _fold(n: Node, out: Node3D, xf: Transform3D, owner_node: Node3D, mats: Dictionary) -> void:
	var buf := {"paint": _blank(), "glass": _blank(), "pane": _blank(), "line": _blank()}
	_collect(n, xf, buf, out, owner_node, mats, true)
	var mesh := ArrayMesh.new()
	for part: String in ["paint", "glass", "pane"]:
		var b: Dictionary = buf[part]
		if b.pos.size() == 0:
			continue
		var st := SurfaceTool.new()
		st.begin(Mesh.PRIMITIVE_TRIANGLES)
		st.set_custom_format(0, SurfaceTool.CUSTOM_RGBA_HALF)
		for i in b.pos.size():
			st.set_custom(0, b.loc[i])
			st.set_color(b.col[i])
			st.set_normal(b.nrm[i])
			st.add_vertex(b.pos[i])
		st.index()
		st.commit(mesh, Mesh.ARRAY_FLAG_COMPRESS_ATTRIBUTES)
		mesh.surface_set_material(mesh.get_surface_count() - 1, mats[part])
	_show(mesh, "Mesh", out, owner_node, true)
	# Outlines live in their own node so they can skip the shadow pass, which halves its work.
	mesh = ArrayMesh.new()
	var l: Dictionary = buf.line
	if l.pos.size() > 0:
		var st := SurfaceTool.new()
		st.begin(Mesh.PRIMITIVE_TRIANGLES)
		for i in l.pos.size():
			st.set_color(l.col[i])
			st.set_normal(l.nrm[i])
			st.add_vertex(l.pos[i])
		st.index()
		st.commit(mesh, Mesh.ARRAY_FLAG_COMPRESS_ATTRIBUTES)
		mesh.surface_set_material(mesh.get_surface_count() - 1, mats.line)
	_show(mesh, "Ink", out, owner_node, false)


static func _show(mesh: ArrayMesh, label: String, out: Node3D, owner_node: Node3D, shadow: bool) -> void:
	if mesh.get_surface_count() == 0:
		return
	var mi := MeshInstance3D.new()
	mi.name = label
	mi.mesh = mesh
	if not shadow:
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	out.add_child(mi)
	mi.owner = owner_node


static func _blank() -> Dictionary:
	return {"pos": PackedVector3Array(), "nrm": PackedVector3Array(), "col": PackedColorArray(), "loc": PackedColorArray()}


static func _collect(n: Node, xf: Transform3D, buf: Dictionary, out: Node3D, owner_node: Node3D, mats: Dictionary, top := false) -> void:
	if not top and n is Node3D and _moves(n.name):
		var g := Node3D.new()
		g.name = n.name
		g.transform = xf * (n as Node3D).transform
		out.add_child(g)
		g.owner = owner_node
		_fold(n, g, Transform3D.IDENTITY, owner_node, mats)
		return
	if not top and n is Node3D:
		xf = xf * (n as Node3D).transform
	if n is MeshInstance3D and n.has_meta("mat"):
		_append(n, xf, buf)
	for c: Node in n.get_children():
		_collect(c, xf, buf, out, owner_node, mats)


static func _moves(label: String) -> bool:
	return label.rstrip("0123456789") in MOVING


static func _append(mi: MeshInstance3D, xf: Transform3D, buf: Dictionary) -> void:
	var id: String = mi.get_meta("mat")
	var kind: int = MeshKit.PALETTE[id][0]
	var part: String = ("pane" if id == "pane" else "glass") if kind == MeshKit.GLASS else "paint"
	var nb := xf.basis.inverse().transposed()
	var sway := kind == MeshKit.LEAF
	var row := row_of(id) / 255.0
	var mesh := mi.mesh as ArrayMesh
	for s in mesh.get_surface_count():
		var a := mesh.surface_get_arrays(s)
		var b: Dictionary = buf[part if s == 0 else "line"]
		var pos: PackedVector3Array = a[Mesh.ARRAY_VERTEX]
		var nrm: PackedVector3Array = a[Mesh.ARRAY_NORMAL]
		var col: PackedColorArray = a[Mesh.ARRAY_COLOR]
		var cus: Variant = a[Mesh.ARRAY_CUSTOM0]
		for i in pos.size():
			var p := xf * pos[i]
			b.pos.append(p)
			b.nrm.append((nb * nrm[i]).normalized())
			var lift := clampf(p.y * 0.5, 0.0, 1.0) if sway else 0.0
			if s == 0:
				b.col.append(Color(col[i].r, row, col[i].b, lift))
				b.loc.append(Color(cus[i * 3], cus[i * 3 + 1], cus[i * 3 + 2]))
			else:
				b.col.append(Color(col[i].r, 0, 0, lift))
