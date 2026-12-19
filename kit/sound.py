"""Add an original soundtrack to a Reel made by reel.py: a light ukulele-style music bed plus comic sound effects.

usage:
  python3 sound.py IN.mp4 OUT.mp4 --panels N [--per S] [--no-music] [--no-default-cues] [--cue T:EFFECT ...]
  (leave out --per and it is worked out from the video length: (length - 2.5 s end card) / panels)

Effects: whoosh pop boing rimshot ding clang tear snore monkey slide
Default cues (timed to reel.py's layout: N panels of --per seconds, then a 2.5 s end card):
  a soft whoosh at each panel change, a "ba-dum-tss" rimshot 0.9 s into the last panel,
  and a ding on the end card. Extra --cue T:EFFECT entries add effects at T seconds.
Every sound is synthesised here (no samples or downloaded audio), so there is nothing to license.
The input video is copied untouched; only an AAC audio track is added.
"""
import os
import subprocess
import sys
import tempfile

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, fftconvolve, sosfilt

SR = 44100
rng = np.random.default_rng(7)


def secs(n):
    return np.arange(n) / SR


def bandpass(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], btype="band", fs=SR, output="sos"), x)


def highpass(x, f, order=2):
    return sosfilt(butter(order, f, btype="high", fs=SR, output="sos"), x)


def lowpass(x, f, order=2):
    return sosfilt(butter(order, f, btype="low", fs=SR, output="sos"), x)


# ---------- instruments ----------

def pluck(freq, dur, decay=0.996, bright=0.55):
    """Karplus-Strong plucked string (ukulele-ish)."""
    n = int(dur * SR)
    N = max(2, int(round(SR / freq)))
    y = np.zeros(n + N + 1)
    init = rng.uniform(-1, 1, N + 1)
    y[: N + 1] = np.convolve(init, [bright, 1 - bright], mode="same")
    i = N + 1
    while i < len(y):
        j = min(i + N, len(y))
        y[i:j] = decay * 0.5 * (y[i - N:j - N] + y[i - N - 1:j - N - 1])
        i = j
    out = y[:n] * np.exp(-secs(n) * 1.2)
    fade = min(n, int(0.01 * SR))
    out[-fade:] *= np.linspace(1, 0, fade)
    return out


def bass(freq, dur):
    n = int(dur * SR)
    t = secs(n)
    tone = np.sin(2 * np.pi * freq * t) + 0.25 * np.sin(4 * np.pi * freq * t)
    env = np.minimum(1, t / 0.01) * np.exp(-t * 3.0)
    return np.tanh(1.5 * tone * env) * 0.8


def bell(freq, dur, decay=2.5):
    n = int(dur * SR)
    t = secs(n)
    out = np.zeros(n)
    for ratio, amp in [(1, 1.0), (2.0, 0.45), (2.76, 0.3), (5.4, 0.15)]:
        out += amp * np.sin(2 * np.pi * freq * ratio * t) * np.exp(-t * decay * (1 + ratio * 0.3))
    return out * np.minimum(1, t / 0.003)


def shaker(dur=0.05):
    n = int(dur * SR)
    t = secs(n)
    return highpass(rng.uniform(-1, 1, n), 6000) * np.exp(-t * 60)


# ---------- sound effects ----------

def fx_whoosh(dur=0.45):
    n = int(dur * SR)
    noise = rng.uniform(-1, 1, n)
    out = np.zeros(n)
    y = 0.0
    for i in range(n):  # one-pole low-pass whose cutoff sweeps up then down
        frac = i / n
        fc = 400 + 3600 * np.sin(np.pi * frac)
        a = 1 - np.exp(-2 * np.pi * fc / SR)
        y += a * (noise[i] - y)
        out[i] = y
    return lowpass(highpass(out, 250), 5000) * np.hanning(n) * 1.6


