class_name MeshKit
extends RefCounted
## Builds bevelled, ink-outlined parts in code.
## Vertex colour R marks bevels (the shader paints them as highlights), B is a per-part random value.

const PAINT := 0
## Bevel value marking a face that is kept for the outline but never painted.
const HIDDEN := 2.0
const METAL := 1
const WOOD := 2
const ORGANIC := 3
const SOIL := 4
const GLASS := 5
const LIQUID := 6
const LEAF := 7

const INK_SHADER := preload("res://shaders/ink_paint.gdshader")
const LINE_SHADER := preload("res://shaders/ink_line.gdshader")
const GLASS_SHADER := preload("res://shaders/glass.gdshader")

## name: [kind, base, shade, bevel highlight, wear]
const PALETTE := {
	"wood": [WOOD, "b8703a", "5a2440", "ffc77a", "5a2440"],
	"wood_dark": [WOOD, "7d4436", "3a1838", "e89a62", "3a1838"],
	"wood_teal": [WOOD, "2f9a94", "1b3f6b", "9ff2d8", "1b3f6b"],
	"red": [PAINT, "e0332f", "7a1240", "ffb28a", "7a3a3c"],
	"orange": [PAINT, "f5822a", "9c2b3c", "ffe09a", "8a3a34"],
	"yellow": [PAINT, "f7b52c", "b84a2c", "fff0a8", "99482e"],
	"cream": [PAINT, "f0dcb8", "9c6a86", "fffbe6", "b08672"],
	"blue": [PAINT, "2b6fd0", "2a2374", "9fdcff", "6a3c50"],
	"teal": [PAINT, "1fa79a", "153f66", "a8ffe0", "6a4038"],
	"mint": [PAINT, "8ed8b4", "2f6f86", "f0ffe2", "7c8a78"],
	"steel": [METAL, "8d9ab8", "3b3566", "f2f6ff", "a04a34"],
	"iron": [METAL, "4b4a6e", "1d1838", "a9b4e6", "74333a"],
	"brass": [METAL, "e6a32e", "8a3430", "fff2a0", "9a5430"],
	"copper": [METAL, "d4683a", "6c1f40", "ffc89a", "2f9a88"],
	"rubber": [ORGANIC, "35304e", "15102a", "7a76ac", "15102a"],
	"black": [ORGANIC, "221c38", "0c0818", "5a548c", "0c0818"],
	"soil": [SOIL, "633450", "321640", "b0605a", "321640"],
	"soil_rich": [SOIL, "7a3c3a", "3a1634", "e08a58", "3a1634"],
	"turf": [SOIL, "469c54", "1f5a62", "a6dc62", "1c4f62"],
	"stone": [ORGANIC, "83789c", "3e3264", "d9cdf0", "3e3264"],
	"grass": [LEAF, "5fae3c", "15605c", "d8f27a", "15605c"],
	"leaf": [LEAF, "6cc642", "187058", "e6ff8c", "187058"],
	"leaf_dark": [LEAF, "2c8c52", "14405a", "a6ec84", "14405a"],
	"tomato": [ORGANIC, "ea2f2a", "8a1044", "ffa47e", "8a1044"],
	"flesh": [ORGANIC, "ff7350", "c22a3e", "ffd0a0", "c22a3e"],
	"pumpkin": [ORGANIC, "f58a1f", "a82c3a", "ffdc7c", "a82c3a"],
	"cabbage": [LEAF, "9ad25a", "2c7c62", "f2ffb4", "2c7c62"],
	"purple": [LEAF, "9a3fa8", "3c1a70", "f0a6ee", "3c1a70"],
	"seed": [ORGANIC, "ffe0a0", "b8703a", "fffbe0", "b8703a"],
	"board": [PAINT, "1f8a50", "123c50", "b4ff9c", "e6a32e"],
	"hose": [PAINT, "2f9e58", "14405a", "a6ec84", "1f6a50"],
	"pane": [GLASS, "6fe6ee", "6fe6ee", "ffffff", "ffffff"],
	"glass": [GLASS, "7deaf0", "7deaf0", "ffffff", "ffffff"],
	"water": [LIQUID, "62d8ff", "2468c8", "ffffff", "ffffff"],
	"amber_on": [LIQUID, "ffb52e", "ff7a1e", "fff6c0", "ffffff"],
	"white_hot": [LIQUID, "fff0b8", "ffc04a", "ffffff", "ffffff"],
	"cyan_on": [LIQUID, "5ff2ff", "2aa8e8", "ffffff", "ffffff"],
	"window_on": [LIQUID, "ffc35a", "f08a30", "fff3c0", "ffffff"],
	"moon_on": [LIQUID, "a8f0ea", "5aa8e0", "ffffff", "ffffff"],
	"shell": [PAINT, "e6edf8", "8f92cc", "ffffff", "b9bfe0"],
	"enamel": [PAINT, "86cdb6", "2f6a86", "efffe6", "b06a48"],
	"card": [PAINT, "c98d55", "7a3f48", "ffd9a0", "a86e48"],
	"cloth_blue": [ORGANIC, "3f5fb0", "221f60", "9ab8ff", "221f60"],
	"cloth_grey": [ORGANIC, "6a6f96", "2f2a58", "b9c2ee", "2f2a58"],
	"cloth_red": [ORGANIC, "cf3a3c", "661440", "ff9a80", "661440"],
	"cloth_green": [ORGANIC, "4f8f5a", "1b4658", "b6e690", "1b4658"],
	"cloth_cream": [ORGANIC, "eedcb8", "9a6a8c", "fffbe8", "9a6a8c"],
	"cloth_plum": [ORGANIC, "7c3f86", "33185c", "d790d8", "33185c"],
	"cloth_gold": [ORGANIC, "e0a034", "86402e", "ffe59a", "86402e"],
	"leather": [ORGANIC, "7a4630", "371733", "d08a5a", "371733"],
	"skin_light": [ORGANIC, "efb48a", "a8506a", "ffe0c0", "a8506a"],
	"skin_tan": [ORGANIC, "c98558", "7a3450", "ffc798", "7a3450"],
	"skin_brown": [ORGANIC, "94583c", "4c1f40", "d8966a", "4c1f40"],
	"skin_deep": [ORGANIC, "65392f", "2c1236", "b06c52", "2c1236"],
	"hair_dark": [ORGANIC, "3a2540", "150a22", "7c5a8a", "150a22"],
	"hair_grey": [ORGANIC, "b9b4cc", "5a4f80", "f6f4ff", "5a4f80"],
	"hair_rust": [ORGANIC, "a8482a", "4e1638", "f09a5a", "4e1638"],
	"crust": [ORGANIC, "d58a3c", "7c3230", "ffdc90", "7c3230"],
	"tomato_purple": [ORGANIC, "7a2c86", "30124e", "e08ae0", "30124e"],
	"carrot": [ORGANIC, "f07a24", "a02c3c", "ffce80", "a02c3c"],
	"potato": [ORGANIC, "5563b8", "282364", "a8b8ff", "282364"],
	"apple": [ORGANIC, "b8d83c", "3f7f48", "fbffa0", "3f7f48"],
	"petal": [LEAF, "ffb820", "d2521e", "fff08a", "d2521e"],
	"petal_pink": [LEAF, "f06a9a", "8a2468", "ffd0e0", "8a2468"],
	"husk": [LEAF, "b8c860", "4a7a4c", "f6ffb0", "4a7a4c"],
	"pond": [SOIL, "2486ba", "1c3f86", "9aeaff", "1c3f86"],
	"tile": [SOIL, "4a4f7c", "26224e", "8f9ad0", "26224e"],
	"brick": [SOIL, "a8503e", "5a1f3c", "f09a6a", "5a1f3c"],
	"plaster": [SOIL, "e2bf94", "a8708a", "fff0cc", "a8708a"],
	"bronze": [METAL, "b07a3c", "4e2440", "ffe09a", "3f8f7c"],
	"granite": [SOIL, "8a83a8", "443a6c", "dcd4f4", "443a6c"],
	"moss": [LEAF, "6a9a3c", "1f5a4c", "d2ec7c", "1f5a4c"],
	"leaf_gold": [LEAF, "f0a028", "9c3a2c", "ffe68a", "9c3a2c"],
	"leaf_red": [LEAF, "dc4a2c", "74204a", "ffa868", "74204a"],
	"leaf_pine": [LEAF, "1f7a5c", "12305a", "7cd6a0", "12305a"],
	"blossom": [LEAF, "ffb3cc", "b8508c", "fff0f4", "b8508c"],
	"soil_wet": [SOIL, "4a2434", "1e0e26", "8a4a56", "1e0e26"],
	"green_tin": [PAINT, "4d8f5e", "1b4658", "b6e690", "9a5430"],
	"snow": [ORGANIC, "e6ecff", "8c98e0", "ffffff", "8c98e0"],
	"cloth_navy": [ORGANIC, "2c3b78", "18164a", "7c94e0", "18164a"],
	"cloth_teal": [ORGANIC, "2a8f94", "17385e", "90ece0", "17385e"],
	"roof_slate": [WOOD, "5a6494", "2a2658", "b4c0f0", "2a2658"],
	"roof_moss": [WOOD, "5f8a4a", "1f4a50", "c2e48a", "1f4a50"],
	"fur": [ORGANIC, "f2e6d0", "a07a90", "ffffff", "a07a90"],
	"lens_off": [ORGANIC, "54405a", "241634", "a88aa8", "241634"],
	"lens_red": [ORGANIC, "7a1c34", "3a0c2c", "ff8a7a", "3a0c2c"],
	"lens_green": [ORGANIC, "1c5a4c", "0c2a38", "7ae8b0", "0c2a38"],
}

