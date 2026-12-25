"""Write one Strudel pack for one song: clips on disk, strudel.json map, pack.json, manifest.json, LICENSE-ASSETS.md."""
from __future__ import annotations

import json
import shutil
import sys
import time
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from . import __version__, voice
from .analysis import windowed_rms_db
from .audio import read_audio, sha256, signal_stats, write_clip
from .licensing import LICENSE, write_asset_license
from .loops import bar_loops, bar_seconds
from .segmentation import active_windows_to_regions, merge_regions, pad_region, partition_short_regions
from .source import Song, section_at

HIT_ROLES = ("perc", "vocal", "other")  # roles where a detected burst is a sample in itself; loops cover the rest


@dataclass
class BuildConfig:
    sizes: tuple[int, ...] = (1, 2, 4)
    min_active: float = 0.75
    threshold_db: float = -55.0
    window_ms: float = 25.0
    hop_ms: float = 10.0
    merge_gap_ms: float = 300.0
    minimum_region_ms: float = 150.0
    pre_roll_ms: float = 30.0
    post_roll_ms: float = 200.0
    voice: bool = True
    whisper_model: str = "small"


def _log(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


def unchanged(song: Song, packs_dir: Path, cfg: BuildConfig) -> dict[str, Any] | None:
    """The existing manifest when this song's pack was built from these very stems with this very config, else None.

    So `build` can be re-run after dropping a new song folder into the source and only that song gets cut; the others
    cost one sha256 pass over their stems. A changed stem, a renamed stem or a different config rebuilds the song."""
    path = packs_dir / song.id / "manifest.json"
    if not path.exists():
        return None
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if manifest.get("config") != json.loads(json.dumps(asdict(cfg))):
        return None
    was = manifest.get("song", {})  # a tempo map added or changed since moves every bar line
    if (was.get("bpm"), was.get("beats_per_bar"), was.get("markers")) != (song.bpm, song.beats_per_bar, [list(m) for m in song.markers]):
        return None
    built = {s["name"]: (s["role"], s["sha256"]) for s in manifest.get("stems", [])}
    if set(built) != {s.name for s in song.stems}:
        return None
    if any(built[s.name][0] != s.role for s in song.stems):  # a role decides hits vs phrases, so a keyword change is a rebuild
        return None
    if any(built[s.name][1] != sha256(s.path) for s in song.stems):
        return None
    return manifest


def build_pack(song: Song, packs_dir: Path, cfg: BuildConfig, license: dict[str, str] = LICENSE) -> dict[str, Any]:
    pack_dir = packs_dir / song.id
    if pack_dir.exists():
        shutil.rmtree(pack_dir)  # generated output, ours to replace
    pack_dir.mkdir(parents=True)
    prefix = song.id.replace("-", "_")
    bar = bar_seconds(song.bpm, song.beats_per_bar)
    use_voice = cfg.voice and voice.available()
    stems_out: list[dict[str, Any]] = []
    sample_map: dict[str, Any] = {}  # no _base: strudel then resolves files against the JSON's own URL
    defs: dict[str, Any] = {}

    for stem in song.stems:
        t0 = time.time()
        audio, info = read_audio(stem.path)
        sr, frames = info.samplerate, audio.shape[0]
        duration = frames / sr
        times, rms_db, window_frames, hop_frames = windowed_rms_db(audio, sr, cfg.window_ms, cfg.hop_ms)
        stem_key = stem.name.replace("-", "_")
        clips: list[dict[str, Any]] = []
        counters: dict[str, int] = {}

        def add(kind: str, start_s: float, end_s: float, bars: float, start_bar: int, **extra: Any) -> None:
            n = counters[kind] = counters.get(kind, 0) + 1
            clip_id = f"{stem.name}-{kind}-{n:03d}"
            sound = f"{prefix}_{stem_key}_{kind}_{n:03d}"
            rel = f"{stem.name}/{clip_id}.wav"
            block = audio[round(start_s * sr):round(end_s * sr)]
            write_clip(pack_dir / rel, block, sr, info.subtype)
            peak_db, clip_rms = signal_stats(block)
            clips.append({
                "id": clip_id, "sound": sound, "kind": kind, "file": rel,
                "startSeconds": round(start_s, 6), "endSeconds": round(end_s, 6),
                "seconds": round(end_s - start_s, 6), "startBar": start_bar, "bars": bars,
                "section": section_at(song, start_bar), "rmsDb": round(clip_rms, 2), "peakDb": round(peak_db, 2),
                **extra,
            })

        for loop in bar_loops(times, rms_db, cfg.threshold_db, song.bpm, song.beats_per_bar, duration, cfg.sizes, cfg.min_active):
            add(f"l{loop.bars}", loop.start_s, loop.end_s, loop.bars, loop.start_bar)

        if stem.role == "vocal" and use_voice:
            for ph in voice.split_phrases(voice.transcribe(audio, sr, cfg.whisper_model)):
                end = min(ph["end"], duration)
                add("ph", ph["start"], end, round((end - ph["start"]) / bar, 3), int(ph["start"] // bar) + 1,
                    transcript=ph["text"], words=ph["words"])
        if stem.role in HIT_ROLES and "ph" not in counters:  # wordless vocals (a "woo" track) still get their bursts
            raw = active_windows_to_regions(rms_db > cfg.threshold_db, frames, hop_frames, window_frames)
            merged = merge_regions(raw, round(sr * cfg.merge_gap_ms / 1000))
            kept, _ = partition_short_regions(merged, round(sr * cfg.minimum_region_ms / 1000))
            for region in kept:
                r = pad_region(region, frames, round(sr * cfg.pre_roll_ms / 1000), round(sr * cfg.post_roll_ms / 1000))
                start_s, end_s = r.start_frame / sr, r.end_frame / sr
                # the first active window only touches the onset, so the bar is read at that window's end
                add("hit", start_s, end_s, round((end_s - start_s) / bar, 3), int((region.start_frame + window_frames) / sr // bar) + 1)

        # strudel.json: one bank per stem, one per stem+kind, and every clip by its own name
        sample_map[f"{prefix}_{stem_key}"] = [c["file"] for c in clips]
        for kind in counters:
            sample_map[f"{prefix}_{stem_key}_{kind}"] = [c["file"] for c in clips if c["kind"] == kind]
        for i, c in enumerate(clips):
            sample_map[c["sound"]] = c["file"]
            defs[c["sound"]] = {"sound": f"{stem.name}:{i}", "bars": c["bars"]}
        stems_out.append({
            "name": stem.name, "role": stem.role, "sourceFile": stem.path.name, "sha256": sha256(stem.path),
            "seconds": round(duration, 3), "sampleRate": sr, "channels": info.channels, "subtype": info.subtype,
            "thresholdDb": cfg.threshold_db, "clips": clips,
        })
        kinds = ", ".join(f"{k} {v}" for k, v in counters.items())
        _log(f"  {song.id}/{stem.name} ({stem.role}): {len(clips)} clips [{kinds}] {time.time() - t0:.0f}s")

    song_info = {"id": song.id, "title": song.title, "album": song.album, "bpm": song.bpm, "beats_per_bar": song.beats_per_bar, "markers": song.markers}
    manifest = {
        "packer": {"name": "strudel-pack", "version": __version__},
        "generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "song": song_info, "sourceDir": str(song.dir), "license": {**license, "album": song.album}, "config": asdict(cfg),
        "bytes": sum(p.stat().st_size for p in pack_dir.rglob("*.wav")),
        "clipCount": sum(len(s["clips"]) for s in stems_out),
        "stems": stems_out,
    }
    pack = {
        "deploy": False,
        "license": license["license"],
        "source": f"{license['attribution']} - {song.album} - {song.title} multitracks, {song.bpm:g} bpm, {license['source_url']}",
        "song": song_info,
        "samples": defs,
    }
    (pack_dir / "strudel.json").write_text(json.dumps(sample_map, indent=1) + "\n", encoding="utf-8", newline="\n")
    (pack_dir / "pack.json").write_text(json.dumps(pack, indent=1) + "\n", encoding="utf-8", newline="\n")
    (pack_dir / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8", newline="\n")
    write_asset_license(pack_dir, song, license)
    return manifest