def fx_pop(dur=0.07):
    n = int(dur * SR)
    t = secs(n)
    f = 900 * np.exp(-t * 30) + 250
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 50)


def fx_boing(dur=0.6):
    n = int(dur * SR)
    t = secs(n)
    f = 200 * (1 + 0.3 * np.sin(2 * np.pi * 11 * t) * np.exp(-t * 4)) * (1 + 0.4 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) + 0.3 * np.sin(2 * ph)) * np.exp(-t * 4) * np.minimum(1, t / 0.005)


def _tom(f0, f1, dur=0.25):
    n = int(dur * SR)
    t = secs(n)
    f = f1 + (f0 - f1) * np.exp(-t * 25)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14)
    click = highpass(rng.uniform(-1, 1, n), 2000) * np.exp(-t * 200) * 0.4
    return body + click


def fx_rimshot():
    """ba-dum-tss"""
    out = np.zeros(int(1.4 * SR))
    for start, sig, g in [(0.0, _tom(260, 190), 0.8), (0.17, _tom(200, 140), 0.8)]:
        s = int(start * SR)
        out[s:s + len(sig)] += g * sig
    s = int(0.34 * SR)
    n = len(out) - s
    t = secs(n)
    cym = highpass(rng.uniform(-1, 1, n), 5000, order=4) * np.exp(-t * 3.2)
    cym += 0.4 * bandpass(rng.uniform(-1, 1, n), 7000, 11000) * np.exp(-t * 2)
    kick = np.sin(2 * np.pi * np.cumsum(50 + 90 * np.exp(-t * 30)) / SR) * np.exp(-t * 9)
    out[s:] += 0.55 * cym + 0.7 * kick
    return out


def fx_ding():
    return bell(1046.5, 1.6, decay=2.0) * 0.8


def fx_clang():
    out = np.zeros(int(0.9 * SR))
    for start, fc in [(0.0, 620), (0.13, 845)]:
        n = len(out) - int(start * SR)
        t = secs(n)
        idx = 6 * np.exp(-t * 6)
        mod = np.sin(2 * np.pi * fc * 1.41 * t)
        sig = np.sin(2 * np.pi * fc * t + idx * mod) * np.exp(-t * 5)
        out[int(start * SR):] += 0.6 * sig
    return out


