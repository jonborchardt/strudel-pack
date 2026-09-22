"""Fold every pack's manifest into packs/index.json (for agents) and packs/INDEX.md (for people)."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

CLIP_KEYS = ("sound", "kind", "bars", "seconds", "startBar", "section", "rmsDb", "peakDb", "transcript", "file")

INTRO = """# Pack index

One folder per song under `packs/`. Load a pack in Strudel with `samples('<url>/packs/<pack>/strudel.json', '<url>/packs/<pack>/')`
(the map, then the folder its files live in),
then play a clip by its `sound` name: `s("discipline_drums_l2_003")`, or a bank with an index: `s("discipline_drums_l2:2")`.
Banks: `<pack>_<stem>` (every clip of a stem), `<pack>_<stem>_<kind>`. Kinds: `l1`/`l2`/`l4` are 1/2/4-bar loops cut on the
song's bar grid (`bars` tells Strudel how long they are at the song tempo), `hit` is a detected burst with a little tail,
`ph` is a sung phrase with its `transcript`. `file` is relative to `packs/`. `index.json` has the same records as JSON.
"""


def _load_manifests(packs_dir: Path) -> list[dict[str, Any]]:
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(packs_dir.glob("*/manifest.json"))]


def build_index(packs_dir: Path) -> dict[str, Any]:
    packs, clips = [], []
    for m in _load_manifests(packs_dir):
        song = m["song"]
        packs.append({
            "id": song["id"], "title": song["title"], "bpm": song["bpm"], "beats_per_bar": song["beats_per_bar"],
            "markers": song["markers"], "license": m["license"]["license"], "clipCount": m["clipCount"], "bytes": m["bytes"],
            "stems": [{"name": s["name"], "role": s["role"], "clips": len(s["clips"]),
                       "kinds": _kinds(s["clips"])} for s in m["stems"]],
        })
        for s in m["stems"]:
            for c in s["clips"]:
                clips.append({"pack": song["id"], "title": song["title"], "bpm": song["bpm"], "stem": s["name"], "role": s["role"],
                              **{k: c.get(k) for k in CLIP_KEYS}, "file": f"{song['id']}/{c['file']}"})
    index = {"generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "packs": packs, "clips": clips}
    (packs_dir / "index.json").write_text(json.dumps(index, indent=1) + "\n", encoding="utf-8")
    (packs_dir / "INDEX.md").write_text(_markdown(index), encoding="utf-8")
    return index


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
            lines.append("\n| sound | stem | section | bars | transcript |\n|---|---|---|---|---|")
            for c in phrases:
                text = (c["transcript"] or "").replace("|", "/")
                lines.append(f"| {c['sound']} | {c['stem']} | {c['section']} | {c['bars']} | {text} |")
    return "\n".join(lines) + "\n"
