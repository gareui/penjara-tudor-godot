extends Node2D
## PENJARA TUDOR — prototipe RPG dungeon gelap (Godot 4.7)
## Fear and Hunger-inspired + LOTM Red Priest di penjara bawah Tudor.
## Hunter Seq.9 -> Provoker Seq.8 -> Pyromaniac Seq.7 (api HANYA Seq.7).
## Fan non-komersial. Semua aset prosedural orisinal.

const TILE := 48.0
const SAVE_PATH := "user://penjara_tudor_meta.json"
const COL_BG := Color(0.05, 0.05, 0.07)
const COL_FLOOR := Color(0.16, 0.15, 0.17)
const COL_FLOOR2 := Color(0.13, 0.12, 0.15)
const COL_WALL := Color(0.23, 0.20, 0.22)
const COL_WALL_TOP := Color(0.32, 0.28, 0.30)
const COL_AMBER := Color(1.0, 0.72, 0.25)
const COL_MINT := Color(0.45, 0.95, 0.75)
const COL_CORAL := Color(1.0, 0.42, 0.38)
const COL_CREAM := Color(0.95, 0.90, 0.80)
const COL_PANEL := Color(0.08, 0.08, 0.12, 0.92)
const COL_BLOOD := Color(0.55, 0.10, 0.12)

# Peta penjara: # dinding, . lantai, + pintu, B gerbang boss (terkunci)
const MAP := [
	"##########################################",
	"#......#.........#..........#.............#",
	"#......#.........#..........#.............#",
	"#..S...+....G....+....T.....+......C......#",
	"#......#.........#..........#.............#",
	"#......#.........#..........#.............#",
	"###+####....+....#####+######......+......#",
	"#..........#...............#..............#",
	"#..........#...............#..............#",
	"#....P.....+.......H.......+......E.......B",
	"#..........#...............#..............#",
	"#..........#...............#..............#",
	"#####+#####.....+....#######......+.......#",
	"#.........#......#..........#.............#",
	"#.........#......#..........#.............#",
	"#...R.....+..K...+....A.....+.....W.......#",
	"#.........#......#..........#.............#",
	"#.........#......#..........#.............#",
	"##########################################",
]
# S start, G ruang jaga, T ruang siksa (kunci), C kapel, P tahanan (pilihan moral)
# H aula, E timur, R gudang, K dapur, A artefak, W arena boss, B keluar (setelah boss)

var state := "title"  # title/explore/combat/bag/choice/dead/win
var autotest := false
var shot_mode := ""
var rng := RandomNumberGenerator.new()
var time := 0.0

# Pemain
var player_pos := Vector2.ZERO
var player_face := 1.0
var hp := 60.0
var hp_max := 60.0
var spirituality := 30.0
var hunger := 80.0
var sanity := 80.0
var madness := 0.0
var digestion := 0.0
var sequence := 9
var limbs := {"kepala": 30.0, "tangan": 30.0, "kaki": 30.0, "torso": 40.0}
var limb_max := {"kepala": 30.0, "tangan": 30.0, "kaki": 30.0, "torso": 40.0}
var food := 1
var potion := 1
var sedative := 0
var has_key := false
var has_artifact := false
var characteristic := 0
var guarding := false
var trap_ready := true

var enemies: Array = []
var pickups: Array = []
var prisoner_done := false
var boss_dead := false
var log_lines: Array = []
var meta := {"deaths": 0, "escapes": 0, "recipes": [], "best": ""}

# Combat
var foe: Dictionary = {}
var selected_limb := "torso"
var combat_turn := 1

# Input analog floating
var joy_active := false
var joy_id := -1
var joy_origin := Vector2.ZERO
var joy_vec := Vector2.ZERO

var ui: CanvasLayer
var hud_label: Label
var log_label: Label
var title_panel: Control
var combat_panel: Control
var bag_panel: Control
var choice_panel: Control
var end_panel: Control
var portrait_gate: Control
var btn_interact: Button
var dark_rect: ColorRect
var sfx_players: Array = []
var ambient_player: AudioStreamPlayer
var _test_checks := 0
var _test_fails: Array = []

func _ready() -> void:
	rng.randomize()
	var args := OS.get_cmdline_user_args()
	autotest = "--autotest" in args
	for a in args:
		if a.begins_with("--shot="):
			shot_mode = a.trim_prefix("--shot=")
	_load_meta()
	_reset_run()
	_build_ui()
	_build_audio()
	if autotest:
		call_deferred("_run_autotest")
	elif shot_mode != "":
		call_deferred("_run_shot")

func _tile_at(c: int, r: int) -> String:
	if r < 0 or r >= MAP.size():
		return "#"
	var row: String = MAP[r]
	if c < 0 or c >= row.length():
		return "#"
	return row[c]

func _is_wall_at(pos: Vector2) -> bool:
	var c := int(floor(pos.x / TILE))
	var r := int(floor(pos.y / TILE))
	var t := _tile_at(c, r)
	if t == "#":
		return true
	if t == "B" and not boss_dead:
		return true
	return false

func _find_marker(ch: String) -> Vector2:
	for r in MAP.size():
		var row: String = MAP[r]
		for c in row.length():
			if row[c] == ch:
				return Vector2((c + 0.5) * TILE, (r + 0.5) * TILE)
	return Vector2(3.5 * TILE, 3.5 * TILE)

func _reset_run() -> void:
	player_pos = _find_marker("S")
	hp = hp_max
	spirituality = 30.0
	hunger = 80.0
	sanity = 80.0
	madness = 0.0
	digestion = 0.0
	sequence = 9
	limbs = {"kepala": 30.0, "tangan": 30.0, "kaki": 30.0, "torso": 40.0}
	food = 1
	potion = 1
	sedative = 0
	has_key = false
	has_artifact = false
	characteristic = 0
	prisoner_done = false
	boss_dead = false
	guarding = false
	log_lines.clear()
	enemies = [
		_make_enemy("Penjaga Penjara", _find_marker("G"), 46.0, 7.0, false),
		_make_enemy("Penyiksa Tudor", _find_marker("T"), 54.0, 9.0, false),
		_make_enemy("Husk Terkutuk", _find_marker("H"), 40.0, 8.0, false),
		_make_enemy("Cultist Api", _find_marker("C"), 44.0, 10.0, false),
		_make_enemy("Monster Seq. Rendah", _find_marker("E"), 62.0, 11.0, false),
		_make_enemy("Kepala Penjara Tudor", _find_marker("W"), 110.0, 13.0, true),
	]
	pickups = [
		{"kind": "food", "pos": _find_marker("K") + Vector2(-40, 30), "taken": false, "label": "🍞 Roti"},
		{"kind": "food", "pos": _find_marker("R") + Vector2(30, -30), "taken": false, "label": "🍞 Roti"},
		{"kind": "potion", "pos": _find_marker("C") + Vector2(-50, 40), "taken": false, "label": "🧪 Potion"},
		{"kind": "sedative", "pos": _find_marker("R") + Vector2(-30, 40), "taken": false, "label": "🌿 Penenang"},
		{"kind": "key", "pos": _find_marker("T") + Vector2(50, 40), "taken": false, "label": "🗝 Kunci Boss"},
		{"kind": "artifact", "pos": _find_marker("A"), "taken": false, "label": "◆ Sealed Artifact"},
		{"kind": "characteristic", "pos": _find_marker("E") + Vector2(40, 50), "taken": false, "label": "✦ Characteristic"},
	]
	_log("Terbangun di sel. Lentera redup. Keluar ke timur ➤")

