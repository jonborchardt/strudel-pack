import numpy as np

from packer.features import analyze, pitch
from packer.vocab import describe, moods

SR = 8000


def _stereo(x):
    return np.stack([x, x], axis=1).astype(np.float32)


def test_metrics_order_sensibly():
    t = np.arange(SR * 2) / SR
    tone = 0.3 * np.sin(2 * np.pi * 220 * t)
    hiss = 0.3 * np.sin(2 * np.pi * 3000 * t)
    clicks = np.zeros(SR * 2)
    clicks[:: SR // 4] = 1.0  # sixteen clicks over two seconds
    cps = 0.5  # one bar = two seconds
    a, b, c = (analyze(_stereo(x), SR, cps) for x in (tone, hiss, clicks))
    assert a["centroidHz"] < b["centroidHz"]  # brightness
    assert c["crest"] > a["crest"] and c["onsetsPerSec"] > a["onsetsPerSec"]  # articulation, density
    assert c["swing"] == 0 and c["novelty"] < 0.05  # dead on the grid, half-bars identical
    assert a["width"] == 0  # identical channels
    hz, rng = pitch(_stereo(tone), SR)
    assert abs(hz - 220) < 5 and rng < 1
    low, _ = pitch(_stereo(0.3 * np.sin(2 * np.pi * 55 * t)), SR)
    assert abs(low - 55) < 2  # a bass note must not read at the shortest lag
    assert pitch(_stereo(np.random.default_rng(1).normal(0, 0.3, SR * 2)), SR) is None


def test_words():
    assert describe({"brightness": 0.1, "density": 0.9, "space": 0.5}) == ["very dark", "very busy"]
    assert describe({"brightness": 0.3}) == ["dark"]
    assert "ominous" in moods({"brightness": 0.1, "register": 0.2, "space": 0.8, "density": 0.3})