## Emission strength for LIQUID colours that are not full-strength lamps.
const GLOW := {"water": 0.55, "cyan_on": 0.9, "window_on": 0.75, "moon_on": 0.22}

static var _mats := {}
static var _line: ShaderMaterial

var root: Node3D
## When set, every part uses this colour. Used for statues.
var cast_in := ""
## In the game world: no display stand under the model.
var bare := false
## Build figures in a straight pose with their limbs in separate groups.
var rig := false
var rng := RandomNumberGenerator.new()
var _pos: PackedVector3Array
var _nrm: PackedVector3Array
var _edge: PackedFloat32Array


func _init(target: Node3D, rng_seed := 7) -> void:
	root = target
	rng.seed = rng_seed


static func material(id: String) -> ShaderMaterial:
	if _mats.has(id):
		return _mats[id]
	var def: Array = PALETTE[id]
	var m := ShaderMaterial.new()
	if def[0] == GLASS:
		m.shader = GLASS_SHADER
		m.set_shader_parameter("tint", Color(def[1] as String))
		if id == "pane":
			m.set_shader_parameter("body", 0.34)
	else:
		m.shader = INK_SHADER
		m.set_shader_parameter("kind", {LIQUID: ORGANIC, LEAF: 5}.get(def[0], def[0]))
		m.set_shader_parameter("base", Color(def[1] as String))
		m.set_shader_parameter("shade", Color(def[2] as String))
		m.set_shader_parameter("edge", Color(def[3] as String))
		m.set_shader_parameter("wear", Color(def[4] as String))
		if def[0] == LIQUID:
			m.set_shader_parameter("glow", GLOW.get(id, 1.5))
	_mats[id] = m
	return m


