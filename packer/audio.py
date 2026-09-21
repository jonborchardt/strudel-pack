from __future__ import annotations

import hashlib
import math
from pathlib import Path

import numpy as np
import soundfile as sf


def read_wav(path: Path) -> tuple[np.ndarray, sf._SoundFileInfo]:
    try:
        info = sf.info(path)
        audio, sample_rate = sf.read(path, dtype="float32", always_2d=True)
    except RuntimeError as exc:
        raise ValueError(f"unsupported or unreadable WAV: {path}: {exc}") from exc
    if info.format != "WAV":
        raise ValueError(f"unsupported container for {path}: {info.format}; expected WAV")
    if sample_rate <= 0 or audio.shape[0] == 0:
        raise ValueError(f"empty or invalid WAV: {path}")
    return audio, info


def amplitude_to_db(value: float, floor_db: float = -160.0) -> float:
    if value <= 0:
        return floor_db
    return max(floor_db, 20.0 * math.log10(value))


def signal_stats(audio: np.ndarray) -> tuple[float, float]:
    """(peak dBFS, rms dBFS) of a block; -160 for silence."""
    if audio.size == 0:
        return -160.0, -160.0
    peak = float(np.max(np.abs(audio)))
    rms = float(np.sqrt(np.mean(np.square(audio, dtype=np.float64))))
    return amplitude_to_db(peak), amplitude_to_db(rms)


def write_clip(path: Path, audio: np.ndarray, sample_rate: int, subtype: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    sf.write(path, audio, sample_rate, format="WAV", subtype=subtype)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()