func _make_enemy(nama: String, pos: Vector2, hp_: float, dmg: float, boss: bool) -> Dictionary:
	return {
		"name": nama, "pos": pos, "home": pos, "hp": hp_, "hp_max": hp_,
		"dmg": dmg, "boss": boss, "alive": true, "phase": rng.randf() * TAU,
		"limbs": {"kepala": hp_ * 0.45, "tangan": hp_ * 0.5, "kaki": hp_ * 0.5, "torso": hp_},
		"limb_max": {"kepala": hp_ * 0.45, "tangan": hp_ * 0.5, "kaki": hp_ * 0.5, "torso": hp_},
	}

func _log(s: String) -> void:
	log_lines.push_front(s)
	if log_lines.size() > 3:
		log_lines.pop_back()
	if log_label:
		log_label.text = "\n".join(log_lines)

func _load_meta() -> void:
	if FileAccess.file_exists(SAVE_PATH):
		var f := FileAccess.open(SAVE_PATH, FileAccess.READ)
		if f:
			var data = JSON.parse_string(f.get_as_text())
			if data is Dictionary:
				meta = data

func _save_meta() -> void:
	var f := FileAccess.open(SAVE_PATH, FileAccess.WRITE)
	if f:
		f.store_string(JSON.stringify(meta))

# ---------- Audio prosedural ----------
func _tone(freq: float, dur: float, vol: float, slide: float = 0.0) -> AudioStreamWAV:
	var rate := 22050
	var frames := int(rate * dur)
	var data := PackedByteArray()
	data.resize(frames * 2)
	for i in frames:
		var t := float(i) / rate
		var f := freq + slide * t
		var env := 1.0 - float(i) / frames
		var s := sin(TAU * f * t) * env * vol
		var v := int(clampf(s, -1.0, 1.0) * 32767.0)
		data.encode_s16(i * 2, v)
	var wav := AudioStreamWAV.new()
	wav.format = AudioStreamWAV.FORMAT_16_BITS
	wav.mix_rate = rate
	wav.data = data
	return wav

func _build_audio() -> void:
	if autotest:
		return
	for i in 6:
		var p := AudioStreamPlayer.new()
		add_child(p)
		sfx_players.append(p)
	ambient_player = AudioStreamPlayer.new()
	var rate := 22050
	var frames := rate * 4
	var data := PackedByteArray()
	data.resize(frames * 2)
	for i in frames:
		var t := float(i) / rate
		var s := (sin(TAU * 55.0 * t) * 0.5 + sin(TAU * 82.5 * t) * 0.3) * 0.16
		s += randf_range(-0.015, 0.015)
		data.encode_s16(i * 2, int(clampf(s, -1.0, 1.0) * 32767.0))
	var wav := AudioStreamWAV.new()
	wav.format = AudioStreamWAV.FORMAT_16_BITS
	wav.mix_rate = rate
	wav.data = data
	wav.loop_mode = AudioStreamWAV.LOOP_FORWARD
	wav.loop_end = frames
	ambient_player.stream = wav
	ambient_player.volume_db = -14.0
	add_child(ambient_player)
	ambient_player.play()

func _sfx(kind: String) -> void:
	if autotest or sfx_players.is_empty():
		return
	var stream: AudioStreamWAV
	match kind:
		"hit": stream = _tone(160.0, 0.12, 0.5, -500.0)
		"crit": stream = _tone(720.0, 0.18, 0.5, -1800.0)
		"hurt": stream = _tone(110.0, 0.2, 0.55, -200.0)
		"pickup": stream = _tone(880.0, 0.14, 0.35, 900.0)
		"eat": stream = _tone(300.0, 0.16, 0.4, 300.0)
		"door": stream = _tone(90.0, 0.35, 0.5, 60.0)
		"death": stream = _tone(220.0, 0.7, 0.5, -260.0)
		_: stream = _tone(440.0, 0.1, 0.3)
	for p in sfx_players:
		if not p.playing:
			p.stream = stream
			p.play()
			return

# ---------- UI ----------
func _mk_label(text: String, size: int, col: Color = COL_CREAM) -> Label:
	var l := Label.new()
	l.text = text
	l.add_theme_font_size_override("font_size", size)
	l.add_theme_color_override("font_color", col)
	l.add_theme_color_override("font_shadow_color", Color(0, 0, 0, 0.9))
	l.add_theme_constant_override("shadow_offset_x", 2)
	l.add_theme_constant_override("shadow_offset_y", 2)
	return l

func _mk_button(text: String, min_size: Vector2 = Vector2(120, 52)) -> Button:
	var b := Button.new()
	b.text = text
	b.custom_minimum_size = min_size
	b.add_theme_font_size_override("font_size", 20)
	var sb := StyleBoxFlat.new()
	sb.bg_color = Color(0.13, 0.12, 0.18, 0.95)
	sb.corner_radius_top_left = 12
	sb.corner_radius_top_right = 12
	sb.corner_radius_bottom_left = 12
	sb.corner_radius_bottom_right = 12
	sb.content_margin_left = 12
	sb.content_margin_right = 12
	sb.content_margin_top = 8
	sb.content_margin_bottom = 8
	b.add_theme_stylebox_override("normal", sb)
	var sb2 := sb.duplicate() as StyleBoxFlat
	sb2.bg_color = Color(0.35, 0.24, 0.08, 0.98)
	b.add_theme_stylebox_override("hover", sb2)
	b.add_theme_stylebox_override("pressed", sb2)
	b.add_theme_color_override("font_color", COL_CREAM)
	return b

