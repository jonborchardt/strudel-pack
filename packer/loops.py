"""Bar-aligned loop candidates: every stem starts at bar 1, so the MIDI tempo alone puts a grid on it."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Loop:
    start_bar: int  # 1-based
    bars: int
    start_s: float
    end_s: float


def bar_seconds(bpm: float, beats_per_bar: float) -> float:
    return 60.0 / bpm * beats_per_bar


def bar_loops(
    times: np.ndarray,
    rms_db: np.ndarray,
    threshold_db: float,
    bpm: float,
    beats_per_bar: float,
    duration_s: float,
    sizes: tuple[int, ...] = (1, 2, 4),
    min_active: float = 0.75,
) -> list[Loop]:
    """Non-overlapping windows of `sizes` bars whose RMS is above threshold for at least `min_active` of the time."""
    bar = bar_seconds(bpm, beats_per_bar)
    active = rms_db > threshold_db
    out: list[Loop] = []
    for size in sizes:
        start_bar = 1
        while (start_bar - 1 + size) * bar <= duration_s + 1e-6:
            start_s, end_s = (start_bar - 1) * bar, (start_bar - 1 + size) * bar
            inside = (times >= start_s) & (times < end_s)
            if inside.any() and active[inside].mean() >= min_active:
                out.append(Loop(start_bar, size, round(start_s, 6), round(end_s, 6)))
            start_bar += size
    return out
