#!/usr/bin/env python3
"""Audio orisinal Penjara Tudor v119: loop adaptif zona/ritual/menu +
SFX pathway/loadout/crafting/quest/digestion/galeri/NG+.

Semua disintesis dari osilator + noise terfilter sempit (bukan static
broadband): noise selalu lowpass berat + envelope, energi HF kecil.
Loop dibuat periodik (komponen frekuensi kelipatan 1/durasi + crossfade
ujung) agar seam tidak klik. Jalankan lalu audit:
  python3 tools/make_audio_v119.py && python3 tools/audit_audio_v22.py
"""
import os, subprocess, tempfile
import numpy as np

SR = 22050
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "audio")
rng = np.random.default_rng(119)


def t(dur):
    return np.arange(int(SR * dur)) / SR


def env(n, a=0.01, d=0.25):
    e = np.ones(n)
    na, nd = int(SR * a), int(SR * d)
    if na > 0:
        e[:na] *= np.linspace(0, 1, na) ** 2
    if nd > 0:
        e[-nd:] *= np.linspace(1, 0, nd) ** 2
    return e


def lowpass(x, alpha):
    y = np.empty_like(x)
    acc = 0.0
    for i, v in enumerate(x):
        acc += alpha * (v - acc)
        y[i] = acc
    return y


def tone(freq, dur, amp=0.3, decay=3.0, harm=(1.0, 0.4, 0.15)):
    tt = t(dur)
    x = np.zeros_like(tt)
    for i, h in enumerate(harm):
        x += h * np.sin(2 * np.pi * freq * (i + 1) * tt)
    return amp * x * np.exp(-decay * tt) * env(len(tt), 0.004, 0.05)


def bell(freq, dur, amp=0.35):
    tt = t(dur)
    x = (np.sin(2 * np.pi * freq * tt) + 0.55 * np.sin(2 * np.pi * freq * 2.76 * tt)
         + 0.28 * np.sin(2 * np.pi * freq * 5.4 * tt) + 0.12 * np.sin(2 * np.pi * freq * 8.9 * tt))
    return amp * x * np.exp(-2.2 * tt) * env(len(tt), 0.003, 0.08)


def noise_burst(dur, amp=0.3, alpha=0.08, swell=0.4):
    n = int(SR * dur)
    x = rng.standard_normal(n)
    for _ in range(5):  # v119 lowpass bertingkat: noise sempit, bukan static
        x = lowpass(x, alpha)
    x /= (np.max(np.abs(x)) + 1e-9)
    e = np.sin(np.pi * np.linspace(0, 1, n)) ** (1.0 / max(swell, 0.05))
    return amp * x * e


def mix(dur, parts):
    """parts: (start_s, signal)"""
    x = np.zeros(int(SR * dur))
    for start, sig in parts:
        i = int(SR * start)
        j = min(len(x), i + len(sig))
        if j > i:
            x[i:j] += sig[:j - i]
    return x


def loopify(x, fade=1.2):
    """Crossfade ujung ke awal agar loop mulus."""
    n = int(SR * fade)
    w = np.linspace(0, 1, n) ** 2
    x = x.copy()
    x[:n] = x[:n] * w + x[-n:] * (1 - w)
    return x[:-n]


def drone(dur, freqs, amp=0.16):
    tt = t(dur)
    x = np.zeros_like(tt)
    for f, a in freqs:
        # frekuensi dibulatkan ke kelipatan 1/durasi = periodik persis
        fp = round(f * dur) / dur
        x += a * np.sin(2 * np.pi * fp * tt)
    # napas lambat periodik
    x *= 0.82 + 0.18 * np.sin(2 * np.pi * (2.0 / dur) * tt - np.pi / 2)
    return amp * x


def save_wav(name, x):
    x = x - np.mean(x)  # DC nol
    peak = np.max(np.abs(x)) + 1e-9
    if peak > 0.72:
        x = x * (0.72 / peak)
    pcm = (np.clip(x, -1, 1) * 32767).astype("<i2")
    path = os.path.join(OUT, name + ".wav")
    with open(path, "wb") as f:
        import wave
        w = wave.open(f, "wb")
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes()); w.close()
    print(name + ".wav", round(len(x) / SR, 2), "dtk peak", round(float(np.max(np.abs(x))), 3))


