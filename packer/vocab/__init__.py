"""strudel-bench's vocabulary, copied from https://github.com/jonborchardt/strudel-bench lib/ (descriptors.json, overlays.json). Refresh by copying
again; the words are theirs so a shopper's request and strudel-bench's own describeAxes agree."""
from __future__ import annotations

import json
from pathlib import Path

_HERE = Path(__file__).parent
DESCRIPTORS: dict[str, dict[str, float]] = json.loads((_HERE / "descriptors.json").read_text(encoding="utf-8"))
OVERLAYS: dict[str, dict[str, float]] = json.loads((_HERE / "overlays.json").read_text(encoding="utf-8"))

# axis -> the metric that measures it, as declared in strudel-bench's lib/axes.mjs (drive has none there; register is ours, from pitch)
AXES = {"density": "onsetsPerSec", "brightness": "centroidHz", "weight": "lowRatio", "space": "tail", "articulation": "crest",
        "aggression": "flatness", "groove": "swing", "variation": "novelty", "organicness": "jitter", "width": "width",
        "register": "pitchHz"}


def describe(axes: dict[str, float | None], min_dist: float = 0.15) -> list[str]:
    """Port of strudel-bench's describeAxes: for each axis at least `min_dist` from .5, the descriptor whose main axis it is,
    in that direction; "very" when .35 or more away."""
    words = []
    for axis, v in axes.items():
        if v is None or abs(v - 0.5) < min_dist:
            continue
        direction = 1 if v > 0.5 else -1
        best, weight = None, 0.0
        for word, vec in DESCRIPTORS.items():
            d = vec.get(axis, 0)
            if (d > 0) - (d < 0) != direction:
                continue
            if all(abs(x) <= abs(d) for x in vec.values()) and abs(d) > weight:
                best, weight = word, abs(d)
        if best:
            words.append(f"very {best}" if abs(v - 0.5) >= 0.35 else best)
    return words


def moods(axes: dict[str, float | None], min_cos: float = 0.5, top: int = 2) -> list[str]:
    """Overlay words whose axis vector points the same way as the clip's (cosine over the overlay's own axes)."""
    out = []
    for word, vec in OVERLAYS.items():
        dot = sum(d * (axes.get(a) - 0.5) for a, d in vec.items() if axes.get(a) is not None)
        norm = (sum(d * d for d in vec.values()) * sum((axes.get(a) - 0.5) ** 2 for a in vec if axes.get(a) is not None)) ** 0.5
        if norm and dot / norm >= min_cos:
            out.append((dot / norm, word))
    return [w for _, w in sorted(out, reverse=True)[:top]]