func _panel() -> PanelContainer:
	var p := PanelContainer.new()
	var sb := StyleBoxFlat.new()
	sb.bg_color = COL_PANEL
	sb.corner_radius_top_left = 16
	sb.corner_radius_top_right = 16
	sb.corner_radius_bottom_left = 16
	sb.corner_radius_bottom_right = 16
	sb.content_margin_left = 20
	sb.content_margin_right = 20
	sb.content_margin_top = 16
	sb.content_margin_bottom = 16
	p.add_theme_stylebox_override("panel", sb)
	p.set_anchors_preset(Control.PRESET_CENTER)
	return p

func _build_ui() -> void:
	ui = CanvasLayer.new()
	add_child(ui)
	# Kegelapan lentera (shader radial)
	dark_rect = ColorRect.new()
	dark_rect.set_anchors_preset(Control.PRESET_FULL_RECT)
	dark_rect.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var sh := Shader.new()
	sh.code = "shader_type canvas_item;\nuniform vec2 center = vec2(0.5, 0.5);\nuniform float radius = 0.62;\nvoid fragment() {\n vec2 d = UV - center;\n d.x *= 1.78;\n float dist = length(d);\n float a = smoothstep(radius * 0.35, radius, dist) * 0.82;\n COLOR = vec4(0.0, 0.0, 0.02, a);\n}"
	var mat := ShaderMaterial.new()
	mat.shader = sh
	dark_rect.material = mat
	ui.add_child(dark_rect)

	hud_label = _mk_label("", 20)
	hud_label.position = Vector2(14, 10)
	ui.add_child(hud_label)
	log_label = _mk_label("", 17, Color(0.85, 0.82, 0.72))
	log_label.position = Vector2(14, 64)
	ui.add_child(log_label)

	btn_interact = _mk_button("✋ E", Vector2(84, 84))
	btn_interact.set_anchors_preset(Control.PRESET_BOTTOM_RIGHT)
	btn_interact.position = Vector2(-210, -120)
	btn_interact.pressed.connect(_on_interact)
	ui.add_child(btn_interact)
	var btn_bag := _mk_button("🎒", Vector2(72, 72))
	btn_bag.set_anchors_preset(Control.PRESET_BOTTOM_RIGHT)
	btn_bag.position = Vector2(-100, -108)
	btn_bag.pressed.connect(func() -> void:
		if state == "explore":
			_show_bag())
	ui.add_child(btn_bag)

	_build_title()
	_build_combat()
	_build_bag()
	_build_choice()
	_build_end()
	portrait_gate = _panel()
	var pg := VBoxContainer.new()
	pg.add_child(_mk_label("PUTAR HP", 40, COL_AMBER))
	pg.add_child(_mk_label("Landscape saja", 20))
	portrait_gate.add_child(pg)
	portrait_gate.visible = false
	ui.add_child(portrait_gate)
	_refresh_hud()

func _center_panel(p: Control, w: float, h: float) -> void:
	var vp := get_viewport_rect().size
	p.position = Vector2((vp.x - w) / 2.0, (vp.y - h) / 2.0)
	p.size = Vector2(w, h)

func _build_title() -> void:
	title_panel = _panel()
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 10)
	var t := _mk_label("PENJARA TUDOR", 52, COL_AMBER)
	t.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	v.add_child(t)
	var sub := _mk_label("Hunter Red Priest · Seq.9 · Api 🔒 Seq.7", 19)
	sub.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	v.add_child(sub)
	var info := _mk_label("Analog kiri · tombol kanan · serang anggota tubuh", 17, COL_MINT)
	info.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	v.add_child(info)
	var meta_l := _mk_label("", 16, Color(0.75, 0.72, 0.65))
	meta_l.name = "meta"
	meta_l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	v.add_child(meta_l)
	var play := _mk_button("▶ MASUK PENJARA", Vector2(300, 60))
	play.pressed.connect(func() -> void:
		title_panel.visible = false
		state = "explore"
		_sfx("door"))
	v.add_child(play)
	title_panel.add_child(v)
	ui.add_child(title_panel)
	_update_title_meta()

func _update_title_meta() -> void:
	var m := title_panel.find_child("meta", true, false) as Label
	if m:
		var rec: Array = meta.get("recipes", [])
		m.text = "☠ %d · ⌂ lolos %d · resep %d" % [int(meta.get("deaths", 0)), int(meta.get("escapes", 0)), rec.size()]

func _build_combat() -> void:
	combat_panel = _panel()
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 8)
	var foe_name := _mk_label("", 30, COL_CORAL)
	foe_name.name = "foe_name"
	v.add_child(foe_name)
	var foe_hp := _mk_label("", 18)
	foe_hp.name = "foe_hp"
	v.add_child(foe_hp)
	var limbs_row := HBoxContainer.new()
	limbs_row.add_theme_constant_override("separation", 8)
	for limb in ["kepala", "tangan", "kaki", "torso"]:
		var icon: String = {"kepala": "🗣", "tangan": "✋", "kaki": "🦵", "torso": "🫀"}[limb]
		var b := _mk_button(icon + " " + limb.capitalize(), Vector2(128, 54))
		b.name = "limb_" + limb
		var lname: String = limb
		b.pressed.connect(func() -> void:
			selected_limb = lname
			_refresh_combat())
		limbs_row.add_child(b)
	v.add_child(limbs_row)
	var acts := HBoxContainer.new()
	acts.add_theme_constant_override("separation", 8)
	var defs := [
		["⚔ Serang", "_act_attack"], ["🎯 Trap", "_act_trap"],
		["👁 Senses", "_act_senses"], ["🛡 Guard", "_act_guard"],
		["🧪 Item", "_act_item"], ["🏃 Kabur", "_act_flee"],
	]
	for d in defs:
		var b := _mk_button(d[0], Vector2(112, 54))
		var fn: String = d[1]
		b.pressed.connect(func() -> void: call(fn))
		acts.add_child(b)
	v.add_child(acts)
	var locks := HBoxContainer.new()
	locks.add_theme_constant_override("separation", 8)
	var bp := _mk_button("📣 Provoke 🔒8", Vector2(180, 46))
	bp.pressed.connect(func() -> void: _log("📣 Provoke terkunci — Provoker Seq.8"))
	locks.add_child(bp)
	var bf := _mk_button("🔥 Api 🔒7", Vector2(180, 46))
	bf.pressed.connect(func() -> void: _log("🔥 Api terkunci — Pyromaniac Seq.7"))
	locks.add_child(bf)
	var my := _mk_label("", 16, COL_MINT)
	my.name = "my_limbs"
	locks.add_child(my)
	v.add_child(locks)
	combat_panel.add_child(v)
	combat_panel.visible = false
	ui.add_child(combat_panel)