def fx_tear(dur=0.55):
    n = int(dur * SR)
    noise = highpass(rng.uniform(-1, 1, n), 1500)
    blocks = rng.random(n // 90 + 1) < 0.45
    crackle = np.repeat(blocks.astype(float), 90)[:n]
    crackle = lowpass(crackle, 400)
    env = np.minimum(1, secs(n) / 0.05) * np.where(secs(n) > dur - 0.05, 0.3, 1.0)
    return noise * (0.35 + crackle) * env


def fx_snore():
    out = np.zeros(int(2.2 * SR))
    n = int(1.2 * SR)
    t = secs(n)
    brown = np.cumsum(rng.uniform(-1, 1, n))
    brown = highpass(brown - brown.mean(), 60)
    brown /= np.abs(brown).max() + 1e-9
    flutter = 0.6 + 0.4 * np.sin(2 * np.pi * 28 * t)
    inhale = lowpass(brown, 700) * flutter * np.sin(np.pi * t / t[-1]) ** 2
    out[:n] += inhale
    m = int(0.8 * SR)
    t2 = secs(m)
    exhale = lowpass(rng.uniform(-1, 1, m), 900) * np.sin(np.pi * t2 / t2[-1]) ** 2 * 0.25
    out[int(1.3 * SR):int(1.3 * SR) + m] += exhale
    return out * 1.4


def _vowel(f0a, f0b, dur, formants):
    n = int(dur * SR)
    t = secs(n)
    f0 = f0a + (f0b - f0a) * t / dur
    ph = np.cumsum(f0) / SR
    src = 2 * (ph % 1) - 1 + 0.05 * rng.uniform(-1, 1, n)
    out = sum(g * bandpass(src, f * 0.8, f * 1.2) for f, g in formants)
    env = np.minimum(1, t / 0.02) * np.minimum(1, (dur - t) / 0.04)
    return out * env


def fx_monkey():
    """A cartoon 'ooh-ooh-aah-aah' (synthesised vowels, rising pitch)."""
    oo = [(320, 1.0), (800, 0.5)]
    aa = [(750, 1.0), (1150, 0.7)]
    sylls = [(oo, 380, 520, 0.16), (oo, 400, 560, 0.16), (aa, 520, 760, 0.22), (aa, 560, 820, 0.22)]
    out = np.zeros(int(1.1 * SR))
    t0 = 0.0
    for fm, a, b, d in sylls:
        s = int(t0 * SR)
        sig = _vowel(a, b, d, fm)
        out[s:s + len(sig)] += sig
        t0 += d + 0.05
    return out / (np.abs(out).max() + 1e-9)


def fx_slide(dur=0.7):
    """Slide whistle going up."""
    n = int(dur * SR)
    t = secs(n)
    f = 500 * (1600 / 500) ** (t / dur) * (1 + 0.012 * np.sin(2 * np.pi * 6 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    sig = np.sin(ph) + 0.15 * np.sin(2 * ph) + 0.03 * rng.uniform(-1, 1, n)
    env = np.minimum(1, t / 0.03) * np.minimum(1, (dur - t) / 0.06)
    return sig * env


FX = {"whoosh": fx_whoosh, "pop": fx_pop, "boing": fx_boing, "rimshot": fx_rimshot,
      "ding": fx_ding, "clang": fx_clang, "tear": fx_tear, "snore": fx_snore,
      "monkey": fx_monkey, "slide": fx_slide}
FX_GAIN = {"whoosh": 0.14, "pop": 0.35, "boing": 0.4, "rimshot": 0.55, "ding": 0.3,
           "clang": 0.4, "tear": 0.45, "snore": 0.5, "monkey": 0.45, "slide": 0.3}


# ---------- music bed ----------

def music(dur, bpm=104):
    """Original loop: C - G - Am - F with an island strum, bass on 1 and 3, a shaker, and a soft bell motif."""
    n = int(dur * SR) + SR
    out = np.zeros(n)
    beat = 60 / bpm
    eighth = beat / 2
    chords = [  # ukulele voicings (G C E A tuning), bass root
        ((392.0, 261.6, 329.6, 523.3), 130.8),   # C
        ((392.0, 293.7, 392.0, 493.9), 98.0),    # G
        ((440.0, 261.6, 329.6, 440.0), 110.0),   # Am
        ((440.0, 261.6, 349.2, 440.0), 87.3),    # F
    ]
    strum = {0: ("D", 1.0), 2: ("D", 0.8), 3: ("U", 0.55), 5: ("U", 0.55), 6: ("D", 0.8), 7: ("U", 0.5)}
    motif = [(0, 659.3), (1, 784.0), (2, 880.0), (3, 784.0), (4, 659.3), (6, 587.3)]  # in eighths, 2-bar phrase
    bar = 4 * beat
    nbars = int(np.ceil(dur / bar)) + 1

    def add(sig, start, gain):
        s = int(start * SR)
        if s >= n:
            return
        e = min(n, s + len(sig))
        out[s:e] += gain * sig[: e - s]

    for b in range(nbars):
        notes, root = chords[b % 4]
        t0 = b * bar
        for pos, (direction, vel) in strum.items():
            order = notes if direction == "D" else notes[::-1]
            for k, f in enumerate(order):
                add(pluck(f, 1.0), t0 + pos * eighth + k * 0.012, 0.16 * vel)
        add(bass(root, beat * 1.8), t0, 0.17)
        add(bass(root, beat * 1.8), t0 + 2 * beat, 0.13)
        for k in range(8):
            add(shaker(), t0 + k * eighth, 0.05 if k % 2 else 0.03)
        if b % 2 == 1:  # bell motif every other bar, quiet
            for pos, f in motif:
                add(bell(f, 0.9, decay=4.0), t0 + pos * eighth, 0.06)
    # small room reverb
    ir_n = int(0.7 * SR)
    ir = rng.uniform(-1, 1, ir_n) * np.exp(-secs(ir_n) / 0.18)
    ir = lowpass(ir, 5000)
    wet = fftconvolve(out, ir)[:n]
    wet *= 0.12 * np.abs(out).max() / (np.abs(wet).max() + 1e-9)
    out = out + wet
    return out[: int(dur * SR)]


# ---------- main ----------

def duration_of(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                        "default=nw=1:nk=1", path], capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def build_track(dur, panels, per, with_music=True, default_cues=True, cues=()):
    n = int(dur * SR)
    mix = np.zeros(n)
    duck = np.ones(n)
    all_cues = []
    if default_cues:
        for k in range(1, panels + 1):  # each panel change, and into the end card
            all_cues.append((k * per - 0.15, "whoosh"))
        all_cues.append(((panels - 1) * per + 0.9, "rimshot"))
        all_cues.append((panels * per + 0.35, "ding"))
    all_cues += list(cues)
    for t, name in sorted(all_cues):
        sig = FX[name]() * FX_GAIN[name]
        s = max(0, int(t * SR))
        e = min(n, s + len(sig))
        if s >= n:
            continue
        mix[s:e] += sig[: e - s]
        if name in ("rimshot", "boing", "clang", "tear", "snore", "monkey", "slide"):
            d0, d1 = max(0, s - int(0.05 * SR)), min(n, s + int(0.9 * SR))
            duck[d0:d1] = np.minimum(duck[d0:d1], 0.45)
    if with_music:
        bed = music(dur) * 0.55
        duck = lowpass(duck, 8)  # smooth the ducking
        bed *= duck
        fade_in = int(0.25 * SR)
        bed[:fade_in] *= np.linspace(0, 1, fade_in)
        fade_out = int(1.2 * SR)
        bed[-fade_out:] *= np.linspace(1, 0, fade_out) ** 2
        mix += bed
    peak = np.abs(mix).max() + 1e-9
    mix = mix / peak * 0.89
    return np.stack([mix, mix], axis=1).astype(np.float32)


def main():
    args = sys.argv[1:]
    opts = {"--panels": None, "--per": None}
    cues = []
    with_music, default_cues = True, True
    rest = []
    i = 0
    while i < len(args):
        a = args[i]
        if a in opts:
            opts[a] = args[i + 1]
            i += 2
        elif a == "--cue":
            t, name = args[i + 1].split(":")
            if name not in FX:
                sys.exit(f"unknown effect {name}; choose from {', '.join(FX)}")
            cues.append((float(t), name))
            i += 2
        elif a == "--no-music":
            with_music = False
            i += 1
        elif a == "--no-default-cues":
            default_cues = False
            i += 1
        else:
            rest.append(a)
            i += 1
    if len(rest) != 2 or opts["--panels"] is None:
        sys.exit(__doc__)
    src, out = rest
    dur = duration_of(src)
    panels = int(opts["--panels"])
    per = float(opts["--per"]) if opts["--per"] else (dur - 2.5) / panels
    track = build_track(dur, panels, per, with_music, default_cues, cues)
    tmp = tempfile.mkdtemp()
    wav = os.path.join(tmp, "track.wav")
    wavfile.write(wav, SR, track)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-i", wav, "-map", "0:v:0", "-map", "1:a:0",
                    "-c:v", "copy", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11,alimiter=limit=0.84:level=false", "-ar", "44100", "-c:a", "aac",
                    "-b:a", "160k", "-shortest", "-movflags", "+faststart", out], check=True)
    print(out, round(dur, 2), "s with sound")


if __name__ == "__main__":
    main()