static func line_material() -> ShaderMaterial:
	if _line == null:
		_line = ShaderMaterial.new()
		_line.shader = LINE_SHADER
	return _line


static func at(pos := Vector3.ZERO, rot_deg := Vector3.ZERO) -> Transform3D:
	return Transform3D(Basis.from_euler(rot_deg * PI / 180.0), pos)


## Transform whose Y axis runs from a to b, centred between them.
static func between(a: Vector3, b: Vector3) -> Transform3D:
	var y := (b - a).normalized()
	var ref := Vector3.FORWARD if absf(y.z) < 0.9 else Vector3.RIGHT
	var x := ref.cross(y).normalized()
	return Transform3D(Basis(x, y, x.cross(y)), (a + b) * 0.5)


func group(pos := Vector3.ZERO, rot_deg := Vector3.ZERO, label := "Group") -> MeshKit:
	var n := Node3D.new()
	n.name = label
	n.transform = at(pos, rot_deg)
	root.add_child(n)
	var k := MeshKit.new(n, rng.randi())
	k.cast_in = cast_in
	k.bare = bare
	k.rig = rig
	return k


func _tri(a: Vector3, b: Vector3, c: Vector3, na: Vector3, nb: Vector3, nc: Vector3, e: float) -> void:
	var face := (c - a).cross(b - a)
	if face.length_squared() < 1e-14:
		return
	if face.dot(na + nb + nc) < 0.0:
		_pos.append_array([a, c, b])
		_nrm.append_array([na, nc, nb])
	else:
		_pos.append_array([a, b, c])
		_nrm.append_array([na, nb, nc])
	_edge.append_array([e, e, e])


func _quad(a: Vector3, b: Vector3, c: Vector3, d: Vector3, n: Vector3, e: float) -> void:
	_tri(a, b, c, n, n, n, e)
	_tri(a, c, d, n, n, n, e)