func _build_bag() -> void:
	bag_panel = _panel()
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 10)
	v.add_child(_mk_label("🎒 TAS", 30, COL_AMBER))
	var info := _mk_label("", 19)
	info.name = "bag_info"
	v.add_child(info)
	var row := HBoxContainer.new()
	row.add_theme_constant_override("separation", 8)
	var be := _mk_button("🍞 Makan", Vector2(140, 54))
	be.pressed.connect(func() -> void: _use_food(); _refresh_bag())
	row.add_child(be)
	var bp := _mk_button("🧪 Potion", Vector2(140, 54))
	bp.pressed.connect(func() -> void: _use_potion(); _refresh_bag())
	row.add_child(bp)
	var bs := _mk_button("🌿 Penenang", Vector2(160, 54))
	bs.pressed.connect(func() -> void: _use_sedative(); _refresh_bag())
	row.add_child(bs)
	var bc := _mk_button("✕ Tutup", Vector2(120, 54))
	bc.pressed.connect(func() -> void:
		bag_panel.visible = false
		state = "explore")
	row.add_child(bc)
	v.add_child(row)
	bag_panel.add_child(v)
	bag_panel.visible = false
	ui.add_child(bag_panel)

func _build_choice() -> void:
	choice_panel = _panel()
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 10)
	v.add_child(_mk_label("⛓ Tahanan Tudor", 30, COL_AMBER))
	v.add_child(_mk_label("\"Roti… kumohon. Atau ambil saja characteristic-ku.\"", 18))
	var b1 := _mk_button("🍞 Beri roti (−1 roti)", Vector2(340, 56))
	b1.pressed.connect(func() -> void: _choice(true))
	v.add_child(b1)
	var b2 := _mk_button("✦ Ambil characteristic-nya", Vector2(340, 56))
	b2.pressed.connect(func() -> void: _choice(false))
	v.add_child(b2)
	choice_panel.add_child(v)
	choice_panel.visible = false
	ui.add_child(choice_panel)

func _build_end() -> void:
	end_panel = _panel()
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 10)
	var t := _mk_label("", 40, COL_CORAL)
	t.name = "end_title"
	v.add_child(t)
	var info := _mk_label("", 18)
	info.name = "end_info"
	v.add_child(info)
	var b := _mk_button("↻ Run baru", Vector2(260, 58))
	b.pressed.connect(func() -> void:
		end_panel.visible = false
		_reset_run()
		_update_title_meta()
		title_panel.visible = true
		state = "title"
		_refresh_hud())
	v.add_child(b)
	end_panel.add_child(v)
	end_panel.visible = false
	ui.add_child(end_panel)

func _refresh_hud() -> void:
	if not hud_label:
		return
	hud_label.text = "❤ %d/%d  ✦ %d  🍞 %d%%  🧠 %d%%  ☠mad %d%%  Seq.%d  digestion %d%%" % [
		int(hp), int(hp_max), int(spirituality), int(hunger), int(sanity), int(madness), sequence, int(digestion)]
	btn_interact.visible = state == "explore"

func _show_bag() -> void:
	state = "bag"
	_refresh_bag()
	bag_panel.visible = true
	_center_panel(bag_panel, 640, 260)

func _refresh_bag() -> void:
	var info := bag_panel.find_child("bag_info", true, false) as Label
	var art := "◆ Sealed Artifact (madness +perlahan)" if has_artifact else "◆ —"
	var key := "🗝 Kunci Boss" if has_key else "🗝 —"
	info.text = "🍞 %d   🧪 %d   🌿 %d   ✦ Characteristic %d\n%s\n%s\n🗣%d ✋%d 🦵%d 🫀%d" % [
		food, potion, sedative, characteristic, key, art,
		int(limbs["kepala"]), int(limbs["tangan"]), int(limbs["kaki"]), int(limbs["torso"])]

# ---------- Loop ----------
func _process(delta: float) -> void:
	time += delta
	var vp := get_viewport_rect().size
	portrait_gate.visible = vp.y > vp.x
	if portrait_gate.visible:
		_center_panel(portrait_gate, 360, 180)
	if state == "title":
		_center_panel(title_panel, 560, 330)
	elif state == "combat":
		_center_panel(combat_panel, 700, 300)
		combat_panel.position.x -= 70
	elif state == "choice":
		_center_panel(choice_panel, 520, 280)
	elif state in ["dead", "win"]:
		_center_panel(end_panel, 560, 300)
	var sp := (player_pos - _cam()) / vp
	(dark_rect.material as ShaderMaterial).set_shader_parameter("center", sp)
	if state != "explore" or portrait_gate.visible:
		queue_redraw()
		return
	# Gerak analog + WASD (PC). Tap lantai TIDAK menggerakkan.
	var dir := joy_vec
	var kb := Vector2(
		(1.0 if Input.is_key_pressed(KEY_D) else 0.0) - (1.0 if Input.is_key_pressed(KEY_A) else 0.0),
		(1.0 if Input.is_key_pressed(KEY_S) else 0.0) - (1.0 if Input.is_key_pressed(KEY_W) else 0.0))
	if kb.length() > 0.1:
		dir = kb.normalized()
	if dir.length() > 0.12:
		var speed := 175.0
		if limbs["kaki"] < 12.0:
			speed *= 0.55  # kaki cedera = lambat
		if hunger < 15.0:
			speed *= 0.8
		var step := dir.normalized() * speed * delta * minf(dir.length(), 1.0)
		var nx := player_pos + Vector2(step.x, 0)
		if not _is_wall_at(nx + Vector2(signf(step.x) * 14, 0)):
			player_pos = nx
		var ny := player_pos + Vector2(0, step.y)
		if not _is_wall_at(ny + Vector2(0, signf(step.y) * 14)):
			player_pos = ny
		if absf(dir.x) > 0.1:
			player_face = signf(dir.x)
	# Kebutuhan berjalan
	hunger = maxf(0.0, hunger - delta * 0.55)
	sanity = maxf(0.0, sanity - delta * 0.22)
	if has_artifact:
		madness = minf(100.0, madness + delta * 0.35)
	if hunger <= 0.0:
		hp -= delta * 1.2
	if sanity <= 0.0:
		madness = minf(100.0, madness + delta * 1.5)
	if madness >= 80.0:
		hp -= delta * 0.8
	spirituality = minf(40.0, spirituality + delta * 0.8)
	if hp <= 0.0:
		_die("Kelaparan / madness menelanmu.")
	# Musuh berkeliaran dekat rumahnya; sentuh = combat
	for e in enemies:
		if not e["alive"]:
			continue
		e["phase"] += delta
		var wander: Vector2 = e["home"] + Vector2(sin(e["phase"] * 0.6), cos(e["phase"] * 0.45)) * 34.0
		e["pos"] = (e["pos"] as Vector2).lerp(wander, delta * 0.8)
		if player_pos.distance_to(e["pos"]) < 44.0:
			_start_combat(e)
			break
	# Keluar setelah boss mati
	if boss_dead and _tile_at(int(player_pos.x / TILE), int(player_pos.y / TILE)) == "B":
		_win()
	_refresh_hud()
	queue_redraw()

