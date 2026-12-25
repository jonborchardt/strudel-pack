"""The store counter: search packs/index.json and export chosen clips as a pack another repo can keep.

An exported pack is the strudel-bench user-pack layout (one loose wav per sound, pack.json with license and
`samples` definitions) plus a plain Strudel map (strudel.json) and the clips' index records (manifest.json).
"""
from __future__ import annotations

import json
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from . import __version__
from .licensing import LICENSE, license_line
from .vocab import AXES

NUMERIC = ("bpm", "bars", "seconds", "startBar", "rmsDb", "peakDb", "pitchHz", "pitchRange", "wordsPerSec", *AXES)
COLUMNS = ("sound", "pack", "stem", "role", "kind", "bars", "section", "rmsDb", "feel", "moods", "transcript")


def load_index(packs_dir: Path) -> dict[str, Any]:
    return json.loads((packs_dir / "index.json").read_text(encoding="utf-8"))


def find(index: dict[str, Any], filters: dict[str, str], sort: str | None = None, desc: bool = False, limit: int = 0) -> list[dict[str, Any]]:
    """Clip records matching every filter: numbers take `=`, `>x`, `<x`; text is a case-insensitive substring."""
    def ok(c: dict[str, Any], key: str, want: str) -> bool:
        v = c.get(key)
        if key in NUMERIC:
            if v is None:
                return False
            if want[:1] in "<>":
                return v < float(want[1:]) if want[0] == "<" else v > float(want[1:])
            return float(v) == float(want)
        return want.lower() in (", ".join(v) if isinstance(v, list) else str(v or "")).lower()

    out = [c for c in index["clips"] if all(ok(c, k, v) for k, v in filters.items())]
    if sort:
        out.sort(key=lambda c: (c.get(sort) is None, c.get(sort) if sort in NUMERIC else str(c.get(sort) or "")), reverse=desc)
    return out[:limit] if limit else out


def table(clips: list[dict[str, Any]], columns: tuple[str, ...] = COLUMNS) -> str:
    cell = lambda v: "" if v is None else ", ".join(v) if isinstance(v, list) else str(v)  # noqa: E731
    rows = [columns] + [tuple(cell(c.get(k)) for k in columns) for c in clips]
    widths = [min(max(len(r[i]) for r in rows), 60) for i in range(len(columns))]
    return "\n".join("  ".join(v[:60].ljust(w) for v, w in zip(r, widths)).rstrip() for r in rows)


def pack_licenses(packs_dir: Path, clips: list[dict[str, Any]]) -> list[dict[str, str]]:
    """The distinct licences of the packs these clips come from, read from each pack's own manifest."""
    out: dict[str, dict[str, str]] = {}
    for pack in sorted({c["pack"] for c in clips}):
        path = packs_dir / pack / "manifest.json"
        own = json.loads(path.read_text(encoding="utf-8")).get("license", {}) if path.exists() else {}
        lic = {**LICENSE, **{k: v for k, v in own.items() if k != "album"}}
        out[lic["license"] + lic["source_url"]] = lic
    return list(out.values())


def export_pack(index: dict[str, Any], packs_dir: Path, clips: list[dict[str, Any]], dest: Path, deploy: bool = False) -> dict[str, Any]:
    """Copy `clips` into `dest` as one pack. Returns the manifest written there."""
    if not clips:
        raise ValueError("nothing to export")
    licenses = pack_licenses(packs_dir, clips)
    if deploy and any(lic["use"] == "personal" for lic in licenses):
        raise ValueError("deploy refused: " + " ".join(lic["terms"] for lic in licenses if lic["use"] == "personal"))
    dest.mkdir(parents=True, exist_ok=True)
    songs = sorted({c["pack"] for c in clips})
    packs = [p for p in index["packs"] if p["id"] in songs]
    out_clips = []
    for c in clips:
        name = f"{c['sound']}.wav"
        shutil.copyfile(packs_dir / c["file"], dest / name)
        out_clips.append({**c, "file": name})
    titles = ", ".join(p["title"] for p in packs)
    albums = ", ".join(sorted({p.get("album", "The Slip") for p in packs}))
    artists = ", ".join(dict.fromkeys(lic["attribution"] for lic in licenses))
    sources = ", ".join(dict.fromkeys(lic["source_url"] for lic in licenses))
    pack = {
        "deploy": deploy,
        "license": ", ".join(lic["license"] for lic in licenses),
        "source": f"{artists} - {albums} multitracks ({titles}), {sources}; cut by strudel-pack",
        "samples": {c["sound"]: {"bars": c["bars"]} for c in clips},
    }
    manifest = {
        "packer": {"name": "strudel-pack", "version": __version__},
        "generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "license": {**licenses[0], "album": albums}, "licenses": licenses, "packs": packs, "clips": out_clips,
    }
    (dest / "pack.json").write_text(json.dumps(pack, indent=1) + "\n", encoding="utf-8", newline="\n")
    (dest / "strudel.json").write_text(json.dumps({c["sound"]: c["file"] for c in out_clips}, indent=1) + "\n", encoding="utf-8", newline="\n")
    (dest / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8", newline="\n")
    (dest / "LICENSE-ASSETS.md").write_text(f"""# Asset license

This file covers the audio clips in this folder.

- Songs: {titles}
- Artist: {artists}
- Album: {albums}
- Source: {sources}
- License: {", ".join(license_line(lic) for lic in licenses)}
- Attribution required: {artists}

The clips are derivatives of the original multitrack release, cut on the bar grid or on detected activity, otherwise
unprocessed. {" ".join(lic["terms"] for lic in licenses)} Provenance per clip (song, stem, bar, section, transcript) is in
manifest.json.
""", encoding="utf-8", newline="\n")
    return manifest