func _commit(id: String, xf: Transform3D, stretch: Vector3, line := 1.0, wonk := 0.0) -> MeshInstance3D:
	if cast_in != "":
		id = cast_in
	var rand := rng.randf()
	var phase := Vector3(rng.randf(), rng.randf(), rng.randf()) * TAU
	var is_glass: bool = PALETTE[id][0] == GLASS
	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	st.set_custom_format(0, SurfaceTool.CUSTOM_RGB_FLOAT)
	var nb := xf.basis.inverse().transposed()
	var smooth := {}
	var out := PackedVector3Array()
	out.resize(_pos.size())
	for i in _pos.size():
		var p := _pos[i]
		if wonk > 0.0:
			p += Vector3(sin(p.y * 5.0 + phase.x), sin(p.x * 5.0 + phase.y), sin(p.y * 4.0 + phase.z)) * wonk
		out[i] = xf * p
	for i in _pos.size():
		if _edge[i] == HIDDEN:
			continue
		st.set_custom(0, Color(_pos[i].x * stretch.x, _pos[i].y * stretch.y, _pos[i].z * stretch.z))
		st.set_color(Color(_edge[i], 0.0, rand))
		st.set_normal((nb * _nrm[i]).normalized())
		st.add_vertex(out[i])
	var mesh := st.commit()
	mesh.surface_set_material(0, material(id))

	if line > 0.0 and not is_glass:
		for i in range(0, out.size(), 3):
			var f := (out[i + 2] - out[i]).cross(out[i + 1] - out[i]).normalized()
			for j in 3:
				var key := Vector3i((out[i + j] * 4000.0).round())
				smooth[key] = smooth.get(key, Vector3.ZERO) + f
		var ol := SurfaceTool.new()
		ol.begin(Mesh.PRIMITIVE_TRIANGLES)
		for v in out:
			var n: Vector3 = smooth[Vector3i((v * 4000.0).round())]
			ol.set_color(Color(line, 0, 0))
			ol.set_normal(n.normalized() if n.length() > 1e-4 else Vector3.UP)
			ol.add_vertex(v)
		ol.commit(mesh)
		mesh.surface_set_material(1, line_material())

	var mi := MeshInstance3D.new()
	mi.mesh = mesh
	mi.name = "%s_%d" % [id, root.get_child_count()]
	mi.set_meta("mat", id)
	if is_glass or PALETTE[id][0] == LIQUID:
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	root.add_child(mi)
	_pos.clear()
	_nrm.clear()
	_edge.clear()
	return mi


static func _inset(poly: PackedVector2Array, d: float) -> PackedVector2Array:
	var n := poly.size()
	var r := PackedVector2Array()
	for i in n:
		var e0 := (poly[i] - poly[(i + n - 1) % n]).normalized()
		var e1 := (poly[(i + 1) % n] - poly[i]).normalized()
		var n0 := Vector2(-e0.y, e0.x)
		var n1 := Vector2(-e1.y, e1.x)
		var m := (n0 + n1).normalized()
		r.append(poly[i] + m * d / maxf(0.35, m.dot(n0)))
	return r


## Extrudes an XY polygon along Z, centred, with bevelled rims. corner_mask marks edges drawn as bevels.
func prism(poly: PackedVector2Array, depth: float, bevel: float, id: String, xf := Transform3D.IDENTITY, corner_mask := PackedByteArray(), stretch := Vector3.ONE, line := 1.0, wonk := 0.0) -> MeshInstance3D:
	if Geometry2D.is_polygon_clockwise(poly):
		poly = poly.duplicate()
		poly.reverse()
	var inner := _inset(poly, bevel)
	var h := depth * 0.5
	var n := poly.size()
	for i in n:
		var j := (i + 1) % n
		var a := poly[i]
		var b := poly[j]
		var d := (b - a).normalized()
		var out := Vector3(d.y, -d.x, 0)
		var e := 1.0 if corner_mask.size() == n and corner_mask[i] else 0.0
		_quad(Vector3(a.x, a.y, h - bevel), Vector3(b.x, b.y, h - bevel), Vector3(b.x, b.y, -h + bevel), Vector3(a.x, a.y, -h + bevel), out, e)
		for s: float in [1.0, -1.0]:
			_quad(Vector3(a.x, a.y, s * (h - bevel)), Vector3(b.x, b.y, s * (h - bevel)), Vector3(inner[j].x, inner[j].y, s * h), Vector3(inner[i].x, inner[i].y, s * h), (out + Vector3(0, 0, s)).normalized(), 1.0)
	var idx := Geometry2D.triangulate_polygon(inner)
	for s: float in [1.0, -1.0]:
		var nz := Vector3(0, 0, s)
		for t in range(0, idx.size(), 3):
			var p0 := inner[idx[t]]
			var p1 := inner[idx[t + 1]]
			var p2 := inner[idx[t + 2]]
			_tri(Vector3(p0.x, p0.y, s * h), Vector3(p1.x, p1.y, s * h), Vector3(p2.x, p2.y, s * h), nz, nz, nz, 0.0)
	return _commit(id, xf, stretch, line, wonk)