func _unhandled_input(event: InputEvent) -> void:
	if state != "explore":
		return
	var vp := get_viewport_rect().size
	if event is InputEventScreenTouch:
		var t := event as InputEventScreenTouch
		if t.pressed and t.position.x < vp.x * 0.5 and not joy_active:
			joy_active = true
			joy_id = t.index
			joy_origin = t.position
			joy_vec = Vector2.ZERO
		elif not t.pressed and t.index == joy_id:
			joy_active = false
			joy_vec = Vector2.ZERO
	elif event is InputEventScreenDrag:
		var d := event as InputEventScreenDrag
		if joy_active and d.index == joy_id:
			var off := d.position - joy_origin
			joy_vec = off / 60.0 if off.length() > 10.0 else Vector2.ZERO
			if joy_vec.length() > 1.0:
				joy_vec = joy_vec.normalized()
	elif event is InputEventMouseButton:
		var m := event as InputEventMouseButton
		if m.button_index == MOUSE_BUTTON_LEFT:
			if m.pressed and m.position.x < vp.x * 0.5 and not joy_active:
				joy_active = true
				joy_id = 99
				joy_origin = m.position
				joy_vec = Vector2.ZERO
			elif not m.pressed and joy_id == 99:
				joy_active = false
				joy_vec = Vector2.ZERO
	elif event is InputEventMouseMotion and joy_active and joy_id == 99:
		var off2 := (event as InputEventMouseMotion).position - joy_origin
		joy_vec = off2 / 60.0 if off2.length() > 10.0 else Vector2.ZERO
		if joy_vec.length() > 1.0:
			joy_vec = joy_vec.normalized()
	if event is InputEventKey and event.pressed and event.keycode == KEY_E:
		_on_interact()

func _nearest_pickup() -> Dictionary:
	var best: Dictionary = {}
	var bd := 70.0
	for p in pickups:
		if p["taken"]:
			continue
		var d := player_pos.distance_to(p["pos"])
		if d < bd:
			bd = d
			best = p
	return best

func _on_interact() -> void:
	if state != "explore":
		return
	# Tahanan: pilihan moral
	if not prisoner_done and player_pos.distance_to(_find_marker("P")) < 80.0:
		state = "choice"
		choice_panel.visible = true
		return
	var p := _nearest_pickup()
	if p.is_empty():
		_log("Tidak ada apa-apa di sini.")
		return
	p["taken"] = true
	match p["kind"]:
		"food":
			food += 1
			_log("🍞 Roti basi. Langka. Simpan baik-baik.")
		"potion":
			potion += 1
			_log("🧪 Potion penyembuh.")
		"sedative":
			sedative += 1
			_log("🌿 Penenang. Madness turun.")
		"key":
			has_key = true
			_log("🗝 Kunci Boss! Gerbang ♛ di timur bisa dibuka.")
		"artifact":
			has_artifact = true
			madness = minf(100.0, madness + 12.0)
			_log("◆ Sealed Artifact: damage +30%, madness merayap…")
		"characteristic":
			characteristic += 1
			digestion = minf(100.0, digestion + 25.0)
			_log("✦ Characteristic Red Priest. Digestion +25%.")
	_sfx("pickup")
	_refresh_hud()

func _choice(give_food: bool) -> void:
	choice_panel.visible = false
	prisoner_done = true
	state = "explore"
	if give_food:
		if food > 0:
			food -= 1
			sanity = minf(100.0, sanity + 18.0)
			var rec: Array = meta.get("recipes", [])
			if "resep-penenang" not in rec:
				rec.append("resep-penenang")
				meta["recipes"] = rec
			_log("Tahanan berbisik resep penenang. Sanity +18.")
		else:
			_log("Tidak ada roti. Ia menatap kosong.")
	else:
		characteristic += 1
		digestion = minf(100.0, digestion + 30.0)
		sanity = maxf(0.0, sanity - 25.0)
		madness = minf(100.0, madness + 20.0)
		_log("Characteristic direnggut. Digestion +30%, sanity −25, madness +20.")
	_sfx("pickup")
	_save_meta()
	_refresh_hud()

func _use_food() -> void:
	if food <= 0:
		_log("🍞 Habis.")
		return
	food -= 1
	hunger = minf(100.0, hunger + 45.0)
	hp = minf(hp_max, hp + 6.0)
	_log("🍞 Makan. Hunger +45.")
	_sfx("eat")
	_refresh_hud()

func _use_potion() -> void:
	if potion <= 0:
		_log("🧪 Habis.")
		return
	potion -= 1
	hp = minf(hp_max, hp + 25.0)
	for k in limbs:
		limbs[k] = minf(limb_max[k], limbs[k] + 8.0)
	_log("🧪 Potion. HP +25, anggota tubuh pulih.")
	_sfx("eat")
	_refresh_hud()

func _use_sedative() -> void:
	if sedative <= 0:
		_log("🌿 Habis.")
		return
	sedative -= 1
	madness = maxf(0.0, madness - 35.0)
	sanity = minf(100.0, sanity + 12.0)
	_log("🌿 Penenang. Madness −35.")
	_sfx("eat")
	_refresh_hud()

# ---------- Combat limb ----------
func _start_combat(e: Dictionary) -> void:
	if e["boss"] and not has_key and not boss_dead:
		# Boss tetap bisa dilawan; kunci untuk gerbang keluar di belakangnya.
		pass
	foe = e
	state = "combat"
	combat_turn = 1
	guarding = false
	combat_panel.visible = true
	_log("⚔ " + String(e["name"]) + " — pilih anggota tubuh!")
	_sfx("hit")
	_refresh_combat()
	_refresh_hud()

