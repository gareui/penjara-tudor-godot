#!/usr/bin/env python3
"""Audit audio Penjara Tudor v22: static/clipping/loop seam/DC.

Static = noise broadband: flatness spektral tinggi + energi HF besar.
Lulus: peak < 0.85, flatness jendela-aktif < 0.30, HF(>6kHz) < 5%, |DC| < 0.01,
seam loop ogg < 0.02. Jalankan: python3 tools/audit_audio_v22.py
"""
import glob, os, subprocess, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows, bad = [], []
for f in sorted(glob.glob(os.path.join(ROOT, "assets", "audio", "*"))):
    if f.endswith(".import"):
        continue
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", f, "-f", "f32le",
                          "-ac", "1", "-ar", "22050", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, dtype=np.float32).astype(np.float64)
    if len(x) == 0:
        bad.append((f, "kosong")); continue
    rms = float(np.sqrt(np.mean(x * x))); peak = float(np.max(np.abs(x)))
    X = np.abs(np.fft.rfft(x * np.hanning(len(x)))) + 1e-12
    # flatness per jendela aktif 46ms (SFX pendek berjedah tidak dihukum);
    # static sejati = broadband sustained di jendela keras.
    flats = []
    for i in range(0, len(x) - 1024, 512):
        seg = x[i:i + 1024]
        if np.sqrt(np.mean(seg * seg)) < peak * 0.08:
            continue
        S = np.abs(np.fft.rfft(seg * np.hanning(1024))) + 1e-12
        flats.append(float(np.exp(np.mean(np.log(S))) / np.mean(S)))
    flat = float(np.median(flats)) if flats else 0.0
    freqs = np.fft.rfftfreq(len(x), 1 / 22050)
    hf = float(np.sum(X[freqs > 6000] ** 2) / np.sum(X ** 2))
    seam = abs(float(x[0] - x[-1])); dc = abs(float(np.mean(x)))
    name = os.path.basename(f)
    rows.append((name, len(x) / 22050, 20 * np.log10(rms + 1e-9), peak, flat, hf * 100, seam, dc))
    if peak >= 0.85: bad.append((name, "clipping peak %.2f" % peak))
    if flat >= 0.30: bad.append((name, "flatness %.3f mirip static" % flat))
    if hf >= 0.05: bad.append((name, "HF %.1f%%" % (hf * 100)))
    if dc >= 0.01: bad.append((name, "DC %.4f" % dc))
    if name.endswith(".ogg") and seam >= 0.02: bad.append((name, "seam loop %.3f" % seam))

print("%-22s %6s %7s %6s %7s %6s %7s %7s" % ("file", "dtk", "rms dB", "peak", "flat", "HF%", "seam", "DC"))
for r in rows:
    print("%-22s %6.2f %7.1f %6.2f %7.3f %6.2f %7.3f %7.4f" % r)
if bad:
    print("GAGAL:", bad); sys.exit(1)
print("AUDIT AUDIO LULUS:", len(rows), "file, tanpa static/clipping/seam kasar")