func box(size: Vector3, id: String, xf := Transform3D.IDENTITY, bevel := 0.02, line := 1.0, wonk := 0.0) -> MeshInstance3D:
	var b := minf(bevel, minf(size.x, minf(size.y, size.z)) * 0.3)
	var x := size.x * 0.5
	var y := size.y * 0.5
	var poly := PackedVector2Array([Vector2(-x + b, -y), Vector2(x - b, -y), Vector2(x, -y + b), Vector2(x, y - b), Vector2(x - b, y), Vector2(-x + b, y), Vector2(-x, y - b), Vector2(-x, -y + b)])
	var stretch := Vector3.ONE
	var axis := size.max_axis_index()
	stretch[axis] = 0.22
	return prism(poly, size.z, b, id, xf, PackedByteArray([0, 1, 0, 1, 0, 1, 0, 1]), stretch, line, wonk)


## Square timber running from a to b.
func beam(a: Vector3, b: Vector3, w: float, d: float, id: String, bevel := 0.015, wonk := 0.004) -> MeshInstance3D:
	return box(Vector3(w, a.distance_to(b), d), id, between(a, b), bevel, 1.0, wonk)


## Revolves (radius, y) points around Y. Sharp profile corners get a painted bevel.
func lathe(profile: Array, id: String, xf := Transform3D.IDENTITY, segs := 28, bevel := 0.012, line := 1.0, squash := Vector2.ONE) -> MeshInstance3D:
	var pts := PackedVector2Array()
	var flag := PackedFloat32Array()
	var n := profile.size()
	for i in n:
		var p: Vector2 = profile[i]
		if i > 0 and i < n - 1:
			var d0: Vector2 = profile[i] - profile[i - 1]
			var d1: Vector2 = profile[i + 1] - profile[i]
			if absf(d0.angle_to(d1)) > 0.55:
				var b := minf(bevel, minf(d0.length(), d1.length()) * 0.4)
				pts.append(p - d0.normalized() * b)
				flag.append(1.0)
				pts.append(p + d1.normalized() * b)
				flag.append(0.0)
				continue
		pts.append(p)
		flag.append(0.0)
	var m := pts.size()
	var sn: Array[Vector2] = []
	for i in m - 1:
		var d := (pts[i + 1] - pts[i]).normalized()
		sn.append(Vector2(d.y, -d.x))
	for i in m - 1:
		var n0 := sn[i]
		var n1 := sn[i]
		if i > 0 and absf(sn[i - 1].angle_to(sn[i])) < 0.5:
			n0 = (sn[i - 1] + sn[i]).normalized()
		if i < m - 2 and absf(sn[i + 1].angle_to(sn[i])) < 0.5:
			n1 = (sn[i + 1] + sn[i]).normalized()
		for s in segs:
			var a0 := TAU * s / segs
			var a1 := TAU * ((s + 1) % segs) / segs
			var c0 := Vector3(cos(a0) * squash.x, 1, sin(a0) * squash.y)
			var c1 := Vector3(cos(a1) * squash.x, 1, sin(a1) * squash.y)
			var p00 := Vector3(pts[i].x, pts[i].y, pts[i].x) * c0
			var p01 := Vector3(pts[i].x, pts[i].y, pts[i].x) * c1
			var p10 := Vector3(pts[i + 1].x, pts[i + 1].y, pts[i + 1].x) * c0
			var p11 := Vector3(pts[i + 1].x, pts[i + 1].y, pts[i + 1].x) * c1
			var v00 := Vector3(n0.x * cos(a0), n0.y, n0.x * sin(a0))
			var v01 := Vector3(n0.x * cos(a1), n0.y, n0.x * sin(a1))
			var v10 := Vector3(n1.x * cos(a0), n1.y, n1.x * sin(a0))
			var v11 := Vector3(n1.x * cos(a1), n1.y, n1.x * sin(a1))
			_tri(p00, p01, p11, v00, v01, v11, flag[i])
			_tri(p00, p11, p10, v00, v11, v10, flag[i])
	return _commit(id, xf, Vector3(1, 0.5, 1), line)


func cyl(r: float, h: float, id: String, xf := Transform3D.IDENTITY, segs := 24, bevel := 0.012) -> MeshInstance3D:
	return lathe([Vector2(0, -h * 0.5), Vector2(r, -h * 0.5), Vector2(r, h * 0.5), Vector2(0, h * 0.5)], id, xf, segs, bevel)