func _refresh_combat() -> void:
	if foe.is_empty():
		return
	(combat_panel.find_child("foe_name", true, false) as Label).text = ("♛ " if foe["boss"] else "⚔ ") + String(foe["name"])
	(combat_panel.find_child("foe_hp", true, false) as Label).text = "❤ %d/%d · giliran %d · target: %s" % [
		int(foe["hp"]), int(foe["hp_max"]), combat_turn, selected_limb]
	for limb in ["kepala", "tangan", "kaki", "torso"]:
		var b := combat_panel.find_child("limb_" + limb, true, false) as Button
		var icon: String = {"kepala": "🗣", "tangan": "✋", "kaki": "🦵", "torso": "🫀"}[limb]
		var cur: float = foe["limbs"][limb]
		var mx: float = foe["limb_max"][limb]
		b.text = "%s %s %d%%" % [icon, limb.capitalize(), int(cur / mx * 100.0)]
		b.modulate = Color(1.25, 1.1, 0.7) if limb == selected_limb else Color.WHITE
	(combat_panel.find_child("my_limbs", true, false) as Label).text = "🗣%d ✋%d 🦵%d 🫀%d ❤%d" % [
		int(limbs["kepala"]), int(limbs["tangan"]), int(limbs["kaki"]), int(limbs["torso"]), int(hp)]

func _player_damage() -> float:
	var d := 11.0
	if limbs["tangan"] < 12.0:
		d *= 0.6  # tangan cedera
	if has_artifact:
		d *= 1.3
	if hunger < 15.0:
		d *= 0.85
	return d

func _deal_to_foe(limb: String, dmg: float) -> void:
	var mult := 1.0
	if limb == "kepala":
		mult = 1.5
	elif limb == "torso":
		mult = 1.0
	else:
		mult = 0.8
	foe["limbs"][limb] = maxf(0.0, foe["limbs"][limb] - dmg)
	foe["hp"] = maxf(0.0, foe["hp"] - dmg * mult)
	_sfx("crit" if limb == "kepala" else "hit")

func _act_attack() -> void:
	if state != "combat":
		return
	var dmg := _player_damage() * rng.randf_range(0.85, 1.2)
	# Kaki musuh hancur = sulit menghindar; tangan hancur = damage musuh turun (di _foe_turn)
	_deal_to_foe(selected_limb, dmg)
	_log("⚔ %s −%d" % [selected_limb, int(dmg)])
	_after_player_action()

func _act_trap() -> void:
	if state != "combat":
		return
	if spirituality < 6.0:
		_log("✦ Spirituality kurang.")
		return
	spirituality -= 6.0
	_deal_to_foe("kaki", 14.0)
	digestion = minf(100.0, digestion + 4.0)
	_log("🎯 Hunter Trap! Kaki musuh terkunci.")
	_after_player_action()

func _act_senses() -> void:
	if state != "combat":
		return
	if spirituality < 4.0:
		_log("✦ Spirituality kurang.")
		return
	spirituality -= 4.0
	sanity = minf(100.0, sanity + 5.0)
	digestion = minf(100.0, digestion + 3.0)
	# Senses: serangan berikutnya ke kepala dijamin crit — dimodelkan damage langsung kecil + info
	_deal_to_foe("kepala", 6.0)
	_log("👁 Hunter Senses: kelemahan terbaca.")
	_after_player_action()

func _act_guard() -> void:
	if state != "combat":
		return
	guarding = true
	spirituality = minf(40.0, spirituality + 5.0)
	_log("🛡 Guard. Damage berikutnya −60%.")
	_after_player_action()

func _act_item() -> void:
	if state != "combat":
		return
	if potion > 0:
		_use_potion()
	elif food > 0:
		_use_food()
	else:
		_log("🎒 Kosong.")
		return
	_after_player_action()

func _act_flee() -> void:
	if state != "combat":
		return
	if foe["boss"]:
		_log("♛ Tidak bisa kabur dari Kepala Penjara!")
		return
	var chance := 0.65
	if limbs["kaki"] < 12.0:
		chance = 0.35
	if foe["limbs"]["kaki"] <= 0.0:
		chance = 0.95
	if rng.randf() < chance:
		combat_panel.visible = false
		state = "explore"
		player_pos += Vector2(-70, 0)
		_log("🏃 Lolos… untuk sekarang.")
		_refresh_hud()
	else:
		_log("🏃 Gagal kabur!")
		_foe_turn()

func _after_player_action() -> void:
	if foe["hp"] <= 0.0:
		_foe_died()
		return
	_foe_turn()

func _foe_turn() -> void:
	combat_turn += 1
	hunger = maxf(0.0, hunger - 1.2)
	var dmg: float = foe["dmg"] * rng.randf_range(0.8, 1.25)
	if foe["limbs"]["tangan"] <= 0.0:
		dmg *= 0.45
	if guarding:
		dmg *= 0.4
		guarding = false
	var targets := ["kepala", "tangan", "kaki", "torso"]
	var t: String = targets[rng.randi() % targets.size()]
	limbs[t] = maxf(0.0, limbs[t] - dmg)
	hp -= dmg * (1.4 if t == "kepala" else 1.0)
	if t == "kepala":
		sanity = maxf(0.0, sanity - 8.0)
	_log("🩸 %s-mu −%d" % [t, int(dmg)])
	_sfx("hurt")
	if limbs["kepala"] <= 0.0 or limbs["torso"] <= 0.0 or hp <= 0.0:
		_die("Dibunuh " + String(foe["name"]) + ".")
		return
	_refresh_combat()
	_refresh_hud()
	queue_redraw()

func _foe_died() -> void:
	foe["alive"] = false
	var was_boss: bool = foe["boss"]
	digestion = minf(100.0, digestion + (20.0 if was_boss else 10.0))
	madness = minf(100.0, madness + 4.0)
	combat_panel.visible = false
	state = "explore"
	if was_boss:
		boss_dead = true
		_log("♛ Kepala Penjara tumbang! Gerbang keluar ➤ timur terbuka.")
		meta["best"] = "boss tumbang"
	else:
		_log("☠ " + String(foe["name"]) + " mati. Digestion +10%.")
		if rng.randf() < 0.45:
			food += 1
			_log("🍞 Menemukan roti di mayatnya.")
	_sfx("death")
	_check_sequence()
	_refresh_hud()
	queue_redraw()

