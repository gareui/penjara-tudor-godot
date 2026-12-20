#!/usr/bin/env python3
"""Sim keseimbangan Penjara Tudor v22: playthrough manusia lemah -> Seq6.

Aproksimasi aturan scripts/main.gd (strategi sasar kepala + tusukan Sela,
telegraf dijaga, musuh acc 0.82 dmg*U(0.7,1.15), bleed kasar). Bukan
pengganti playtest HP; dipakai membandingkan kurva antar tahap.
Temuan v21: kepala HP18/eva0.55 + Sela 7-11 -> boss/miniboss mati
2-3 giliran. Tuning v22: kepala HP24/eva0.45, Sela 6-9, Penakar 1.45,
Sipir Sumur 1.95, Boss 2.2, minyak lentera +40 (ekonomi di laporan QC).
"""
import random, statistics

def battle(rng, pdmg, sela, scale, eva_mod=0.0, foe_dmg=None, shield=False):
    head = 24 * scale
    fd = foe_dmg or 7 * scale
    body, limbs = 70.0, {"kepala": 26, "lengan": 30, "kaki": 30, "torso": 44}
    turns = 0
    while head > 0 and body > 0 and limbs["kepala"] > 0 and limbs["torso"] > 0 and turns < 60:
        turns += 1
        if rng.random() < 0.45 + eva_mod:
            head -= pdmg * rng.uniform(0.85, 1.2) * (0.72 if shield else 1)
        if sela and rng.random() < 0.9:
            head -= rng.uniform(6, 9) * (0.72 if shield else 1)
        if head <= 0:
            break
        if turns % 3 == 0:
            continue  # JAGA: telegraf serangan nasib padam
        if rng.random() < 0.82:
            dmg = fd * rng.uniform(0.7, 1.15)
            limbs[rng.choice(list(limbs))] -= dmg
            body -= dmg * 0.55
            if rng.random() < 0.22:
                body -= 3.6
    return body > 0 and limbs["kepala"] > 0 and limbs["torso"] > 0, turns, max(body, 0)

CASES = [
    ("manusia vs penjaga 1.0", 8, False, 1.0, 0, None, False),
    ("manusia+Sela vs penjaga", 8, True, 1.0, 0, None, False),
    ("Seq9+Sela vs Penakar 1.45", 13, True, 1.45, 0, None, False),
    ("Seq7+Sela vs Sipir Sumur 1.95", 18, True, 1.95, -0.10, None, False),
    ("Seq9 sendirian vs Sipir Sumur", 13, False, 1.95, -0.10, None, False),
    ("Seq6+Sela vs Boss 2.2", 21, True, 2.2, 0, 7 * 2.2 * 1.18, False),
    ("Seq6+Sela vs Gema 2.35", 21, True, 2.35, 0.06, None, False),
    ("manusia sendirian vs Sipir Sumur (salah jalur)", 8, False, 1.95, -0.10, None, False),
]

if __name__ == "__main__":
    for name, pd, sela, sc, ev, fd, sh in CASES:
        rng = random.Random(22)
        res = [battle(rng, pd, sela, sc, ev, fd, sh) for _ in range(4000)]
        print("%-46s menang %5.1f%% giliran median %s body sisa median %.0f" % (
            name, sum(r[0] for r in res) / len(res) * 100,
            statistics.median(r[1] for r in res), statistics.median(r[2] for r in res)))