func ball(r: Vector3, id: String, xf := Transform3D.IDENTITY, lumps := 0, depth := 0.0, line := 1.0) -> MeshInstance3D:
	# Small balls (seeds, rivets, berries) do not need many faces.
	var big := maxf(r.x, maxf(r.y, r.z))
	var rings := 5 if big < 0.03 else (7 if big < 0.065 else (9 if big < 0.12 else 12))
	var segs := 8 if big < 0.03 else (12 if big < 0.065 else (16 if big < 0.12 else 24))
	if lumps > 0:
		rings = maxi(rings, 9)
		segs = maxi(segs, lumps * 4 if lumps * 4 > 16 else 16)
	var f := func(i: int, s: int) -> Vector3:
		var v := -PI * 0.5 + PI * i / rings
		var a := TAU * (s % segs) / segs
		var k := 1.0 - depth * (0.5 + 0.5 * cos(a * lumps)) * cos(v) if lumps > 0 else 1.0
		return Vector3(cos(v) * cos(a) * k, sin(v), cos(v) * sin(a) * k) * r
	for i in rings:
		for s in segs:
			var a: Vector3 = f.call(i, s)
			var b: Vector3 = f.call(i, s + 1)
			var c: Vector3 = f.call(i + 1, s + 1)
			var d: Vector3 = f.call(i + 1, s)
			var inv := Vector3.ONE / (r * r)
			_tri(a, b, c, (a * inv).normalized(), (b * inv).normalized(), (c * inv).normalized(), 0.0)
			_tri(a, c, d, (a * inv).normalized(), (c * inv).normalized(), (d * inv).normalized(), 0.0)
	return _commit(id, xf, Vector3.ONE, line)


func rock(r: float, pos: Vector3, id := "stone") -> MeshInstance3D:
	var n := 7
	var poly := PackedVector2Array()
	for i in n:
		poly.append(Vector2.from_angle(TAU * i / n) * r * rng.randf_range(0.75, 1.1))
	return prism(poly, r * 1.1, r * 0.3, id, at(pos, Vector3(90 + rng.randf_range(-12, 12), rng.randf_range(0, 360), 0)), PackedByteArray(), Vector3.ONE, 0.8)


static func smooth_path(pts: Array, steps := 6, closed := false) -> PackedVector3Array:
	var r := PackedVector3Array()
	var n := pts.size()
	var last := n if closed else n - 1
	for i in last:
		var p0: Vector3 = pts[(i - 1 + n) % n] if closed else pts[maxi(i - 1, 0)]
		var p1: Vector3 = pts[i]
		var p2: Vector3 = pts[(i + 1) % n]
		var p3: Vector3 = pts[(i + 2) % n] if closed else pts[mini(i + 2, n - 1)]
		for s in steps:
			r.append(p1.cubic_interpolate(p2, p0, p3, float(s) / steps))
	if not closed:
		r.append(pts[n - 1])
	return r


## Round tube along a path. taper scales the radius from the first point to the last.
func tube(path: PackedVector3Array, radius: float, id: String, taper := 1.0, segs := 10, closed := false, line := 1.0) -> MeshInstance3D:
	var n := path.size()
	var rings: Array[PackedVector3Array] = []
	var norms: Array[PackedVector3Array] = []
	var tan0 := (path[1] - path[0]).normalized()
	var side := tan0.cross(Vector3.UP if absf(tan0.y) < 0.9 else Vector3.RIGHT).normalized()
	for i in n:
		var prev := path[(i - 1 + n) % n] if closed or i > 0 else path[0]
		var next := path[(i + 1) % n] if closed or i < n - 1 else path[n - 1]
		var t := (next - prev).normalized()
		side = (side - t * side.dot(t)).normalized()
		var up := t.cross(side)
		var r := radius * lerpf(1.0, taper, float(i) / maxf(1, n - 1))
		var ring := PackedVector3Array()
		var nn := PackedVector3Array()
		for s in segs:
			var a := TAU * s / segs
			var d := side * cos(a) + up * sin(a)
			nn.append(d)
			ring.append(path[i] + d * r)
		rings.append(ring)
		norms.append(nn)
	for i in (n if closed else n - 1):
		var j := (i + 1) % n
		for s in segs:
			var q := (s + 1) % segs
			_tri(rings[i][s], rings[i][q], rings[j][q], norms[i][s], norms[i][q], norms[j][q], 0.0)
			_tri(rings[i][s], rings[j][q], rings[j][s], norms[i][s], norms[j][q], norms[j][s], 0.0)
	if not closed:
		for e in [0, n - 1]:
			var dir := (path[0] - path[1]).normalized() if e == 0 else (path[n - 1] - path[n - 2]).normalized()
			for s in segs:
				_tri(path[e], rings[e][s], rings[e][(s + 1) % segs], dir, dir, dir, 0.0)
	return _commit(id, Transform3D.IDENTITY, Vector3.ONE, line)


func rod(a: Vector3, b: Vector3, r: float, id: String, taper := 1.0, line := 1.0) -> MeshInstance3D:
	return tube(PackedVector3Array([a, b]), r, id, taper, 10, false, line)


func ring(r: float, thick: float, id: String, xf := Transform3D.IDENTITY, segs := 32, line := 1.0) -> MeshInstance3D:
	var p := PackedVector3Array()
	for i in segs:
		var a := TAU * i / segs
		p.append(xf * Vector3(cos(a) * r, 0, sin(a) * r))
	return tube(p, thick, id, 1.0, 10, true, line)