func _check_sequence() -> void:
	# Prototipe: digestion penuh membuka jalan Seq.8 (Provoker) sebagai catatan;
	# api tetap terkunci sampai Pyromaniac Seq.7 di luar prototipe ini.
	if digestion >= 100.0 and sequence == 9:
		sequence = 8
		digestion = 0.0
		madness = maxf(0.0, madness - 30.0)
		_log("📣 Naik Provoker Seq.8! Api tetap 🔒 Seq.7.")

func _die(cause: String) -> void:
	state = "dead"
	combat_panel.visible = false
	meta["deaths"] = int(meta.get("deaths", 0)) + 1
	_save_meta()
	(end_panel.find_child("end_title", true, false) as Label).text = "☠ MATI"
	(end_panel.find_child("end_info", true, false) as Label).text = cause + "\nRun berakhir permanen. Pengetahuan & resep tetap tersimpan."
	end_panel.visible = true
	_sfx("death")
	_refresh_hud()

func _win() -> void:
	state = "win"
	meta["escapes"] = int(meta.get("escapes", 0)) + 1
	meta["best"] = "lolos"
	_save_meta()
	(end_panel.find_child("end_title", true, false) as Label).text = "⌂ LOLOS"
	(end_panel.find_child("end_info", true, false) as Label).text = "Kau keluar dari Penjara Tudor.\nDigestion %d%% · madness %d%% · Seq.%d" % [int(digestion), int(madness), sequence]
	end_panel.visible = true
	_sfx("door")
	_refresh_hud()

# ---------- Gambar ----------
func _cam() -> Vector2:
	var vp := get_viewport_rect().size
	var world := Vector2(MAP[0].length() * TILE, MAP.size() * TILE)
	var c := player_pos - vp / 2.0
	c.x = clampf(c.x, 0.0, maxf(0.0, world.x - vp.x))
	c.y = clampf(c.y, 0.0, maxf(0.0, world.y - vp.y))
	return c

func _draw() -> void:
	var vp := get_viewport_rect().size
	draw_rect(Rect2(Vector2.ZERO, vp), COL_BG)
	var cam := _cam()
	for r in MAP.size():
		var row: String = MAP[r]
		for c in row.length():
			var t := row[c]
			var p := Vector2(c * TILE, r * TILE) - cam
			if p.x < -TILE or p.y < -TILE or p.x > vp.x + TILE or p.y > vp.y + TILE:
				continue
			if t == "#":
				draw_rect(Rect2(p, Vector2(TILE, TILE)), COL_WALL)
				draw_rect(Rect2(p, Vector2(TILE, 12)), COL_WALL_TOP)
				draw_rect(Rect2(p + Vector2(4, 20), Vector2(TILE - 8, 3)), Color(0, 0, 0, 0.35))
			else:
				var col := COL_FLOOR if (c + r) % 2 == 0 else COL_FLOOR2
				draw_rect(Rect2(p, Vector2(TILE, TILE)), col)
				if (c * 7 + r * 13) % 11 == 0:
					draw_circle(p + Vector2(14, 30), 3.0, Color(0.3, 0.28, 0.3))
				if t == "+":
					draw_rect(Rect2(p + Vector2(6, 2), Vector2(6, TILE - 4)), Color(0.35, 0.25, 0.15))
					draw_rect(Rect2(p + Vector2(TILE - 12, 2), Vector2(6, TILE - 4)), Color(0.35, 0.25, 0.15))
				elif t == "B":
					var bc := COL_MINT if boss_dead else COL_CORAL
					draw_rect(Rect2(p + Vector2(4, 0), Vector2(TILE - 8, TILE)), Color(0.2, 0.16, 0.12))
					draw_circle(p + Vector2(TILE / 2, TILE / 2), 12.0, bc)
					draw_string(ThemeDB.fallback_font, p + Vector2(10, 20), "⌂" if boss_dead else "♛",
						HORIZONTAL_ALIGNMENT_LEFT, -1, 22, Color.BLACK)
	# Penanda arah: panah lantai ke timur / boss
	_draw_arrow(_find_marker("G") - cam + Vector2(0, 60), COL_AMBER)
	_draw_arrow(_find_marker("W") - cam + Vector2(-90, 60), COL_CORAL)
	# Props: jeruji sel, altar kapel, peti gudang
	_draw_bars(_find_marker("S") - cam + Vector2(-60, -50))
	_draw_altar(_find_marker("C") - cam)
	# Tahanan
	if not prisoner_done:
		_draw_figure(_find_marker("P") - cam, Color(0.45, 0.42, 0.38), false, "⛓")
	# Pickup
	for p in pickups:
		if p["taken"]:
			continue
		var pp: Vector2 = p["pos"] - cam
		var pulse := 1.0 + sin(time * 3.0) * 0.15
		draw_circle(pp, 13.0 * pulse, Color(1.0, 0.8, 0.3, 0.25))
		draw_string(ThemeDB.fallback_font, pp + Vector2(-30, -16), String(p["label"]),
			HORIZONTAL_ALIGNMENT_LEFT, -1, 15, COL_CREAM)
	# Musuh
	for e in enemies:
		if not e["alive"]:
			continue
		var ep: Vector2 = e["pos"] - cam
		var col := Color(0.5, 0.16, 0.16) if e["boss"] else Color(0.32, 0.28, 0.38)
		_draw_figure(ep, col, e["boss"], "♛" if e["boss"] else "")
		if player_pos.distance_to(e["pos"]) < 260.0:
			draw_string(ThemeDB.fallback_font, ep + Vector2(-52, -52), String(e["name"]),
				HORIZONTAL_ALIGNMENT_LEFT, -1, 15, COL_CORAL)
	# Pemain
	_draw_figure(player_pos - cam, Color(0.55, 0.22, 0.14), false, "🏮")
	# Analog
	if joy_active:
		draw_circle(joy_origin, 54.0, Color(1, 1, 1, 0.10))
		draw_circle(joy_origin + joy_vec * 38.0, 26.0, Color(1.0, 0.72, 0.25, 0.55))
	# Combat: figur musuh besar kanan
	if state == "combat" and not foe.is_empty():
		var fp := Vector2(vp.x * 0.82, vp.y * 0.42)
		_draw_figure(fp, Color(0.5, 0.16, 0.16) if foe["boss"] else Color(0.32, 0.28, 0.38), true, "")
		for limb in ["kepala", "tangan", "kaki", "torso"]:
			var off: Vector2 = {"kepala": Vector2(0, -78), "tangan": Vector2(52, -20),
				"kaki": Vector2(30, 62), "torso": Vector2(0, -18)}[limb]
			var frac: float = foe["limbs"][limb] / foe["limb_max"][limb]
			var c := COL_MINT if frac > 0.5 else (COL_AMBER if frac > 0.25 else COL_CORAL)
			draw_circle(fp + off, 9.0, c)
			if limb == selected_limb:
				draw_arc(fp + off, 15.0, 0, TAU, 24, COL_AMBER, 3.0)

