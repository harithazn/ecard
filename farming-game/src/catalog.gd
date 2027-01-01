class_name Catalog
extends RefCounted
## data/catalog.json lists every sheet and item. Each sheet's models live in their own script.

const PATH := "res://data/catalog.json"
const BUILDERS := {
	"tools": preload("res://src/farm_items.gd"),
	"folk": preload("res://src/folk.gd"),
	"crops": preload("res://src/crops.gd"),
	"places": preload("res://src/places.gd"),
}


static func sheets() -> Array:
	var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(PATH))
	assert(parsed is Array, "catalog.json must hold an array of sheets")
	return parsed


## Every item in order, each with its sheet id added.
static func items() -> Array:
	var all := []
	for s: Dictionary in sheets():
		for i: Dictionary in s.items:
			i.sheet = s.id
			i.act_label = s.act_label
			all.append(i)
	return all


static func build(item: Dictionary) -> Node3D:
	var n := Node3D.new()
	n.name = item.id
	var k := MeshKit.new(n, hash(item.id) % 9973)
	BUILDERS[item.sheet].build(item.id, k)
	return n