## Solid leaf along a path, widest at belly (0..1).
func leaf(path: PackedVector3Array, width: float, id: String, belly := 0.45, up := Vector3.UP, line := 0.8) -> MeshInstance3D:
	var n := path.size()
	var rows := []
	for i in n:
		var t := float(i) / (n - 1)
		var w := width * (sin(PI * pow(t, log(0.5) / log(belly))) * 0.96 + 0.04 * (1.0 - t))
		var d := (path[mini(i + 1, n - 1)] - path[maxi(i - 1, 0)]).normalized()
		var s := d.cross(up)
		s = s.normalized() if s.length() > 0.05 else Vector3.RIGHT
		var u := s.cross(d)
		rows.append([path[i] - s * w + u * w * 0.28, path[i] + u * 0.004, path[i] + s * w + u * w * 0.28, path[i] - u * (0.008 + w * 0.12), u, s])
	for i in n - 1:
		var a: Array = rows[i]
		var b: Array = rows[i + 1]
		var nl: Vector3 = (a[4] + a[5] * 0.35).normalized()
		var nr: Vector3 = (a[4] - a[5] * 0.35).normalized()
		_quad(a[0], a[1], b[1], b[0], nl, 0.55)
		_quad(a[1], a[2], b[2], b[1], nr, 0.0)
		# From the game camera you never see under a leaf that lies flat, only under upright ones.
		var under := HIDDEN if bare and (path[n - 1] - path[0]).normalized().y < 0.30 and up.y > 0.9 else 0.0
		_quad(a[0], a[3], b[3], b[0], (-a[4] - a[5]).normalized(), under)
		_quad(a[3], a[2], b[2], b[3], (-a[4] + a[5]).normalized(), under)
	return _commit(id, Transform3D.IDENTITY, Vector3.ONE, line)


func blade(from: Vector3, dir: Vector3, length: float, width: float, droop: float, id: String, belly := 0.45, line := 0.8) -> void:
	var p := PackedVector3Array()
	# In the game world leaves are small on screen, so four points are plenty.
	var steps := 3 if bare else 6
	for i in steps + 1:
		var t := float(i) / steps
		p.append(from + dir.normalized() * length * t + Vector3.DOWN * droop * t * t)
	leaf(p, width, id, belly, Vector3.UP, line)


func tuft(pos: Vector3, h: float, count := 7, id := "grass") -> void:
	for i in count:
		var a := TAU * i / count + rng.randf() * 0.7
		var lean := rng.randf_range(0.15, 0.75)
		blade(pos, Vector3(cos(a) * lean, 1, sin(a) * lean), h * rng.randf_range(0.65, 1.1), h * 0.11, h * lean * 0.4, id, 0.35, 0.8 if h > 0.1 else 0.2)


func sprout(pos: Vector3, h: float, pairs := 2, id := "leaf") -> void:
	rod(pos, pos + Vector3(0, h, 0), h * 0.06, "leaf_dark", 0.6, 0.7)
	for i in pairs:
		var y := h * (1.0 - 0.38 * i)
		var a := rng.randf() * TAU
		for s in 2:
			var ang := a + s * PI
			blade(pos + Vector3(0, y, 0), Vector3(cos(ang), 0.75, sin(ang)), h * (0.62 + 0.2 * i), h * 0.19, h * 0.25, id)


func lettuce(pos: Vector3, r: float, id := "leaf", heart := "cabbage") -> void:
	for layer in 3:
		var count: int = [8, 7, 5][layer]
		for i in count:
			var a := TAU * i / count + layer * 0.5 + rng.randf() * 0.2
			var rise: float = [0.45, 1.1, 2.4][layer]
			var l: float = r * [1.0, 0.95, 0.85][layer]
			blade(pos + Vector3(0, r * 0.08, 0), Vector3(cos(a), rise, sin(a)), l, l * 0.34, l * 0.22, id if layer < 2 else heart, 0.62)


func drop(pos: Vector3, r: float, dir := Vector3.DOWN) -> void:
	lathe([Vector2(0, -r), Vector2(r * 0.6, -r * 0.75), Vector2(r * 0.85, -r * 0.1), Vector2(r * 0.5, r * 0.8), Vector2(0, r * 2.1)], "water", Transform3D(between(Vector3.ZERO, -dir).basis, pos), 10, 0.0, 0.7)