func _draw_arrow(p: Vector2, col: Color) -> void:
	var bob := sin(time * 2.5) * 4.0
	var pts := PackedVector2Array([p + Vector2(bob, -10), p + Vector2(22 + bob, 0), p + Vector2(bob, 10)])
	draw_colored_polygon(pts, Color(col, 0.8))

func _draw_bars(p: Vector2) -> void:
	for i in 6:
		draw_rect(Rect2(p + Vector2(i * 14, 0), Vector2(4, 64)), Color(0.4, 0.4, 0.45))

func _draw_altar(p: Vector2) -> void:
	draw_rect(Rect2(p + Vector2(-42, 6), Vector2(84, 26)), Color(0.3, 0.27, 0.3))
	draw_circle(p + Vector2(-24, 0), 5.0, COL_AMBER)
	draw_circle(p + Vector2(24, 0), 5.0, COL_AMBER)

func _draw_figure(p: Vector2, cloak: Color, big: bool, mark: String) -> void:
	var s := 1.5 if big else 1.0
	draw_ellipse_shadow(p + Vector2(0, 26 * s), 20.0 * s)
	var body := PackedVector2Array([
		p + Vector2(-16, 26) * s, p + Vector2(-11, -14) * s,
		p + Vector2(11, -14) * s, p + Vector2(16, 26) * s])
	draw_colored_polygon(body, cloak)
	draw_circle(p + Vector2(0, -24) * s, 11.0 * s, Color(0.82, 0.68, 0.55))
	draw_arc(p + Vector2(0, -26) * s, 12.0 * s, PI, TAU, 16, cloak.darkened(0.3), 7.0 * s)
	draw_circle(p + Vector2(-4, -24) * s, 1.8 * s, Color(0.1, 0.05, 0.05))
	draw_circle(p + Vector2(4, -24) * s, 1.8 * s, Color(0.1, 0.05, 0.05))
	# Lentera di tangan
	var lp := p + Vector2(20 * player_face, 2) * s
	draw_circle(lp, 9.0 * s, Color(1.0, 0.72, 0.25, 0.35))
	draw_rect(Rect2(lp - Vector2(5, 7) * s, Vector2(10, 14) * s), COL_AMBER)
	if mark != "":
		draw_string(ThemeDB.fallback_font, p + Vector2(-12, -48) * s, mark,
			HORIZONTAL_ALIGNMENT_LEFT, -1, int(20 * s), COL_CREAM)

func draw_ellipse_shadow(p: Vector2, r: float) -> void:
	var pts := PackedVector2Array()
	for i in 20:
		var a := TAU * float(i) / 20.0
		pts.append(p + Vector2(cos(a) * r, sin(a) * r * 0.35))
	draw_colored_polygon(pts, Color(0, 0, 0, 0.45))

# ---------- Autotest & screenshot ----------
func _run_autotest() -> void:
	_test_fails = []
	_test_checks = 0
	var ok := func(cond: bool, name_: String) -> void:
		_test_checks += 1
		if not cond:
			_test_fails.append(name_)
			print("FAIL: ", name_)
	# Peta & dinding
	ok.call(_is_wall_at(Vector2(10, 10)), "wall")
	ok.call(not _is_wall_at(_find_marker("S")), "start floor")
	ok.call(_is_wall_at(_find_marker("B")), "boss gate locked")
	# Combat limb
	state = "explore"
	_start_combat(enemies[0])
	ok.call(state == "combat", "combat start")
	var foe_hp0: float = foe["hp"]
	selected_limb = "kepala"
	_act_attack()
	ok.call(foe["hp"] < foe_hp0, "attack damages")
	ok.call(foe["limbs"]["kepala"] < foe["limb_max"]["kepala"], "limb damages")
	# Tangan cedera menurunkan damage pemain
	limbs["tangan"] = 5.0
	var low := _player_damage()
	limbs["tangan"] = 30.0
	ok.call(low < _player_damage(), "arm injury lowers damage")
	# Trap & senses
	var kaki0: float = foe["limbs"]["kaki"]
	_act_trap()
	ok.call(foe["limbs"]["kaki"] < kaki0, "trap hits leg")
	# Item
	food = 1
	hunger = 20.0
	_use_food()
	ok.call(hunger > 20.0 and food == 0, "eat")
	# Pilihan moral: ambil characteristic
	food = 1
	var dig0 := digestion
	_choice(false)
	ok.call(digestion > dig0 and madness > 0.0, "moral choice punishes")
	# Api terkunci: sequence 9, tidak ada aksi api
	ok.call(sequence == 9, "seq9 start")
	# Bunuh boss -> gerbang terbuka -> win
	_start_combat(enemies[5])
	foe["hp"] = 1.0
	selected_limb = "torso"
	_act_attack()
	ok.call(boss_dead, "boss dies")
	ok.call(not _is_wall_at(_find_marker("B")), "gate opens")
	player_pos = _find_marker("B")
	state = "explore"
	_win()
	ok.call(state == "win", "win")
	# Kematian permanen run + meta
	_reset_run()
	_die("tes")
	ok.call(state == "dead" and int(meta.get("deaths", 0)) >= 1, "death meta")
	print("AUTOTEST %d cek, %d gagal" % [_test_checks, _test_fails.size()])
	if _test_fails.is_empty():
		print("AUTOTEST PASS")
	get_tree().quit(0 if _test_fails.is_empty() else 1)

func _run_shot() -> void:
	await get_tree().create_timer(0.4).timeout
	match shot_mode:
		"title":
			pass
		"prison":
			title_panel.visible = false
			state = "explore"
			player_pos = _find_marker("H") + Vector2(-130, 70)
		"combat":
			title_panel.visible = false
			player_pos = _find_marker("G")
			_start_combat(enemies[0])
		"bag":
			title_panel.visible = false
			state = "explore"
			_show_bag()
		"choice":
			title_panel.visible = false
			player_pos = _find_marker("P")
			state = "choice"
			choice_panel.visible = true
	_refresh_hud()
	queue_redraw()
	await get_tree().create_timer(0.4).timeout
	var img := get_viewport().get_texture().get_image()
	var path := "res://build/screenshot-%s.png" % shot_mode
	img.save_png(path)
	print("SHOT ", path, " ", img.get_size())
	get_tree().quit()
