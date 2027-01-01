"""Cuts the filmed shots into one trailer.

    python tools/clip.py folder-of-shots out.mp4        (needs numpy, soundfile, pillow and ffmpeg)

Film each shot first with tools/clip.gd. Every effect heard is the game's own, on the frame it was played.
"""
import glob
import json
import os
import subprocess
import sys

import numpy as np
import soundfile as sf
from PIL import Image

FPS, RATE = 30, 48000
SHOTS = ["arrive", "ivy", "robot", "row", "ruin", "mended", "baker", "fish", "works", "fair", "snow", "hill", "end"]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_cache = {}


def sound(name, pitch=1.0):
    """Two channels at 48 kHz, sped up or slowed down the way the game does it."""
    if name not in _cache:
        x, r = sf.read(f"{ROOT}/audio/{name}.ogg", always_2d=True)
        _cache[name] = (np.repeat(x, 2, 1) if x.shape[1] == 1 else x[:, :2], r)
    x, r = _cache[name]
    n = int(len(x) * RATE / r / pitch)
    at = np.linspace(0, len(x) - 1, n)
    return np.stack([np.interp(at, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)


def main(src, out):
    frames, heard, dark, start = [], [], [], 0
    for s in SHOTS:
        fs = sorted(glob.glob(f"{src}/{s}/*.jpg"))
        log = json.load(open(f"{src}/{s}/sound.json"))
        assert len(fs) == log["frames"], f"{s}: {len(fs)} frames on disk, {log['frames']} filmed"
        heard += [(start + e[0], e[1], e[2], e[3]) for e in log["heard"]]
        if s == "works":
            # "You have been tidied": the music stops dead until the next shot.
            black = [i for i, f in enumerate(fs) if np.asarray(Image.open(f).resize((32, 18)).convert("L")).mean() < 14]
            if black:
                dark = [start + black[0] - 6, start + len(fs)]
        frames += fs
        start += len(fs)
    total = len(frames) / FPS
    n = int(total * RATE)
    t = np.arange(n) / RATE

    music = sound("music_title")
    music = np.resize(music, (n, 2)) if len(music) < n else music[:n]
    level = np.full(n, 0.34) * np.clip(t / 0.6, 0, 1) * np.clip((total - t) / 2.2, 0, 1)
    if dark:
        a, b = dark[0] / FPS, dark[1] / FPS
        level *= np.clip(np.maximum((a - t) / 0.10, (t - b) / 0.25), 0, 1)
    mix = music * level[:, None]
    for f, name, db, pitch in heard:
        x = sound(name, pitch) * 10 ** (db / 20) * 0.8
        i = int(f / FPS * RATE)
        x = x[:max(0, n - i)]
        mix[i:i + len(x)] += x
    mix = np.tanh(mix * 1.1)
    wav = f"{src}/mix.wav"
    sf.write(wav, mix, RATE)
    lst = f"{src}/frames.txt"
    with open(lst, "w") as f:
        f.writelines(f"file '{p}'\nduration {1 / FPS:.6f}\n" for p in frames)
    fade = f"fade=t=in:st=0:d=0.4,fade=t=out:st={total - 0.9:.2f}:d=0.9,format=yuv420p"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-r", str(FPS), "-i", lst, "-i", wav, "-vf", fade, "-r", str(FPS),
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "-ar", str(RATE),
                    "-movflags", "+faststart", "-shortest", out], check=True)
    print(f"{out}: {total:.1f} s, {len(frames)} frames, {len(heard)} sounds, {os.path.getsize(out) / 1e6:.1f} MB")


if __name__ == "__main__":
    main(*sys.argv[1:3])
