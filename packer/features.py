"""Per-clip audio metrics: a numpy port of strudel-bench's lib/analyze.mjs (https://github.com/jonborchardt/strudel-bench), metric for metric, so a
clip's numbers are the ones strudel-bench's Verify card measures on a render. Plus a pitch estimate for tonal stems and a
words-per-second figure for phrases. `analyze_pack` writes them into each clip of a pack's manifest as `metrics`;
index.py turns them into strudel-bench's 0..1 axes and vocabulary words across the whole catalog.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

from .audio import read_audio
from .loops import bar_seconds

FRAME, HOP = 2048, 1024
ACTIVE_FRAME_DB = 40.0  # frames quieter than peak - 40 dB are ignored for spectral metrics
TONAL = ("bass", "guitar", "keys", "synth", "vocal", "drone")


def _r(x: float) -> int:  # JS Math.round
    return int(math.floor(x + 0.5))


def _frames(x: np.ndarray, size: int, hop: int) -> np.ndarray:
    if len(x) < size:
        return np.empty((0, size), x.dtype)
    idx = np.arange(0, len(x) - size + 1, hop)
    return x[idx[:, None] + np.arange(size)]


def _blocks(x: np.ndarray, size: int) -> np.ndarray:
    k = len(x) // size
    return x[: k * size].reshape(k, size)


def analyze(audio: np.ndarray, sr: int, cps: float, steps: int = 16) -> dict[str, float]:
    """strudel-bench's metrics for one clip. `cps` is cycles (bars) per second; `steps` the grid per bar (16 for 4/4)."""
    mono = audio.mean(axis=1) if audio.ndim == 2 else audio
    n = len(mono)
    peak = float(np.abs(mono).max())
    rms = float(np.sqrt(np.mean(mono ** 2)))
    crest = peak / (rms or 1e-9)
    clipped = float((np.abs(audio) >= 0.999).mean())

    # spectral metrics over active frames
    fr = _frames(mono, FRAME, HOP)
    on = fr[(np.sqrt((fr ** 2).mean(axis=1)) >= peak * 10 ** (-ACTIVE_FRAME_DB / 20)) & (peak > 0)]
    centroid = flatness = hi = lo = 0.0
    if len(on):
        win = 0.5 - 0.5 * np.cos(2 * np.pi * np.arange(FRAME) / FRAME)
        mag = np.abs(np.fft.rfft(on * win, axis=1))[:, 1:FRAME // 2] ** 2
        f = np.arange(1, FRAME // 2) * sr / FRAME
        tot = float(mag.sum())
        if tot:
            centroid = float((mag * f).sum() / tot)
            hi, lo = float(mag[:, f >= 4000].sum() / tot), float(mag[:, f < 150].sum() / tot)
        m = np.sqrt(mag) + 1e-12
        flatness = float(np.mean(np.exp(np.log(m).mean(axis=1)) / m.mean(axis=1)))

    # width: side/mid energy. pan: where the energy sits per 10 ms, weighted by energy, and how much it moves
    width, mean_pan, pan_std = 0.0, 0.5, 0.0
    if audio.ndim == 2 and audio.shape[1] >= 2:
        left, right = audio[:, 0], audio[:, 1]
        mid, side = float((((left + right) / 2) ** 2).sum()), float((((left - right) / 2) ** 2).sum())
        width = side / ((mid + side) or 1e-9)
        l2, r2 = (_blocks(left, _r(sr * 0.01)) ** 2).sum(1), (_blocks(right, _r(sr * 0.01)) ** 2).sum(1)
        w = l2 + r2
        p = np.where(w > 0, r2 / np.where(w > 0, w, 1), 0)
        if w.sum() > 0:
            mean_pan = float((w * p).sum() / w.sum())
            pan_std = math.sqrt(max(0.0, float((w * p * p).sum() / w.sum()) - mean_pan ** 2))

    # onsets: peaks in a 10 ms energy envelope's positive difference
    hop = _r(sr * 0.01)
    env = np.sqrt((_blocks(mono, hop) ** 2).mean(1))
    flux = np.maximum(0, env - np.concatenate(([0.0], env[:-1]))) if len(env) else env
    thr = float(flux.max()) * 0.25 if len(flux) else 0.0
    onset_times: list[float] = []
    last = -10
    for i in range(1, len(flux) - 1):
        if flux[i] > thr and flux[i] >= flux[i - 1] and flux[i] > flux[i + 1] and (not onset_times or i - last > 3):
            last = i
            onset_times.append(i * hop / sr)
    onsets_per_sec = len(onset_times) / (n / sr)

    # tail: energy in the last 10% of each bar vs the first 10%. A clip shorter than a bar (a hit) measures its own decay.
    cyc = min(_r(sr / cps), n)
    tenth = _r(cyc * 0.1)
    head = tail = 0.0
    cycles = 0
    for c in range(0, n - cyc + 1, cyc):
        head += float((mono[c:c + tenth] ** 2).sum())
        tail += float((mono[c + cyc - tenth:c + cyc] ** 2).sum())
        cycles += 1
    tail_ratio = tail / ((head + tail) or 1e-9) if cycles else 0.0

    # swing: mean lateness of onsets nearest an off-beat eighth, in eighths. jitter: std dev (ms) to the nearest sixteenth.
    sixteenth = 1 / cps / steps
    eighth = 2 * sixteenth
    late, dev = [], []
    for t in onset_times:
        k = _r(t / eighth)
        if k % 2 == 1:
            late.append(t / eighth - k)
        dev.append((t - _r(t / sixteenth) * sixteenth) * 1000)
    swing = max(0.0, float(np.mean(late))) if late else 0.0
    jitter = float(np.std(dev)) if dev else 0.0

    # novelty: 1 - mean correlation between consecutive half-bar envelopes. Half a bar so a one-bar loop still has a pair
    # and a 4/4 backbeat (kick-snare | kick-snare) reads as repetitive rather than alternating.
    per = _r(min(cyc, n) / 2 / hop)
    corrs = []
    c = 0
    while per and (c + 2) * per <= len(env):
        a, b = env[c * per:(c + 1) * per], env[(c + 1) * per:(c + 2) * per]
        da, db = float(((a - a.mean()) ** 2).sum()), float(((b - b.mean()) ** 2).sum())
        corrs.append(float(((a - a.mean()) * (b - b.mean())).sum()) / math.sqrt(da * db) if da and db else 1.0)
        c += 1
    novelty = 1 - float(np.mean(corrs)) if corrs else 0.0

    r = lambda x, d=3: round(float(x), d)  # noqa: E731
    return {"rms": r(rms, 4), "peak": r(peak), "clipped": r(clipped, 6), "crest": r(crest, 2), "onsetsPerSec": r(onsets_per_sec, 2),
            "centroidHz": _r(centroid), "highRatio": r(hi), "lowRatio": r(lo), "width": r(width), "meanPan": r(mean_pan),
            "panStd": r(pan_std), "tail": r(tail_ratio), "activeFrames": int(len(on)), "swing": r(swing), "jitter": r(jitter, 1),
            "novelty": r(novelty), "flatness": r(flatness, 4)}


def pitch(audio: np.ndarray, sr: int, lo_hz: float = 50.0, hi_hz: float = 1000.0) -> tuple[float, float] | None:
    """(median f0 in Hz, range in semitones between the 10th and 90th percentile) by autocorrelation over voiced frames,
    or None when fewer than a quarter of the active frames are periodic. ponytail: plain autocorrelation, octave errors
    happen; a pYIN-style tracker if register filtering proves too noisy."""
    mono = audio.mean(axis=1) if audio.ndim == 2 else audio
    size = 4096 if sr >= 22050 else 2048
    fr = _frames(mono, size, size // 2)
    peak = float(np.abs(mono).max())
    fr = fr[np.sqrt((fr ** 2).mean(axis=1)) >= peak * 10 ** (-ACTIVE_FRAME_DB / 20)]
    if not len(fr):
        return None
    fr = fr - fr.mean(axis=1, keepdims=True)
    ac = np.fft.irfft(np.abs(np.fft.rfft(fr, n=2 * size, axis=1)) ** 2, axis=1)[:, :size]
    r0 = ac[:, 0].copy()
    lags = np.arange(size)
    ac *= size / (size - lags)  # unbiased: a long lag sums fewer products, which would favour short lags (high pitches)
    lag_lo, lag_hi = int(sr / hi_hz), min(int(sr / lo_hz), size - 1)
    # the period is the highest peak after the autocorrelation first goes negative; before that dip a low note is still
    # near r0 at every short lag, and the global maximum would read as a note an octave or more too high
    neg = ac[:, 1:lag_hi + 1] < 0
    dip = neg.argmax(axis=1) + 1
    allowed = (lags[None, :] >= np.maximum(dip, lag_lo)[:, None]) & (lags[None, :] <= lag_hi)
    masked = np.where(allowed, ac, -np.inf)
    top = masked.max(axis=1)
    # the first peak as tall as the tallest (a multiple of the period ties it): the top of the first run of lags within
    # 90% of the maximum, not merely its rising edge
    tall = masked >= 0.9 * top[:, None]
    after = lags[None, :] >= tall.argmax(axis=1)[:, None]
    first_run = tall & after & ~(np.cumsum(~tall & after, axis=1) > 0)
    best = np.where(first_run, masked, -np.inf).argmax(axis=1)
    conf = top / np.where(r0 > 0, r0, 1)
    voiced = neg.any(axis=1) & (conf > 0.7) & (r0 > 0)
    if voiced.sum() < max(2, len(fr) / 4):
        return None
    f0 = sr / best[voiced]
    p10, p90 = np.percentile(f0, [10, 90])
    return round(float(np.median(f0)), 1), round(12 * math.log2(p90 / p10), 1)


def analyze_pack(pack_dir: Path) -> dict:
    """Fill `metrics` on every clip of the pack's manifest from the wavs on disk and write it back."""
    path = pack_dir / "manifest.json"
    m = json.loads(path.read_text(encoding="utf-8"))
    song = m["song"]
    cps = 1 / bar_seconds(song["bpm"], song["beats_per_bar"])
    steps = int(round(song["beats_per_bar"] * 4))
    for s in m["stems"]:
        for c in s["clips"]:
            audio, info = read_audio(pack_dir / c["file"])
            met = analyze(audio, info.samplerate, cps, steps)
            if s["role"] in TONAL:
                p = pitch(audio, info.samplerate)
                met["pitchHz"], met["pitchRange"] = p if p else (None, None)
            if c.get("transcript"):
                met["wordsPerSec"] = round(len(c["transcript"].split()) / c["seconds"], 2)
            c["metrics"] = met
    path.write_text(json.dumps(m, indent=1) + "\n", encoding="utf-8", newline="\n")
    return m
