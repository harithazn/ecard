"""Writes every sound in audio/. Needs numpy and soundfile.

    python tools/make_audio.py            everything
    python tools/make_audio.py spring     just the tracks or effects whose names contain "spring"

One tune runs through the whole game (THEME). Each season, the night, the old works and the farewell play it their own way.
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import soundfile as sf

SR = 32000
OUT = Path(__file__).resolve().parent.parent / "audio"
NOTE = {n: i for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}


def hz(name, shift=0):
    return 440.0 * 2 ** ((NOTE[name[:-1]] - 9 + (int(name[-1]) - 4) * 12 + shift) / 12)


# Sixteen bars in three, as (note, beats).
THEME = [
    [("F#4", 1), ("A4", 1), ("D5", 1)], [("C#5", 1.5), ("B4", 1.5)], [("B4", 1), ("D5", 1), ("G5", 1)], [("F#5", 1), ("E5", 2)],
    [("F#5", 1.5), ("E5", .5), ("D5", 1)], [("C#5", 1), ("A4", 2)], [("B4", 1), ("C#5", 1), ("D5", 1)], [("E5", 3)],
    [("D5", 1), ("F#5", 1), ("B5", 1)], [("A5", 1.5), ("F#5", 1.5)], [("G5", 1), ("F#5", .5), ("E5", .5), ("D5", 1)], [("F#5", 2), ("A4", 1)],
    [("G4", 1), ("B4", 1), ("E5", 1)], [("D5", 1.5), ("B4", 1.5)], [("C#5", 1), ("E5", 1), ("C#5", 1)], [("D5", 3)],
]
CHORDS = [
    ["D3", "A3", "F#4"], ["B2", "F#3", "D4"], ["G2", "D3", "B3"], ["A2", "E3", "C#4"], ["D3", "A3", "F#4"], ["F#2", "C#3", "A3"], ["G2", "D3", "B3"], ["A2", "E3", "C#4"],
    ["B2", "F#3", "D4"], ["F#2", "C#3", "A3"], ["G2", "D3", "B3"], ["D3", "A3", "F#4"], ["E2", "B2", "G3"], ["G2", "D3", "B3"], ["A2", "E3", "C#4"], ["D3", "A3", "F#4"],
]


def env(n, a, r, curve=4.0):
    e = np.ones(n)
    a = max(1, int(a * SR))
    e[:a] = np.linspace(0, 1, a)[: n if n < a else a]
    return e * np.exp(-np.linspace(0, curve, n)) if r is None else e * np.minimum(1, np.linspace(n / (r * SR), 0, n))


def pluck(f, d, bright=0.5, rng=np.random.default_rng(3)):
    n = int(SR * d)
    p = max(2, int(SR / f))
    buf = rng.uniform(-1, 1, p)
    for _ in range(int((1 - bright) * 6) + 1):
        buf = (buf + np.roll(buf, 1)) / 2
    out = np.empty(n)
    # Karplus and Strong, one period at a time.
    k = 0
    damp = 0.996 - 0.00001 * f
    while k < n:
        m = min(p, n - k)
        out[k:k + m] = buf[:m]
        buf = damp * 0.5 * (buf + np.roll(buf, 1))
        k += m
    return out * env(n, 0.002, 0.08) * 0.8


def partials(f, d, spec, curve, a=0.003):
    n = int(SR * d)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for mult, amp, dec in spec:
        if f * mult < SR / 2.2:
            out += amp * np.sin(2 * np.pi * f * mult * t) * np.exp(-t * dec)
    return out * env(n, a, 0.05) * curve


def kalimba(f, d): return partials(f, max(d, 1.4), [(1, 1, 3.2), (2.0, .18, 5), (5.4, .22, 14)], 0.55)
def musicbox(f, d): return partials(f * 2, max(d, 1.8), [(1, .9, 2.6), (3.0, .22, 6), (6.3, .10, 12)], 0.42)
def piano(f, d): return partials(f, max(d, 2.2), [(1, 1, 1.5), (2.001, .5, 2.2), (3.003, .22, 3.1), (4.01, .10, 4.2), (5.02, .05, 6)], 0.50, 0.006)


def reed(f, d, vib=0.006):
    n = int(SR * (d + 0.12))
    t = np.arange(n) / SR
    ph = 2 * np.pi * f * t + vib * f / 5.2 * np.sin(2 * np.pi * 5.2 * t) * np.minimum(1, t / 0.4)
    out = np.sin(ph) + .32 * np.sin(3 * ph) + .10 * np.sin(5 * ph) + .05 * np.sin(2 * ph)
    return out * env(n, 0.06, 0.14) * 0.34


def whistle(f, d):
    n = int(SR * (d + 0.08))
    t = np.arange(n) / SR
    ph = 2 * np.pi * f * t + 0.011 * f / 5.8 * np.sin(2 * np.pi * 5.8 * t) * np.minimum(1, t / 0.25)
    air = np.random.default_rng(1).normal(0, 1, n)
    air = np.convolve(air, np.ones(6) / 6, "same") * 0.05
    return (np.sin(ph) + .06 * np.sin(2 * ph) + air) * env(n, 0.035, 0.09) * 0.34


def pad(f, d, warm=5):
    n = int(SR * (d + 0.9))
    t = np.arange(n) / SR
    out = np.zeros(n)
    for det in (-0.0035, 0.0, 0.004):
        for h in range(1, warm + 1):
            out += np.sin(2 * np.pi * f * (1 + det) * h * t + h * det * 900) / h ** 1.7
    return out * env(n, 0.55, 0.9) * 0.09


def reverb(x, secs=1.8, wet=0.24, seed=5):
    r = np.random.default_rng(seed)
    n = int(SR * secs)
    out = []
    for c in range(2):
        ir = r.normal(0, 1, n) * np.exp(-np.linspace(0, 6.5, n))
        ir = np.convolve(ir, np.ones(5) / 5, "same")
        ir /= np.sqrt(np.sum(ir ** 2))
        m = len(x[c]) + n
        w = np.fft.irfft(np.fft.rfft(x[c], m) * np.fft.rfft(ir, m), m)
        d = np.concatenate([x[c], np.zeros(n)])
        out.append(d * (1 - wet * 0.4) + w * wet)
    return np.array(out)


class Track:
    def __init__(self, bpm, bars):
        self.beat = 60 / bpm
        self.n = int(bars * 3 * self.beat * SR)
        self.buf = np.zeros((2, self.n + SR * 8))

    def add(self, sig, beat, gain=1.0, pan=0.0):
        i = max(0, int(beat * self.beat * SR))
        sig = sig[: self.buf.shape[1] - i]
        self.buf[0, i:i + len(sig)] += sig * gain * (1 - max(0, pan))
        self.buf[1, i:i + len(sig)] += sig * gain * (1 + min(0, pan))

    def save(self, name, wet=0.24, secs=1.8, peak=0.72):
        x = reverb(self.buf, secs, wet)
        # Fold the ringing tail back onto the start, so the loop has no seam.
        loop = x[:, : self.n].copy()
        tail = x[:, self.n:]
        while tail.shape[1] > 0:
            m = min(self.n, tail.shape[1])
            loop[:, :m] += tail[:, :m]
            tail = tail[:, m:]
        loop /= np.max(np.abs(loop)) / peak
        write(name, loop.T)


def write(name, data):
    OUT.mkdir(exist_ok=True)
    with sf.SoundFile(OUT / f"{name}.ogg", "w", SR, data.shape[1] if data.ndim > 1 else 1, format="OGG", subtype="VORBIS") as f:
        f.set_clipping(True) if hasattr(f, "set_clipping") else None
        for i in range(0, len(data), SR):
            f.write(data[i:i + SR])


def melody(tr, voice, start=0, shift=0, gain=1.0, pan=0.0, bars=range(16), skip=0.0, seed=1):
    r = np.random.default_rng(seed)
    for b in bars:
        at = (start + b) * 3
        for name, beats in THEME[b]:
            if r.random() >= skip:
                tr.add(voice(hz(name, shift), beats * tr.beat), at + r.normal(0, 0.012), gain * r.uniform(0.86, 1.0), pan)
            at += beats


def arpeggio(tr, voice, start, pattern, shift=0, gain=0.5, pan=0.0, seed=2):
    r = np.random.default_rng(seed)
    for b, ch in enumerate(CHORDS):
        for beat, idx, up in pattern:
            tr.add(voice(hz(ch[idx], shift + 12 * up), 1.6), (start + b) * 3 + beat + r.normal(0, 0.008), gain * r.uniform(0.75, 1.0), pan)


def chords(tr, start, shift=0, gain=1.0, warm=5):
    for b, ch in enumerate(CHORDS):
        for i, n in enumerate(ch):
            tr.add(pad(hz(n, shift), 3 * tr.beat, warm), (start + b) * 3, gain, [-0.4, 0.3, 0.0][i])


WALTZ = [(0, 0, 0), (1, 1, 0), (1.5, 2, 0), (2, 1, 0), (2.5, 2, 0)]
ROLL = [(0, 0, 0), (.5, 1, 0), (1, 2, 0), (1.5, 0, 1), (2, 2, 0), (2.5, 1, 0)]
STRUM = [(0, 0, 0), (1, 1, 0), (1.03, 2, 0), (1.06, 0, 1), (2, 1, 0), (2.03, 2, 0), (2.06, 0, 1)]


def m_title():
    t = Track(80, 32)
    guitar = lambda f, d: pluck(f, d, 0.35)
    for s in (0, 16):
        arpeggio(t, guitar, s, ROLL, gain=0.42, pan=-0.25, seed=2 + s)
        chords(t, s, gain=0.9)
    melody(t, musicbox, 0, gain=0.9, pan=0.15)
    melody(t, reed, 16, gain=0.8, pan=0.1)
    melody(t, musicbox, 16, shift=12, gain=0.25, skip=0.35)
    t.save("music_title", 0.30)


def m_spring():
    t = Track(104, 32)
    guitar = lambda f, d: pluck(f, d, 0.55)
    for s in (0, 16):
        arpeggio(t, guitar, s, WALTZ, gain=0.5, pan=-0.3, seed=4 + s)
    melody(t, kalimba, 0, gain=0.9, pan=0.2)
    melody(t, whistle, 16, shift=12, gain=0.55, pan=0.1)
    melody(t, kalimba, 16, gain=0.45, skip=0.4, pan=0.3)
    chords(t, 16, gain=0.45, warm=3)
    t.save("music_spring", 0.20)


def m_summer():
    t = Track(116, 32)
    uke = lambda f, d: pluck(f * 2, min(d, .8), 0.75)
    for s in (0, 16):
        arpeggio(t, uke, s, STRUM, gain=0.42, pan=-0.2, seed=6 + s)
        for b, ch in enumerate(CHORDS):
            t.add(pluck(hz(ch[0]) / 1.0, 1.2, 0.2), (s + b) * 3, 0.65, 0.1)
    melody(t, whistle, 0, shift=12, gain=0.62, pan=0.1)
    melody(t, reed, 16, gain=0.62, pan=0.15)
    melody(t, whistle, 16, shift=12, gain=0.3, skip=0.45, pan=-0.2)
    t.save("music_summer", 0.16)


def m_autumn():
    t = Track(84, 32)
    guitar = lambda f, d: pluck(f, d, 0.3)
    for s in (0, 16):
        arpeggio(t, guitar, s, ROLL, shift=-2, gain=0.5, pan=-0.25, seed=8 + s)
    melody(t, reed, 0, shift=-2, gain=0.85, pan=0.1)
    melody(t, piano, 16, shift=-2, gain=0.55, pan=0.15)
    chords(t, 16, shift=-2, gain=0.8)
    t.save("music_autumn", 0.26)


def m_winter():
    t = Track(68, 32)
    for s in (0, 16):
        chords(t, s, shift=3, gain=1.0, warm=3)
    melody(t, musicbox, 0, shift=3, gain=0.7, skip=0.15, pan=0.2)
    melody(t, piano, 16, shift=3, gain=0.5, pan=-0.1)
    arpeggio(t, musicbox, 16, [(0, 0, 0), (1.5, 2, 0)], shift=3, gain=0.22, pan=0.35)
    t.save("music_winter", 0.36, 2.8)


def m_night():
    t = Track(60, 32)
    for s in (0, 16):
        chords(t, s, shift=-5, gain=0.8, warm=3)
    melody(t, kalimba, 0, shift=-5, gain=0.45, skip=0.45, pan=0.25, seed=12)
    melody(t, kalimba, 16, shift=7, gain=0.28, skip=0.6, pan=-0.3, seed=13)
    r = np.random.default_rng(4)
    for i in range(70):
        # Crickets, a long way off.
        n = int(SR * 0.5)
        tt = np.arange(n) / SR
        f = r.choice([3900, 4150, 4300])
        t.add(np.sin(2 * np.pi * f * tt) * (np.sin(2 * np.pi * 24 * tt) > 0.2) * np.hanning(n) * 0.018, r.uniform(0, 94), 1.0, r.uniform(-0.8, 0.8))
    t.save("music_night", 0.34, 2.6)


def m_works():
    t = Track(66, 32)
    r = np.random.default_rng(9)
    for b in range(0, 32, 2):
        root = hz(["B1", "G1", "E1", "F#1"][b // 2 % 4])
        for k, g in ((1, 1.0), (1.5, .5), (2, .5), (3, .18)):
            t.add(pad(root * k * 2, 6 * t.beat, 4), b * 3, g * 1.3, r.uniform(-.4, .4))
    minor = {"F#4": "F4", "C#5": "C5", "F#5": "F5", "B4": "A#4", "B5": "A#5"}
    for s, skip in ((0, 0.62), (16, 0.5)):
        for b in range(16):
            at = (s + b) * 3
            for name, beats in THEME[b]:
                if r.random() > skip:
                    t.add(partials(hz(minor.get(name, name), -3), 2.6, [(1, .8, 1.9), (2.76, .35, 3.4), (5.4, .16, 7)], 0.4), at, 0.5, r.uniform(-.5, .5))
                at += beats
    for i in range(0, 96, 4):
        n = int(SR * .22)
        t.add(np.sin(2 * np.pi * 58 * np.arange(n) / SR) * np.exp(-np.linspace(0, 6, n)) * 0.5, i, 0.6)
    t.save("music_works", 0.42, 3.2)


def m_opening():
    t = Track(118, 32)
    beep = lambda f, d: partials(f, .22, [(1, .7, 9), (2, .2, 14), (4, .08, 20)], .5)
    for s in (0, 16):
        arpeggio(t, beep, s, [(i * .5, i % 3, i % 2) for i in range(6)], gain=0.5, pan=0.0, seed=1)
        chords(t, s, gain=0.5, warm=2)
    melody(t, piano, 16, gain=0.5, skip=0.25)
    t.save("music_opening", 0.22)


def m_farewell():
    t = Track(58, 32)
    melody(t, piano, 0, gain=0.8)
    arpeggio(t, piano, 0, [(0, 0, 0), (1, 1, 0), (2, 2, 0)], gain=0.32, pan=-0.15)
    chords(t, 8, gain=0.0)
    arpeggio(t, piano, 16, WALTZ, gain=0.34, pan=-0.15)
    chords(t, 16, gain=1.15, warm=6)
    melody(t, reed, 16, gain=0.55, pan=0.15)
    melody(t, piano, 16, gain=0.55)
    t.save("music_farewell", 0.34, 2.8)


# Effects ----------------------------------------------------------------------

R = np.random.default_rng(21)


def noise(d, low=1, high=0):
    """low: smoothing samples. high: removes what a longer smoothing would keep."""
    x = R.normal(0, 1, int(SR * d))
    x = np.convolve(x, np.ones(low) / low, "same") * np.sqrt(low)
    if high:
        x = x - np.convolve(x, np.ones(high) / high, "same")
    return x


def dec(x, k): return x * np.exp(-np.linspace(0, k, len(x)))
def sweep(a, b, d, k=5): 
    n = int(SR * d)
    f = np.geomspace(a, b, n)
    return dec(np.sin(2 * np.pi * np.cumsum(f) / SR), k)


def mix(*parts):
    parts = [(max(0.0, at), x) for at, x in parts]
    n = max(int(SR * at) + len(x) for at, x in parts)
    out = np.zeros(n)
    for at, x in parts:
        i = int(SR * at)
        out[i:i + len(x)] += x
    return out


def chime(names, gap=0.09, voice=kalimba): return mix(*[(i * gap, voice(hz(n), 0.9)) for i, n in enumerate(names)])


def effects():
    fx = {
        "step_grass": dec(noise(.11, 5, 60), 7) * .5, "step_stone": mix((0, dec(noise(.05, 2, 20), 9) * .5), (0, sweep(210, 110, .06, 7) * .5)),
        "step_wood": mix((0, sweep(190, 120, .10, 8)), (0, dec(noise(.04, 4), 9) * .25)),
        "dig": mix((0, dec(noise(.20, 9, 120), 7) * .9), (.0, sweep(130, 60, .14, 5) * .8), (.09, dec(noise(.16, 5, 50), 8) * .35)),
        "thud": sweep(150, 70, .14, 7), "pour": mix(*[(i * .035, sweep(R.uniform(700, 1500), R.uniform(1500, 2600), .07, 5) * .22) for i in range(11)], (0, dec(noise(.5, 2, 12), 4) * .12)),
        "refill": mix(*[(i * .05, sweep(300 + i * 45, 520 + i * 70, .09, 5) * .45) for i in range(11)]),
        "swish": noise(.16, 3, 24) * np.hanning(int(SR * .16)) * .5, "cut": mix((0, noise(.13, 2, 14) * np.hanning(int(SR * .13)) * .6), (.05, dec(noise(.12, 4, 40), 8) * .5)),
        "chop": mix((0, sweep(330, 140, .12, 8)), (0, dec(noise(.06, 3, 30), 9) * .7)),
        "fell": mix((0, dec(noise(.5, 12, 200), 3) * .7), (.12, dec(noise(.35, 3, 30), 5) * .35), (.35, sweep(95, 45, .35, 5) * 1.2), (.36, dec(noise(.4, 7, 90), 6) * .7)),
        "crack": mix((0, dec(noise(.07, 1, 8), 9) * .6), (0, sweep(900, 500, .05, 6) * .35), (0, sweep(190, 110, .08, 7) * .7)),
        "shatter": mix((0, dec(noise(.25, 4, 50), 5) * .8), (0, sweep(160, 60, .2, 5)), *[(R.uniform(.02, .25), dec(noise(.05, 2, 16), 8) * .4) for _ in range(6)]),
        "pop": sweep(380, 820, .09, 5) * .8, "pick": mix((0, sweep(520, 980, .07, 5) * .6), (.05, kalimba(hz("A5"), .4) * .6)),
        "plant": mix((0, dec(noise(.10, 8, 90), 7) * .6), (.03, sweep(240, 340, .07, 6) * .4)), "place": mix((0, sweep(170, 95, .10, 7)), (0, dec(noise(.05, 4), 9) * .4)),
        "no": mix((0, sweep(230, 190, .09, 5) * .5), (.10, sweep(190, 150, .12, 5) * .5)), "harvest": mix((0, dec(noise(.07, 3, 24), 8) * .4), (.03, chime(["D5", "A5"], .07) * .8)),
        "click": mix((0, sweep(900, 700, .03, 6) * .5)), "page": noise(.22, 2, 10) * np.hanning(int(SR * .22)) ** 2 * .45, "coin": chime(["B5", "E6"], .06, musicbox) * .9,
        "craft": mix((0, sweep(520, 430, .05, 7) * .7), (.13, sweep(520, 430, .05, 7) * .7), (.26, sweep(640, 560, .06, 7) * .8), (.34, chime(["D5", "F#5"], .06) * .6)),
        "build": mix(*[(i * .21 + R.uniform(-.02, .02), mix((0, sweep(300, 150, .08, 8)), (0, dec(noise(.04, 3), 9) * .5))) for i in range(7)]),
        "quest": chime(["D5", "F#5", "A5", "D6"], .10), "level": chime(["D5", "A5", "B5", "D6", "F#6"], .075, musicbox), "gift": chime(["F#5", "B5", "D6"], .08, musicbox) * .8,
        "eat": mix(*[(i * .13, dec(noise(.07, 4, 36), 7) * .6) for i in range(3)]), "open": mix((0, sweep(160, 260, .22, 2.5) * .35), (.02, dec(noise(.2, 10, 120), 4) * .4), (.22, sweep(150, 90, .08, 7) * .6)),
        "wind": mix(*[(i * .055, dec(noise(.02, 1, 6), 7) * .5) for i in range(9)], (.5, musicbox(hz("A4"), .5) * .5)),
        "hen": mix(*[(at, sweep(f, f * 1.3, d, 3) * .4 * (1 + .5 * np.sign(np.sin(np.linspace(0, d * 260, int(SR * d)))))) for at, f, d in ((0, 620, .09), (.13, 660, .09), (.27, 760, .22))]),
        "goat": (lambda n: np.sin(2 * np.pi * np.cumsum(430 + 26 * np.sign(np.sin(np.linspace(0, 62, n)))) / SR) * np.hanning(n) * .5)(int(SR * .62)),
        "lever": mix((0, dec(noise(.03, 2), 8) * .5), (.05, sweep(260, 170, .10, 6)), (.14, dec(noise(.05, 3, 20), 8) * .8), (.14, sweep(120, 80, .12, 6))),
        "stairs": mix(*[(i * .17, sweep(150 - i * 8, 90, .09, 7) * (1 - i * .12)) for i in range(6)]), "clatter": mix(*[(at, mix((0, dec(noise(.04, 2, 14), 7) * .5), (0, sweep(700, 560, .05, 6) * .3))) for at in (0, .09, .15, .19)]),
        "bot_happy": mix((0, sweep(700, 950, .09, 3) * .4), (.11, sweep(950, 1250, .12, 3) * .4)), "caught": mix((0, sweep(980, 980, .11, 1) * .4), (.15, sweep(780, 780, .11, 1) * .4), (.30, sweep(580, 520, .24, 2) * .45)),
        "cast": noise(.34, 2, 14) * np.hanning(int(SR * .34)) ** 2 * .5, "plop": mix((0, sweep(300, 720, .08, 4) * .8), (.03, dec(noise(.12, 3, 24), 7) * .3)), "bite": mix((0, sweep(500, 260, .12, 4)), (.12, sweep(500, 260, .12, 4))),
        "splash": mix((0, dec(noise(.5, 3, 26), 5) * .7), *[(R.uniform(.05, .4), sweep(R.uniform(500, 900), R.uniform(900, 1700), .06, 5) * .3) for _ in range(7)]),
        "bell": partials(hz("D5"), 3.0, [(.5, .5, .9), (1, 1, 1.1), (1.19, .5, 1.5), (1.56, .35, 2), (2.0, .45, 2.2), (2.66, .25, 3), (3.76, .15, 5)], .5),
        "morning": chime(["A4", "D5", "F#5"], .16, kalimba) * .8, "wake": mix((0, sweep(60, 210, 1.1, .6) * .4), (.9, chime(["D4", "A4", "D5"], .2, musicbox))),
        "voice": partials(210, .07, [(1, .6, 9), (2, .5, 11), (3, .25, 14), (5, .12, 20)], .6), "voice_bot": mix((0, np.sign(np.sin(2 * np.pi * 180 * np.arange(int(SR * .07)) / SR)) * np.hanning(int(SR * .07)) * .25), (0, partials(360, .07, [(1, .5, 8)], .4))),
    }
    for k, v in fx.items():
        v = np.concatenate([v, np.zeros(int(SR * .02))])
        write(k, (v / max(1e-6, np.max(np.abs(v))) * 0.8).astype(np.float32))
    n = SR * 8
    wash = noise(8.0, 3, 40) * .5 + noise(8.0, 14, 300) * .35
    for _ in range(420):
        d = sweep(R.uniform(900, 2400), R.uniform(700, 1500), .02, 6) * R.uniform(.2, .9)
        i = R.integers(0, n - len(d))
        wash[i:i + len(d)] += d
    fade = np.linspace(0, 1, SR)
    wash[:SR] = wash[:SR] * fade + wash[-SR:] * (1 - fade)
    wash = wash[:-SR]
    write("rain", (wash / np.max(np.abs(wash)) * .6).astype(np.float32))


JOBS = {"title": m_title, "spring": m_spring, "summer": m_summer, "autumn": m_autumn, "winter": m_winter, "night": m_night, "works": m_works, "opening": m_opening, "farewell": m_farewell, "effects": effects}


def run(name):
    JOBS[name]()
    return name


if __name__ == "__main__":
    want = [j for j in JOBS if len(sys.argv) < 2 or any(a in j for a in sys.argv[1:])]
    with ProcessPoolExecutor() as ex:
        for n in ex.map(run, want):
            print("made", n)
