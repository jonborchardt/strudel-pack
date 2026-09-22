"""Discover songs in a multitrack folder: stems with roles, tempo and section markers from the MIDI file."""
from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

ROLES = ("vocal", "drums", "perc", "bass", "guitar", "keys", "strings", "winds", "drone", "synth", "other")
# first match wins; two-letter abbreviations must be whole words. Tuned on The Slip and Ghosts I-IV stem names.
_ROLE_KEYWORDS = [
    ("vocal", (r"\bvoc", r"\bvox", r"\bvx\b", r"\blv\b", r"\bbv\d?\b", r"\bwoo\b", r"voice", r"throat", r"chant", r"\btalk",
               r"groan", r"scream", r"breath\b", r"gutt?[eu]ral", r"humming", r"\blead\b")),  # "Discipline Lead" is the lead vocal
    ("drums", (r"drum", r"kick", r"\bkk\b", r"snare", r"\bsnr\b", r"\bhat", r"\bhh\b", r"\btoms?\b", r"\bbeat", r"909", r"808")),
    ("perc", (r"perc", r"tamb", r"clap", r"shaker", r"kong", r"conga", r"bongo", r"tabla", r"timpani", r"\bhitz?\b", r"coins")),
    ("bass", (r"bass", r"\bsub\b")),
    ("guitar", (r"gtr", r"guitar", r"riff", r"strum", r"banjo", r"mando")),
    ("keys", (r"piano", r"keys", r"marimba", r"marim", r"organ", r"rhodes", r"vibes", r"glocken", r"kalim", r"dulcimer",
              r"m[- ]?tron", r"celest")),
    ("strings", (r"cello", r"viola", r"violin", r"contra\b", r"classical", r"strings")),
    ("winds", (r"flute", r"horn", r"melodica", r"harmonica", r"digeridoo", r"didgeridoo")),
    ("drone", (r"drone", r"\bamb", r"nois", r"noiz", r"atmos", r"suspense", r"saarang")),
    ("synth", (r"synth", r"xpander", r"rozz", r"andromeda", r"vostok", r"pluck", r"pluky", r"expand", r"stab", r"crank",
               r"sweep", r"warped", r"tone", r"modular", r"\bmod\b", r"buch", r"poly", r"pulse", r"puls", r"c64", r"8bit",
               r"\barp", r"sonar", r"space[- ]?echo", r"robo")),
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
    album: str = "The Slip"


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "x"


def role_of(stem_name: str) -> str:
    name = stem_name.lower()
    for role, patterns in _ROLE_KEYWORDS:
        if any(re.search(p, name) for p in patterns):
            return role
    return "other"


def stem_names(filenames: list[str]) -> list[str]:
    """Slugs with the word prefix shared by more than half the stems removed ("LITS Flute" -> "flute"), and likewise a
    shared last word ("Drone 37" -> "drone")."""
    words = [f.split() for f in filenames]
    counts: Counter[tuple[str, ...]] = Counter()
    for w in words:
        for n in range(1, len(w)):
            counts[tuple(w[:n])] += 1
    shared = [p for p, c in counts.items() if c > len(filenames) / 2]
    prefix = max(shared, key=len) if shared else ()
    last = Counter(w[-1] for w in words if len(w) > 1)
    suffix = next((s for s, c in last.items() if c > len(filenames) / 2), None)
    out = []
    for w in words:
        rest = w[len(prefix):] if tuple(w[: len(prefix)]) == prefix and len(w) > len(prefix) else w
        if suffix and len(rest) > 1 and rest[-1] == suffix:
            rest = rest[:-1]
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


def song_title(folder_name: str) -> tuple[str, str, str]:
    """(album, track number, title) from "Official - <Album> <NN> <Title> (...)"; the folder name itself when it is not."""
    m = re.match(r"(?:Official - )?(.+?) (\d\d) (.+?) \(", folder_name)
    return (m.group(1), m.group(2), m.group(3)) if m else ("", "", folder_name)


def find_songs(root: Path) -> list[Song]:
    folders = [p for p in sorted(root.iterdir()) if p.is_dir() and any(p.rglob("*.wav"))]
    parsed = [song_title(p.name) for p in folders]
    titles = Counter(t for _, _, t in parsed)
    songs = []
    for folder, (album, number, title) in zip(folders, parsed):
        if titles[title] > 1:  # Ghosts I-IV names nine tracks "Ghosts I": the track number makes the official title
            title = f"{int(number)} {title}"
        wavs = sorted(folder.rglob("*.wav"), key=lambda p: p.name.lower())
        mids = sorted(folder.rglob("*.mid"))
        bpm, bpb, markers = read_midi(mids[0]) if mids else (120.0, 4.0, [])
        names = stem_names([p.stem for p in wavs])
        stems = [Stem(p, n, role_of(p.stem)) for p, n in zip(wavs, names)]
        songs.append(Song(slug(title), title, folder, bpm, bpb, markers, stems, album or "The Slip"))
    return songs
