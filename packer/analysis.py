from __future__ import annotations

import numpy as np

from .audio import amplitude_to_db


def windowed_rms_db(
    audio: np.ndarray,
    sample_rate: int,
    window_ms: float,
    hop_ms: float,
) -> tuple[np.ndarray, np.ndarray, int, int]:
    """Return window-center times and dBFS RMS across samples and channels."""
    window_frames = max(1, round(sample_rate * window_ms / 1000.0))
    hop_frames = max(1, round(sample_rate * hop_ms / 1000.0))
    frames = audio.shape[0]
    starts = np.arange(0, frames, hop_frames, dtype=np.int64)
    rms = np.empty(starts.size, dtype=np.float32)
    for index, start in enumerate(starts):
        block = audio[start : min(start + window_frames, frames)]
        rms[index] = np.sqrt(np.mean(np.square(block, dtype=np.float64)))
    floor_amplitude = 10.0 ** (-160.0 / 20.0)
    rms_db = 20.0 * np.log10(np.maximum(rms, floor_amplitude))
    centers = (starts + np.minimum(window_frames, frames - starts) / 2.0) / sample_rate
    return centers.astype(np.float32), rms_db.astype(np.float32), window_frames, hop_frames
