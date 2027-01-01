class_name ValleyMap
extends RefCounted
## The valley as plain data: one unit per tile, x to the right, z towards the camera.

const W := 84
const H := 60
## Farm land the player may till and build on.
const FARM := Rect2i(5, 22, 28, 20)
const WOODS := Rect2i(4, 5, 26, 12)

## Footprint rect, door tile (where you stand), and model id.
const BUILDINGS := {
	"cottage": {"rect": Rect2i(15, 17, 4, 3), "door": Vector2i(16, 20)},
	"old_shed": {"rect": Rect2i(8, 17, 4, 3), "door": Vector2i(9, 20)},
	"coop": {"rect": Rect2i(28, 17, 4, 3), "door": Vector2i(29, 20), "needs": "coop"},
	"bakery": {"rect": Rect2i(46, 15, 4, 3), "door": Vector2i(47, 18)},
	"workshop": {"rect": Rect2i(53, 15, 4, 3), "door": Vector2i(54, 18)},
	"forge": {"rect": Rect2i(60, 15, 4, 3), "door": Vector2i(61, 18)},
	"market": {"rect": Rect2i(68, 14, 6, 4), "door": Vector2i(70, 18)},
	"kitchen": {"rect": Rect2i(46, 29, 4, 3), "door": Vector2i(47, 32)},
	"library": {"rect": Rect2i(53, 29, 4, 3), "door": Vector2i(54, 32)},
	"garden": {"rect": Rect2i(60, 29, 4, 3), "door": Vector2i(61, 32)},
	"boathouse": {"rect": Rect2i(38, 43, 4, 3), "door": Vector2i(39, 46)},
	"works": {"rect": Rect2i(69, 4, 5, 3), "door": Vector2i(71, 7)},
}
## Small fixed things you can use. They block their own tile.
const FIXTURES := {
	"bin": Vector2i(20, 21),
	"table": Vector2i(13, 21),
	"well": Vector2i(24, 21),
	"board": Vector2i(53, 24),
	"fountain": Vector2i(57, 24),
	"bench_a": Vector2i(61, 23),
	"bench_b": Vector2i(61, 26),
	"lamp_a": Vector2i(50, 21),
	"lamp_b": Vector2i(65, 21),
	"lamp_c": Vector2i(50, 27),
	"lamp_d": Vector2i(65, 27),
	"lamp_e": Vector2i(38, 24),
}
const MONUMENT := Rect2i(43, 5, 3, 3)
const HILL_SPOT := Vector2i(44, 9)
const JETTY := Rect2i(44, 47, 2, 5)
const RIVER_TOP := 48.5

## Named places for villagers to stand.
const SPOTS := {
	"square_a": Vector2i(55, 23), "square_b": Vector2i(59, 23), "square_c": Vector2i(55, 26), "square_d": Vector2i(59, 26),
	"square_e": Vector2i(57, 27), "square_f": Vector2i(52, 26), "square_g": Vector2i(62, 25), "square_h": Vector2i(57, 22), "square_robot": Vector2i(53, 22),
	"bakery": Vector2i(48, 19), "workshop": Vector2i(55, 19), "forge": Vector2i(62, 19), "market": Vector2i(71, 19),
	"kitchen": Vector2i(48, 33), "library": Vector2i(55, 33), "garden": Vector2i(62, 33), "boathouse": Vector2i(40, 47),
	"jetty": Vector2i(44, 50), "woods": Vector2i(24, 14), "riverside": Vector2i(52, 47), "hill": Vector2i(42, 9),
	"farm_gate": Vector2i(35, 24), "shed": Vector2i(11, 21), "shed_in": Vector2i(10, 20), "orchard": Vector2i(68, 34), "market_side": Vector2i(67, 20),
}
const PLAYER_START := Vector2i(35, 23)
const BED_SPOT := Vector2i(17, 20)
const IVY := [Vector2i(8, 20), Vector2i(9, 20), Vector2i(10, 20), Vector2i(11, 20)]

## Where the tables and stalls go when the square is dressed for a festival. Each takes this tile and the next one east.
const FESTIVE := [Vector2i(51, 23), Vector2i(63, 22), Vector2i(63, 27), Vector2i(52, 27)]
const LANTERNS := [Vector2i(54, 22), Vector2i(60, 21), Vector2i(51, 25), Vector2i(64, 24), Vector2i(56, 28), Vector2i(60, 28), Vector2i(59, 25), Vector2i(55, 25)]

## Path strips as rects.
const PATHS := [
	Rect2i(8, 20, 27, 2), Rect2i(33, 22, 12, 3), Rect2i(43, 19, 32, 3), Rect2i(50, 21, 16, 7), Rect2i(43, 10, 2, 11),
	Rect2i(40, 8, 8, 3), Rect2i(44, 32, 22, 3), Rect2i(57, 27, 2, 6), Rect2i(43, 24, 2, 23), Rect2i(38, 46, 8, 2),
	Rect2i(70, 7, 3, 13), Rect2i(64, 32, 6, 4),
]


static func is_water(x: float, z: float) -> bool:
	return z > RIVER_TOP + 0.7 * sin(x * 0.21) + 0.35 * sin(x * 0.57 + 1.3) and z < 57.0


static func on_jetty(x: float, z: float) -> bool:
	return x >= JETTY.position.x and x < JETTY.end.x and z >= JETTY.position.y and z < JETTY.end.y


static func on_path(t: Vector2i) -> bool:
	for r: Rect2i in PATHS:
		if r.has_point(t):
			return true
	return false


## Permanently solid tiles: buildings, fixtures, water and the edge of the world.
## The farm fence: down the east side and along the south, with a gap where the path to the river leaves.
static func fenced(t: Vector2i) -> bool:
	return t.x == 33 and t.y >= 25 and t.y < 42 or t.y == 42 and t.x >= 5 and t.x < 33 and (t.x < 15 or t.x > 18)


static func solid(t: Vector2i, projects := {}) -> bool:
	if t.x < 3 or t.y < 3 or t.x >= W - 3 or t.y >= 54:
		return true
	if is_water(t.x + 0.5, t.y + 0.5) and not JETTY.has_point(t):
		return true
	for id: String in BUILDINGS:
		var b: Dictionary = BUILDINGS[id]
		if b.has("needs") and not projects.has(b.needs):
			continue
		if (b.rect as Rect2i).has_point(t):
			return true
	if MONUMENT.has_point(t) or fenced(t):
		return true
	return t in FIXTURES.values()


## Free ground where wild things may appear.
static func wild(t: Vector2i) -> bool:
	if solid(t, {"coop": true}) or on_path(t) or t == PLAYER_START:
		return false
	for id: String in BUILDINGS:
		if (BUILDINGS[id].rect as Rect2i).grow(1).has_point(t):
			return false
	if JETTY.grow(1).has_point(t) or MONUMENT.grow(2).has_point(t) or is_water(t.x + 0.5, t.y + 1.5):
		return false
	for s: Vector2i in SPOTS.values():
		if s.distance_squared_to(t) <= 1:
			return false
	return true


static func key(t: Vector2i) -> String:
	return "%d,%d" % [t.x, t.y]


static func unkey(s: String) -> Vector2i:
	var p := s.split(",")
	return Vector2i(int(p[0]), int(p[1]))
