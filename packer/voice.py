"""Vocal stems -> phrases with transcripts. faster-whisper (CPU, int8) with its built-in silero VAD does the splitting."""
from __future__ import annotations

from typing import Any

import numpy as np

_models: dict[str, Any] = {}


def to_mono16k(audio: np.ndarray, sample_rate: int) -> np.ndarray:
    """Float32 mono at 16 kHz, what whisper wants. Linear interpolation is plenty for speech features."""
    mono = audio.mean(axis=1) if audio.ndim == 2 else audio
    if sample_rate == 16000:
        return mono.astype(np.float32)
    n = round(mono.shape[0] * 16000 / sample_rate)
    src = np.arange(mono.shape[0]) / sample_rate
    dst = np.arange(n) / 16000
    return np.interp(dst, src, mono).astype(np.float32)


def available() -> bool:
    try:
        import faster_whisper  # noqa: F401
        return True
    except ImportError:
        return False


def transcribe(audio: np.ndarray, sample_rate: int, model_size: str = "small", language: str = "en") -> list[dict[str, Any]]:
    """[{start, end, text, words: [{start, end, word}]}] with times in seconds of the source stem."""
    from faster_whisper import WhisperModel

    model = _models.get(model_size)
    if model is None:
        model = _models[model_size] = WhisperModel(model_size, device="cpu", compute_type="int8")
    # Sung, processed vocals score high on whisper's no-speech check and confuse its 30 s language guess, so the
    # defaults dropped whole stems (Letting You LV came back empty once, 23 segments the next run). Forcing the
    # language, loosening no_speech and not conditioning on the previous text roughly doubled the words found.
    segments, _info = model.transcribe(
        to_mono16k(audio, sample_rate),
        language=language,
        word_timestamps=True,
        vad_filter=True,
        vad_parameters={"min_silence_duration_ms": 500, "speech_pad_ms": 200},
        no_speech_threshold=0.9,
        condition_on_previous_text=False,
    )
    out = []
    for seg in segments:
        text = seg.text.strip()
        if not text:
            continue
        out.append({
            "start": round(seg.start, 3),
            "end": round(seg.end, 3),
            "text": text,
            "words": [{"start": round(w.start, 3), "end": round(w.end, 3), "word": w.word.strip()} for w in (seg.words or [])],
        })
    return out


def split_phrases(segments: list[dict[str, Any]], max_gap: float = 0.5, pad: float = 0.1) -> list[dict[str, Any]]:
    """Re-cut whisper segments into sample-sized phrases: a run of words with no gap longer than `max_gap`."""
    out = []
    for seg in segments:
        words = seg.get("words") or []
        if not words:
            out.append({k: seg[k] for k in ("start", "end", "text")} | {"words": []})
            continue
        run: list[dict[str, Any]] = []
        for w in words + [None]:
            if w is not None and (not run or w["start"] - run[-1]["end"] <= max_gap):
                run.append(w)
                continue
            out.append({
                "start": round(max(0.0, run[0]["start"] - pad), 3),
                "end": round(run[-1]["end"] + pad, 3),
                "text": " ".join(x["word"] for x in run),
                "words": run,
            })
            run = [w] if w is not None else []
    return out