def save_ogg(name, x):
    peak = np.max(np.abs(x)) + 1e-9
    x = x * 0.52
    peak = np.max(np.abs(x)) + 1e-9
    if peak > 0.55:
        x = x * (0.55 / peak)
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
        tmp = tf.name
    pcm = (np.clip(x, -1, 1) * 32767).astype("<i2")
    import wave
    w = wave.open(tmp, "wb")
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes()); w.close()
    subprocess.run(["ffmpeg", "-y", "-v", "quiet", "-i", tmp, "-c:a", "libvorbis",
                    "-q:a", "4", os.path.join(OUT, name + ".ogg")], check=True)
    os.unlink(tmp)
    print(name + ".ogg", round(len(x) / SR, 2), "dtk peak", round(float(np.max(np.abs(x))), 3))


# ---------------- loop adaptif ----------------
# Kanal: drone rendah + tetes air (sine chirp turun) + riak terfilter.
dur = 17.2
parts = [(0, drone(dur, [(55, 1.0), (82.5, 0.5), (110, 0.28)], 0.17))]
for s, f in [(1.3, 1180), (4.7, 940), (7.9, 1320), (11.2, 860), (14.6, 1080)]:
    tt = t(0.5)
    drop = 0.20 * np.sin(2 * np.pi * (f * tt - 420 * tt * tt)) * np.exp(-7 * tt)
    parts.append((s, drop))
    parts.append((s + 0.22, 0.07 * np.sin(2 * np.pi * f * 0.5 * tt) * np.exp(-9 * tt)))
save_ogg("ambient_kanal", loopify(mix(dur, parts)))

# Arsip: drone kertas + gesekan halaman jarang + lonceng sangat jauh.
dur = 19.2
parts = [(0, drone(dur, [(65.4, 1.0), (98, 0.45), (130.8, 0.22)], 0.15)),
         (2.4, noise_burst(0.9, 0.10, 0.05)), (8.8, noise_burst(1.1, 0.09, 0.045)),
         (14.9, noise_burst(0.8, 0.10, 0.055)), (11.5, bell(392, 2.6, 0.05))]
save_ogg("ambient_arsip", loopify(mix(dur, parts)))

# Menara: angin terfilter sempit berayun + rantai jauh + drone.
dur = 17.2
tt = t(dur)
wind = rng.standard_normal(len(tt))
for _ in range(4):
    wind = lowpass(wind, 0.03)
wind /= (np.max(np.abs(wind)) + 1e-9)
wind *= 0.10 * (0.55 + 0.45 * np.sin(2 * np.pi * (3.0 / dur) * tt))
parts = [(0, drone(dur, [(49, 1.0), (73.5, 0.5), (98, 0.2)], 0.16)), (0, wind),
         (5.6, noise_burst(0.5, 0.06, 0.25)), (12.3, noise_burst(0.6, 0.05, 0.22))]
save_ogg("ambient_menara", loopify(mix(dur, parts)))

# Ritual: lonceng segel berkala di atas drone + denyut pelan.
dur = 13.2
parts = [(0, drone(dur, [(58.3, 1.0), (87.3, 0.5), (116.5, 0.3)], 0.17)),
         (0.4, bell(233, 3.4, 0.20)), (4.8, bell(311, 3.2, 0.16)),
         (9.0, bell(233, 3.4, 0.18))]
save_ogg("ritual_loop", loopify(mix(dur, parts)))

# Menu/Buku: petikan kotak musik jarang, tenang, tanpa menutupi teks.
dur = 15.2
notes = [(0.6, 523), (2.2, 392), (4.0, 440), (6.4, 330), (8.6, 392), (11.0, 294), (13.2, 349)]
parts = [(0, drone(dur, [(130.8, 0.6), (196, 0.3)], 0.07))]
parts += [(s, tone(f, 1.8, 0.16, 2.4, (1.0, 0.35, 0.08))) for s, f in notes]
save_ogg("menu_loop", loopify(mix(dur, parts)) * 2.1)

