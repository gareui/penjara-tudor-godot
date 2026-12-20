#!/usr/bin/env python3
"""Penjara Tudor v22: audio adaptif + SFX miniboss, prosedural orisinal.

- boss_loop.ogg (16 dtk): drone D minor rendah + denyut drum terfilter +
  lonceng sumur jarang. Semua frekuensi kelipatan 1/16 Hz -> loop mulus.
- tension_loop.ogg (8 dtk): lapisan detak jantung + tremolo senar rendah,
  dimainkan di atas musik battle saat HP rendah/telegraf (adaptif).
- chain_rattle.wav: dering mata rantai (parsial sinus meluruh + noise
  bandpass sempit), well_drip.wav: tetes air sumur (chirp turun + gema),
  limb_break.wav: patah anggota (letup kayu terfilter rendah + derak).
Tanpa static: tidak ada white noise mentah; noise selalu terfilter
rendah/bandpass dan beramplop. Sampel 22050 mono seperti aset lama.
"""
import os, subprocess, wave
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUD = os.path.join(ROOT, "assets", "audio")
SR = 22050
rng = np.random.default_rng(22)

def lowpass(x, cutoff):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1.0 / (1.0 + (f / cutoff) ** 4)
    return np.fft.irfft(X, len(x))

def bandpass(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= ((f > lo) & (f < hi)).astype(float)
    # tepi landai agar tidak berdering tajam
    X *= 1.0 / (1.0 + ((f - (lo + hi) / 2) / ((hi - lo) / 2)) ** 6)
    return np.fft.irfft(X, len(x))

def norm(x, peak=0.42):
    m = np.max(np.abs(x)) or 1.0
    return x / m * peak

def save_wav(name, x):
    x = np.clip(x, -0.95, 0.95)
    with wave.open(os.path.join(AUD, name), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())
    print(name, round(len(x) / SR, 2), "dtk peak", round(float(np.max(np.abs(x))), 3))

def save_ogg(name, x):
    tmp = "/tmp/" + name + ".wav"
    save_wav("../" + tmp.split("/")[-1], x) if False else None
    xx = np.clip(x, -0.95, 0.95)
    with wave.open(tmp, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((xx * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", tmp, "-c:a", "libvorbis",
                    "-q:a", "3", os.path.join(AUD, name)], check=True)
    print(name, round(len(x) / SR, 2), "dtk peak", round(float(np.max(np.abs(x))), 3))

def boss_loop():
    dur = 16.0; t = np.arange(int(SR * dur)) / SR
    x = np.zeros_like(t)
    # drone D2/A2/D3/F3: frekuensi dibulatkan ke kelipatan 1/16 Hz (loop mulus)
    for freq, amp in [(73.375, 0.50), (110.0, 0.30), (146.75, 0.22), (174.625, 0.13), (220.0, 0.07)]:
        lfo = 0.75 + 0.25 * np.sin(2 * np.pi * (2 / dur) * t + freq)
        x += amp * lfo * np.sin(2 * np.pi * freq * t)
    # denyut drum jantung penjara: 8 pukulan, sinus 55Hz meluruh + kulit terfilter
    for beat in range(8):
        start = int(beat * 2.0 * SR); n = int(0.55 * SR)
        tt = np.arange(n) / SR
        drum = np.sin(2 * np.pi * (58 - 14 * tt) * tt) * np.exp(-tt * 9)
        skin = lowpass(rng.standard_normal(n), 420) * np.exp(-tt * 22) * 0.5
        seg = (drum + skin) * (0.85 if beat % 2 == 0 else 0.55)
        idx = (start + np.arange(n)) % len(x); x[idx] += seg
    # lonceng sumur jarang: parsial inharmonik meluruh, 3 nada D minor
    for at, freq in [(1.0, 587.25), (6.0, 466.1875), (11.0, 523.25)]:
        start = int(at * SR); n = int(3.2 * SR); tt = np.arange(n) / SR
        bell = sum(a * np.sin(2 * np.pi * freq * m * tt) * np.exp(-tt * (1.6 + m))
                   for m, a in [(1, 0.16), (2.76, 0.06), (5.4, 0.025)])
        idx = (start + np.arange(n)) % len(x); x[idx] += bell
    # gesekan rantai jauh sangat pelan, bandpass sempit (bukan static)
    chain = bandpass(rng.standard_normal(len(t)), 2400, 4200)
    gate = np.clip(np.sin(2 * np.pi * (3 / dur) * t) ** 8, 0, 1)
    x += chain * gate * 0.05
    return norm(lowpass(x, 5200), 0.30)

def tension_loop():
    dur = 8.0; t = np.arange(int(SR * dur)) / SR
    x = np.zeros_like(t)
    # detak ganda tiap 1 dtk (lub-dub), sinus rendah terfilter
    for beat in range(8):
        for off, amp in [(0.0, 0.55), (0.24, 0.34)]:
            start = int((beat + off) * SR); n = int(0.30 * SR); tt = np.arange(n) / SR
            seg = np.sin(2 * np.pi * (62 - 18 * tt) * tt) * np.exp(-tt * 13) * amp
            idx = (start + np.arange(n)) % len(x); x[idx] += seg
    # tremolo senar D3/A3 pelan di bawah detak
    trem = 0.5 + 0.5 * np.sin(2 * np.pi * 6.0 * t)
    x += 0.055 * trem * np.sin(2 * np.pi * 146.75 * t)
    x += 0.035 * trem * np.sin(2 * np.pi * 220.0 * t + 0.7)
    return norm(lowpass(x, 3600), 0.40)

def chain_rattle():
    dur = 0.85; t = np.arange(int(SR * dur)) / SR; x = np.zeros_like(t)
    for i in range(26):  # mata rantai: dering pendek parsial tinggi meluruh cepat
        at = rng.uniform(0, 0.55) * (1 - i / 40); n = int(rng.uniform(0.05, 0.16) * SR)
        tt = np.arange(n) / SR; f0 = rng.uniform(2600, 5200)
        seg = sum(a * np.sin(2 * np.pi * f0 * m * tt + rng.uniform(0, 6))
                  * np.exp(-tt * rng.uniform(45, 90)) for m, a in [(1, 0.20), (1.51, 0.10), (2.33, 0.05)])
        start = int(at * SR); end = min(len(x), start + n); x[start:end] += seg[:end - start]
    x += bandpass(rng.standard_normal(len(t)), 1800, 4800) * np.exp(-t * 7) * 0.10
    return norm(lowpass(x, 4800), 0.55)

def well_drip():
    dur = 1.1; t = np.arange(int(SR * dur)) / SR; x = np.zeros_like(t)
    for at, f0, amp in [(0.05, 1150, 0.5), (0.48, 880, 0.32)]:  # tetes + gema sumur
        n = int(0.34 * SR); tt = np.arange(n) / SR
        freq = f0 * np.exp(-tt * 5.5) + 320
        phase = 2 * np.pi * np.cumsum(freq) / SR
        seg = np.sin(phase) * np.exp(-tt * 11) * amp
        seg += 0.35 * amp * np.sin(2 * phase) * np.exp(-tt * 17)
        start = int(at * SR); end = min(len(x), start + n); x[start:end] += seg[:end - start]
    x += lowpass(rng.standard_normal(len(t)), 300) * np.exp(-t * 4) * 0.05  # dengung ruang
    return norm(x, 0.50)

def limb_break():
    dur = 0.6; t = np.arange(int(SR * dur)) / SR; x = np.zeros_like(t)
    # letup utama: noise terfilter rendah beramplop tajam + thump 90Hz
    x += lowpass(rng.standard_normal(len(t)), 900) * np.exp(-t * 26) * 0.85
    x += np.sin(2 * np.pi * (96 - 40 * t) * t) * np.exp(-t * 16) * 0.55
    for i in range(9):  # derak serpih menyusul
        at = rng.uniform(0.02, 0.30); n = int(rng.uniform(0.02, 0.07) * SR)
        tt = np.arange(n) / SR
        seg = bandpass(rng.standard_normal(n), 700, 2600) * np.exp(-tt * 70) * rng.uniform(0.10, 0.30)
        start = int(at * SR); end = min(len(x), start + n); x[start:end] += seg[:end - start]
    fade = np.minimum(1.0, np.minimum(t, dur - t) / 0.012)
    return norm(x * fade, 0.62)

if __name__ == "__main__":
    save_ogg("boss_loop.ogg", boss_loop())
    save_ogg("tension_loop.ogg", tension_loop())
    save_wav("chain_rattle.wav", chain_rattle())
    save_wav("well_drip.wav", well_drip())
    save_wav("limb_break.wav", limb_break())
    print("audio v22 selesai")