## Irregular patch of ground the item stands on.
func plinth(r: Vector2, tufts := 8, turf := "turf") -> void:
	if bare:
		return
	var n := 26
	var poly := PackedVector2Array()
	var wob := rng.randf() * TAU
	for i in n:
		var a := TAU * i / n
		var k := 1.0 + 0.05 * sin(a * 3.0 + wob) + rng.randf_range(-0.045, 0.045)
		poly.append(Vector2(cos(a) * r.x, sin(a) * r.y) * k)
	prism(poly, 0.22, 0.03, "soil", at(Vector3(0, -0.11, 0), Vector3(-90, 0, 0)), PackedByteArray(), Vector3.ONE, 1.5)
	for i in 4:
		var a := TAU * (i + 0.15) / 4 + rng.randf_range(-0.3, 0.3)
		var size := rng.randf_range(0.34, 0.46)
		var mid := Vector2(cos(a) * r.x, sin(a) * r.y) * (0.90 - size)
		var mat := PackedVector2Array()
		for j in 52:
			var b := TAU * (j + rng.randf_range(-0.2, 0.2)) / 52
			var reach := rng.randf_range(0.98, 1.12) if j % 2 == 0 else rng.randf_range(0.84, 0.92)
			mat.append(mid + Vector2(cos(b) * r.x, sin(b) * r.y) * size * reach * (1.0 + 0.08 * sin(b * 3.0 + wob + i)))
		prism(mat, 0.03, 0.006, turf, at(Vector3(0, 0.0 + i * 0.002, 0), Vector3(-90, 0, 0)), PackedByteArray(), Vector3.ONE, 0.6)
		if turf != "turf":
			continue
		for j in 3:
			var q := mid + Vector2(rng.randf_range(-1, 1) * r.x, rng.randf_range(-1, 1) * r.y) * size * 0.6
			tuft(Vector3(q.x, 0.01, -q.y), rng.randf_range(0.05, 0.09), 4)
	for i in tufts:
		var a := TAU * i / tufts + rng.randf_range(-0.25, 0.25)
		var p := Vector3(cos(a) * r.x, 0, sin(a) * r.y) * rng.randf_range(0.86, 0.94)
		if rng.randf() < 0.3:
			rock(rng.randf_range(0.05, 0.09), p + Vector3(0, 0.02, 0))
		else:
			tuft(p, rng.randf_range(0.13, 0.22), 6)
	for i in 9:
		var a := rng.randf() * TAU
		var q := rng.randf_range(0.35, 0.8)
		rock(rng.randf_range(0.018, 0.04), Vector3(cos(a) * r.x * q, 0.005, sin(a) * r.y * q), "soil_rich")


## Man-made floor for indoor pieces: a slab of square tiles.
func slab(w: float, d: float, id := "tile", step := 0.5) -> void:
	if bare:
		return
	box(Vector3(w, 0.16, d), "iron", at(Vector3(0, -0.11, 0)), 0.03, 1.5)
	var nx := int(round(w / step))
	var nz := int(round(d / step))
	for x in nx:
		for z in nz:
			box(Vector3(w / nx - 0.02, 0.05, d / nz - 0.02), id, at(Vector3((x + 0.5) * w / nx - w * 0.5, -0.02 + rng.randf_range(-0.006, 0.006), (z + 0.5) * d / nz - d * 0.5)), 0.014, 0.5)


func light(pos: Vector3, colour: String, energy: float, reach: float) -> OmniLight3D:
	var l := OmniLight3D.new()
	l.position = pos
	l.light_color = Color(colour)
	l.light_energy = energy
	l.omni_range = reach
	l.omni_attenuation = 1.1
	root.add_child(l)
	return l


func fruit(r: float, id: String, pos: Vector3, lumps := 5, calyx := true) -> void:
	ball(Vector3(r, r * 0.88, r), id, at(pos, Vector3(rng.randf_range(-10, 10), rng.randf() * 360, rng.randf_range(-10, 10))), lumps, 0.10)
	if calyx:
		for i in 5:
			var a := TAU * i / 5 + rng.randf()
			blade(pos + Vector3(0, r * 0.76, 0), Vector3(cos(a), 0.35, sin(a)), r * 0.62, r * 0.14, r * 0.2, "leaf_dark", 0.45, 0.5)


func flower(pos: Vector3, h: float, id: String, petals := 7, size := 0.05) -> void:
	rod(pos, pos + Vector3(0, h, 0), 0.008, "leaf_dark", 0.8, 0.5)
	blade(pos + Vector3(0, h * 0.35, 0), Vector3(1, 1, 0.3), h * 0.4, h * 0.07, h * 0.1, "leaf", 0.45, 0.5)
	for i in petals:
		var a := TAU * i / petals
		blade(pos + Vector3(0, h, 0), Vector3(cos(a), 0.45, sin(a)), size * 1.5, size * 0.42, size * 0.3, id, 0.6, 0.5)
	ball(Vector3.ONE * size * 0.42, "yellow", at(pos + Vector3(0, h + size * 0.15, 0)), 0, 0, 0.5)
