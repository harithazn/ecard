class_name ItemData
extends RefCounted

const PATH := "res://data/items.json"


static func load_all() -> Array:
	var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(PATH))
	assert(parsed is Array, "items.json must hold an array")
	return parsed