# ---------------- SFX ----------------
save_wav("reader_page", mix(0.55, [(0, noise_burst(0.5, 0.30, 0.05)),
                                   (0.05, tone(740, 0.35, 0.14, 8)),
                                   (0.18, tone(988, 0.3, 0.10, 9))]))
save_wav("reader_stamp", mix(0.6, [(0, tone(98, 0.5, 0.55, 10, (1.0, 0.6, 0.2))),
                                   (0.02, noise_burst(0.18, 0.14, 0.12))]))
save_wav("seer_card", mix(0.5, [(0, noise_burst(0.32, 0.28, 0.07)),
                                (0.16, noise_burst(0.3, 0.24, 0.06)),
                                (0.05, tone(880, 0.35, 0.15, 8)),
                                (0.2, tone(1175, 0.3, 0.11, 9))]))
save_wav("seer_mask", mix(0.9, [(0, tone(330, 0.85, 0.22, 3.2, (1.0, 0.5, 0.2))),
                                (0.12, tone(415, 0.7, 0.16, 3.6, (1.0, 0.4))),
                                (0.3, noise_burst(0.5, 0.07, 0.05))]))
# Bisik konspirasi: noise sangat terfilter + formant sempit bergerak.
dur = 0.95
tt = t(dur)
wh = rng.standard_normal(len(tt))
for _ in range(5):
    wh = lowpass(wh, 0.05)
wh /= (np.max(np.abs(wh)) + 1e-9)
wh *= 0.20 * np.sin(np.pi * tt / dur) ** 1.5
wh += 0.05 * np.sin(2 * np.pi * (620 + 180 * np.sin(2 * np.pi * 3.1 * tt)) * tt) * np.sin(np.pi * tt / dur)
save_wav("conspirer_whisper", wh)
save_wav("loadout_equip", mix(0.55, [(0, noise_burst(0.3, 0.16, 0.09)),
                                     (0.08, tone(1568, 0.4, 0.16, 9, (1.0, 0.5))),
                                     (0.2, tone(1175, 0.35, 0.12, 10, (1.0, 0.4)))]))
save_wav("craft_hammer", mix(0.7, [(0, tone(220, 0.4, 0.4, 12, (1.0, 0.8, 0.5))),
                                   (0, noise_burst(0.12, 0.22, 0.3)),
                                   (0.28, tone(196, 0.4, 0.34, 12, (1.0, 0.8, 0.5))),
                                   (0.28, noise_burst(0.12, 0.18, 0.3))]))
save_wav("craft_mix", mix(0.85, [(0, noise_burst(0.8, 0.24, 0.03)),
                                 (0.25, tone(523, 0.5, 0.15, 6)),
                                 (0.5, tone(659, 0.45, 0.14, 6))]))
save_wav("quest_done", mix(1.1, [(0, bell(523, 1.0, 0.22)), (0.22, bell(659, 0.95, 0.20)),
                                 (0.44, bell(784, 0.9, 0.18))]))
save_wav("digestion_up", mix(1.0, [(0, tone(392, 0.9, 0.18, 3.4)),
                                   (0.18, tone(523, 0.8, 0.16, 3.6)),
                                   (0.36, tone(659, 0.7, 0.14, 3.8))]))
save_wav("ritual_bell", bell(196, 1.9, 0.5))
save_wav("gallery_page", mix(0.65, [(0, noise_burst(0.6, 0.28, 0.045)),
                                    (0.1, tone(587, 0.45, 0.15, 7)),
                                    (0.28, tone(784, 0.4, 0.10, 8))]))
save_wav("ng_bell", mix(1.6, [(0, bell(262, 1.5, 0.34)), (0.45, bell(196, 1.4, 0.30))]))
print("selesai: 5 loop + 13 sfx v119")
