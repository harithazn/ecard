extends Node
## Music and sound effects. Missing files are simply silent.

var players: Array[AudioStreamPlayer] = []
var music_a := AudioStreamPlayer.new()
var music_b := AudioStreamPlayer.new()
var rain := AudioStreamPlayer.new()
var track := ""
var cache := {}

signal played(id: String, db: float, pitch: float)
var music_volume := 0.7
var sound_volume := 0.8


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	for i in 10:
		var p := AudioStreamPlayer.new()
		add_child(p)
		players.append(p)
	for m: AudioStreamPlayer in [music_a, music_b, rain]:
		m.volume_db = -60.0
		add_child(m)


func _stream(id: String) -> AudioStream:
	if not cache.has(id):
		var path := "res://audio/%s.ogg" % id
		cache[id] = load(path) if ResourceLoader.exists(path) else null
	return cache[id]


func play(id: String, db := 0.0, vary := 0.0) -> void:
	var s := _stream(id)
	if s == null or sound_volume <= 0.01:
		return
	played.emit(id, db, 1.0)
	for p: AudioStreamPlayer in players:
		if not p.playing:
			p.stream = s
			p.volume_db = db + linear_to_db(sound_volume)
			p.pitch_scale = 1.0 + randf_range(-vary, vary)
			p.play()
			return


func music(id: String) -> void:
	if id == track:
		return
	track = id
	var old := music_a
	music_a = music_b
	music_b = old
	var s := _stream("music_" + id) if id != "" else null
	if s is AudioStreamOggVorbis:
		(s as AudioStreamOggVorbis).loop = true
	music_a.stream = s
	if s:
		music_a.play()


func wet(on: bool) -> void:
	if on and not rain.playing:
		var s := _stream("rain")
		if s:
			(s as AudioStreamOggVorbis).loop = true
			rain.stream = s
			rain.play()
	rain.set_meta("on", on)


func _process(delta: float) -> void:
	Art.clock += delta * 1000.0
	var loud := linear_to_db(maxf(0.0001, music_volume)) - 7.0
	music_a.volume_db = move_toward(music_a.volume_db, loud if music_a.stream else -60.0, delta * 28.0)
	music_b.volume_db = move_toward(music_b.volume_db, -60.0, delta * 24.0)
	if music_b.playing and music_b.volume_db <= -59.0:
		music_b.stop()
	rain.volume_db = move_toward(rain.volume_db, linear_to_db(maxf(0.0001, sound_volume)) - 13.0 if rain.get_meta("on", false) else -60.0, delta * 30.0)
	if rain.playing and rain.volume_db <= -59.0:
		rain.stop()
