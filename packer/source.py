"""Discover songs in a multitrack folder: stems with roles, tempo and section markers from the MIDI file."""
from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

ROLES = ("vocal", "drums", "perc", "bass", "guitar", "keys", "drone", "synth", "other")
# first match wins; two-letter abbreviations must be whole words
_ROLE_KEYWORDS = [
    ("vocal", (r"\bvoc", r"\bvox", r"\bvx\b", r"\blv\b", r"\bbv\d?\b", r"\bwoo\b")),
    ("drums", (r"drum",)),
    ("perc", (r"perc", r"tamb", r"clap", r"shaker")),
    ("bass", (r"bass",)),
    ("guitar", (r"gtr", r"guitar", r"riff", r"strum")),
    ("keys", (r"piano", r"keys", r"marimba", r"organ", r"rhodes")),
    ("drone", (r"drone", r"\bamb", r"noise")),
    ("synth", (r"synth", r"xpander", r"rozz", r"andromeda", r"vostok", r"pluck", r"expand", r"stab",
               r"crank", r"sweep", r"warped", r"tone", r"strings")),
]


@dataclass
class Stem:
    path: Path
    name: str  # slug, e.g. "lead-voc"
    role: str


@dataclass
class Song:
    id: str
    title: str
    dir: Path
    bpm: float
    beats_per_bar: float  # quarter notes per bar (3.0 for 6/8), so bar seconds = 60 / bpm * beats_per_bar
    markers: list[tuple[int, str]]  # (start bar, 1-based; label)
    stems: list[Stem]


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "x"


def role_of(stem_name: str) -> str:
    name = stem_name.lower()
    for role, patterns in _ROLE_KEYWORDS:
        if any(re.search(p, name) for p in patterns):
            return role
    return "other"


def stem_names(filenames: list[str]) -> list[str]:
    """Slugs with the word prefix shared by more than half the stems removed ("LITS Flute" -> "flute")."""
    words = [f.split() for f in filenames]
    counts: Counter[tuple[str, ...]] = Counter()
    for w in words:
        for n in range(1, len(w)):
            counts[tuple(w[:n])] += 1
    shared = [p for p, c in counts.items() if c > len(filenames) / 2]
    prefix = max(shared, key=len) if shared else ()
    out = []
    for w in words:
        rest = w[len(prefix):] if tuple(w[: len(prefix)]) == prefix and len(w) > len(prefix) else w
        out.append(slug(" ".join(rest)))
    return out


def _vlq(data: bytes, i: int) -> tuple[int, int]:
    value = 0
    while True:
        b = data[i]
        i += 1
        value = (value << 7) | (b & 0x7F)
        if not b & 0x80:
            return value, i


def read_midi(path: Path) -> tuple[float, float, list[tuple[int, str]]]:
    """(bpm, beats per bar, [(bar, marker)]) from a standard MIDI file. Defaults 120 / 4 when absent."""
    data = path.read_bytes()
    tpb = int.from_bytes(data[12:14], "big") or 480
    bpm, bpb, markers = 120.0, 4.0, []
    tempo_seen = False
    i = 14
    while i + 8 <= len(data):
        if data[i:i + 4] != b"MTrk":
            i += 8 + int.from_bytes(data[i + 4:i + 8], "big")
            continue
        end = i + 8 + int.from_bytes(data[i + 4:i + 8], "big")
        i += 8
        tick, status = 0, 0
        while i < end:
            delta, i = _vlq(data, i)
            tick += delta
            b = data[i]
            if b == 0xFF:
                kind, (length, i) = data[i + 1], _vlq(data, i + 2)
                body = data[i:i + length]
                i += length
                if kind == 0x51 and not tempo_seen:
                    bpm, tempo_seen = 60e6 / int.from_bytes(body, "big"), True
                elif kind == 0x58 and length >= 2:
                    bpb = body[0] * 4 / (1 << body[1])
                elif kind == 0x06:
                    markers.append((tick, body.decode("latin1").strip()))
            elif b in (0xF0, 0xF7):
                length, i = _vlq(data, i + 1)
                i += length
            else:
                if b & 0x80:
                    status, i = b, i + 1
                i += 1 if status >> 4 in (0xC, 0xD) else 2
        i = end
    return round(bpm, 3), bpb, [(int(t // (tpb * bpb)) + 1, name) for t, name in markers if name]


def section_at(song: Song, bar: int) -> str:
    label = ""
    for start, name in song.markers:
        if start <= bar:
            label = name
    return label


def find_songs(root: Path) -> list[Song]:
    songs = []
    for folder in sorted(p for p in root.iterdir() if p.is_dir()):
        wavs = sorted(folder.rglob("*.wav"), key=lambda p: p.name.lower())
        if not wavs:
            continue
        mids = sorted(folder.rglob("*.mid"))
        bpm, bpb, markers = read_midi(mids[0]) if mids else (120.0, 4.0, [])
        m = re.search(r"\d\d (.+?) \(", folder.name)
        title = m.group(1) if m else folder.name
        names = stem_names([p.stem for p in wavs])
        stems = [Stem(p, n, role_of(p.stem)) for p, n in zip(wavs, names)]
        songs.append(Song(slug(title), title, folder, bpm, bpb, markers, stems))
    return songs
