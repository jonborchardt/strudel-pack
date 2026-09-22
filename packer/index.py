"""Fold every pack's manifest into packs/index.json (for agents) and packs/INDEX.md (for people)."""
from __future__ import annotations

import json
from bisect import bisect_left, bisect_right
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .vocab import AXES, describe, moods

CLIP_KEYS = ("sound", "kind", "bars", "seconds", "startBar", "section", "rmsDb", "peakDb", "transcript", "file")
METRIC_KEYS = ("pitchHz", "pitchRange", "wordsPerSec")  # raw numbers worth a column of their own; the rest become axes

INTRO = """# Pack index

One folder per song under `packs/`. Load a pack in Strudel with `samples('<url>/packs/<pack>/strudel.json', '<url>/packs/<pack>/')`
(the map, then the folder its files live in),
then play a clip by its `sound` name: `s("discipline_drums_l2_003")`, or a bank with an index: `s("discipline_drums_l2:2")`.
Banks: `<pack>_<stem>` (every clip of a stem), `<pack>_<stem>_<kind>`. Kinds: `l1`/`l2`/`l4` are 1/2/4-bar loops cut on the
song's bar grid (`bars` tells Strudel how long they are at the song tempo), `hit` is a detected burst with a little tail,
`ph` is a sung phrase with its `transcript`. `file` is relative to `packs/`. `index.json` has the same records as JSON,
plus strudel-bench's axes per clip (`density brightness weight space articulation aggression groove variation organicness
width register`, 0..1 as a percentile of the whole store, .5 = middle) and the vocabulary words they spell (`feel`, `moods`).
"""


def _load_manifests(packs_dir: Path) -> list[dict[str, Any]]:
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(packs_dir.glob("*/manifest.json"))]


def build_index(packs_dir: Path) -> dict[str, Any]:
    packs, clips = [], []
    for m in _load_manifests(packs_dir):
        song = m["song"]
        packs.append({
            "id": song["id"], "title": song["title"], "album": song.get("album", "The Slip"), "bpm": song["bpm"], "beats_per_bar": song["beats_per_bar"],
            "markers": song["markers"], "license": m["license"]["license"], "clipCount": m["clipCount"], "bytes": m["bytes"],
            "stems": [{"name": s["name"], "role": s["role"], "clips": len(s["clips"]),
                       "kinds": _kinds(s["clips"])} for s in m["stems"]],
        })
        for s in m["stems"]:
            for c in s["clips"]:
                met = c.get("metrics") or {}
                clips.append({"pack": song["id"], "title": song["title"], "album": song.get("album", "The Slip"), "bpm": song["bpm"],
                              "stem": s["name"], "role": s["role"],
                              **{k: c.get(k) for k in CLIP_KEYS}, "file": f"{song['id']}/{c['file']}",
                              **{k: met.get(k) for k in METRIC_KEYS}, "metrics": met})
    add_axes(clips)
    index = {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "packs": packs, "clips": clips}
    (packs_dir / "index.json").write_text(json.dumps(index, indent=1) + "\n", encoding="utf-8", newline="\n")
    (packs_dir / "INDEX.md").write_text(_markdown(index), encoding="utf-8", newline="\n")
    return index


def add_axes(clips: list[dict[str, Any]]) -> None:
    """Each strudel-bench axis as the clip's percentile rank of its metric across every clip that has it (ties share the
    middle of their run), then the words those values spell. Clips without metrics get None. Raw metrics are dropped."""
    for axis, metric in AXES.items():
        vals = sorted(c["metrics"][metric] for c in clips if c["metrics"].get(metric) is not None)
        for c in clips:
            v = c["metrics"].get(metric)
            c[axis] = None if v is None or len(vals) < 2 else round((bisect_left(vals, v) + bisect_right(vals, v)) / 2 / len(vals), 2)
    for c in clips:
        axes = {a: c[a] for a in AXES}
        c["feel"], c["moods"] = describe(axes), moods(axes)
        del c["metrics"]


def _kinds(clips: list[dict[str, Any]]) -> dict[str, int]:
    out: dict[str, int] = {}
    for c in clips:
        out[c["kind"]] = out.get(c["kind"], 0) + 1
    return out


def _markdown(index: dict[str, Any]) -> str:
    lines = [INTRO]
    lines.append("| pack | title | bpm | clips | MB | sections |\n|---|---|---|---|---|---|")
    for p in index["packs"]:
        sections = ", ".join(f"{name} @{bar}" for bar, name in p["markers"])
        lines.append(f"| {p['id']} | {p['title']} | {p['bpm']:g} | {p['clipCount']} | {p['bytes'] / 1e6:.0f} | {sections} |")
    for p in index["packs"]:
        lines.append(f"\n## {p['id']} — {p['title']} ({p['bpm']:g} bpm)\n")
        lines.append("| stem | role | clips | kinds |\n|---|---|---|---|")
        for s in p["stems"]:
            kinds = ", ".join(f"{k} {v}" for k, v in s["kinds"].items())
            lines.append(f"| {s['name']} | {s['role']} | {s['clips']} | {kinds} |")
        phrases = [c for c in index["clips"] if c["pack"] == p["id"] and c["kind"] == "ph"]
        if phrases:
            lines.append("\n| sound | stem | section | bars | feel | transcript |\n|---|---|---|---|---|---|")
            for c in phrases:
                text = (c["transcript"] or "").replace("|", "/")
                lines.append(f"| {c['sound']} | {c['stem']} | {c['section']} | {c['bars']} | {', '.join(c['feel'])} | {text} |")
    return "\n".join(lines) + "\n"
