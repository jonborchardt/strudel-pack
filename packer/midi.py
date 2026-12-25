"""Write the tempo map `source.read_midi` reads: one tempo, one meter, section markers on bar lines.

The maps in packer/tempo/ are the value this repo adds to a release that ships without one: the audio is fetched by
whoever wants it, the grid is here. tempo.json is the record (where each number came from); the .mid files are made
from it by `packer tempo` and a test holds the two together.
"""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path
from typing import Any

TEMPO_DIR = Path(__file__).with_name("tempo")


def _vlq(n: int) -> bytes:
    out = bytes([n & 0x7F])
    while n := n >> 7:
        out = bytes([n & 0x7F | 0x80]) + out
    return out


def write_midi(bpm: float, beats_per_bar: float = 4.0, markers: list[Any] = (), tpb: int = 480) -> bytes:
    """A type-0 MIDI file. `beats_per_bar` is in quarter notes (7.0 is 7/4, 3.5 is 7/8); markers are (bar, label)."""
    num, power = (int(beats_per_bar), 2) if float(beats_per_bar).is_integer() else (int(beats_per_bar * 2), 3)
    ev = b"\x00\xff\x51\x03" + round(60e6 / bpm).to_bytes(3, "big") + b"\x00\xff\x58\x04" + bytes([num, power, 24, 8])
    tick = 0
    for bar, name in markers:
        t = round((bar - 1) * tpb * beats_per_bar)
        label = name.encode("latin1", "replace")
        ev += _vlq(t - tick) + b"\xff\x06" + _vlq(len(label)) + label
        tick = t
    ev += b"\x00\xff\x2f\x00"
    return b"MThd" + (6).to_bytes(4, "big") + b"\x00\x00\x00\x01" + tpb.to_bytes(2, "big") + b"MTrk" + len(ev).to_bytes(4, "big") + ev


def load_maps() -> list[dict[str, Any]]:
    return json.loads((TEMPO_DIR / "tempo.json").read_text(encoding="utf-8"))["maps"]


def write_maps() -> int:
    """(Re)write every .mid that tempo.json names. Returns how many."""
    rows = [m for m in load_maps() if m.get("file")]
    for m in rows:
        path = TEMPO_DIR / m["file"]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(write_midi(m["bpm"], m["beats_per_bar"], m.get("markers", [])))
    return len(rows)


def install_maps(source_id: str, dest: Path) -> list[str]:
    """Copy this source's maps into the song folders under `dest` that have none. Returns the folders served."""
    squash = lambda s: re.sub(r"[^a-z0-9]+", "", s.lower())  # noqa: E731
    done = []
    for m in load_maps():
        if m["source"] != source_id or not m.get("file"):
            continue
        for folder in sorted(p for p in dest.iterdir() if p.is_dir()):
            if squash(m["song"]) in squash(folder.name) and not any(folder.rglob("*.mid")):
                shutil.copyfile(TEMPO_DIR / m["file"], folder / Path(m["file"]).name)
                done.append(folder.name)
    return done
