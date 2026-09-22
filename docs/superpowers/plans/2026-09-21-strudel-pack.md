# strudel-pack Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `python -m packer build C:\Users\Jon\Downloads\nin` writes one Strudel pack per song into `packs/`, an agent-facing `packs/index.json`, and `site/` lets a human browse packs and type Strudel against them.

**Architecture:** `packer/source.py` turns a NIN folder into `Song` objects (bpm and section markers from the MIDI file, role from the stem name). `packer/pack.py` cuts each stem into bar-grid loops (`loops.py`), activity hits (mvp `segmentation.py`) and, for vocal stems, transcribed phrases (`voice.py`), and writes the pack folder in strudel-bench user-pack layout. `packer/index.py` folds every pack manifest into one index. `site/` is two static HTML pages served by the stdlib server.

**Tech Stack:** Python 3.11+, numpy, soundfile, faster-whisper (optional, CPU, model `small`), @strudel/web from CDN in the browser. No node.

**Spec:** `docs/superpowers/specs/2026-09-21-strudel-pack-design.md`

## Global Constraints

- Clips keep source format: stereo, 16-bit, 44.1 kHz WAV; never normalize, resample or downmix.
- Loops start and end exactly on the bar grid (pre/post roll 0) so `bars` makes them loop at tempo.
- `packs/**/*.wav` stays gitignored in v1. No dedupe in v1.
- License text for every pack: `CC-BY-NC-SA-3.0`, attribution `Nine Inch Nails`, album `The Slip`.
- Strudel sound names: `[a-z0-9_]` only; pack prefix is the song slug with `-` → `_`.
- Reuse mvp modules verbatim where possible (audio, analysis, segmentation, server, licensing, slug).
- Every non-trivial module gets one small pytest in `tests/`.

---

### Task 1: Scaffold and reuse the mvp core

**Files:**
- Create: `pyproject.toml`, `packer/__init__.py`, `packer/__main__.py`
- Create (copied from `C:\Users\Jon\Downloads\multitrack-compiler-mvp\src\compiler\`): `packer/audio.py`, `packer/analysis.py`, `packer/segmentation.py`, `packer/models.py` (Region only), `packer/server.py`
- Test: `tests/test_segmentation.py` (copied, imports renamed to `packer`)

**Interfaces:**
- Produces: `read_wav(path) -> (audio float32 [frames, ch], info)`, `write_clip(path, audio, sr, subtype)`, `signal_stats(audio) -> (peak_db, rms_db)`, `windowed_rms_db(audio, sr, window_ms, hop_ms) -> (times, rms_db, window_frames, hop_frames)`, `active_windows_to_regions`, `merge_regions`, `partition_short_regions`, `pad_region`, `Region(start_frame, end_frame)`, `serve(directory, host, port)`.

- [ ] **Step 1: pyproject**

```toml
[build-system]
requires = ["setuptools>=69"]
build-backend = "setuptools.build_meta"

[project]
name = "strudel-pack"
version = "0.1.0"
description = "Make indexed Strudel sample packs from multitrack stems."
requires-python = ">=3.11"
dependencies = ["numpy>=1.26", "soundfile>=0.12"]

[project.optional-dependencies]
voice = ["faster-whisper>=1.1"]
dev = ["pytest>=8.0"]

[project.scripts]
packer = "packer.cli:main"

[tool.setuptools.packages.find]
include = ["packer*"]

[tool.pytest.ini_options]
testpaths = ["tests"]
```

- [ ] **Step 2: copy the modules**, drop `discover_wavs` from audio.py (source.py owns discovery), keep `models.py` to just `Region`. Change `server.serve` to not require `strudel.json`; print `http://host:port/site/play.html`.
- [ ] **Step 3: copy tests/test_segmentation.py**, rename imports `compiler` → `packer`.
- [ ] **Step 4: Run** `python -m venv .venv && .venv/Scripts/pip install -e .[dev] && .venv/Scripts/pytest -q` → 1 passed.
- [ ] **Step 5: Commit** `feat: scaffold packer from multitrack-compiler-mvp core`

---

### Task 2: source.py — songs, stems, MIDI tempo and markers, roles

**Files:**
- Create: `packer/source.py`
- Test: `tests/test_source.py`

**Interfaces:**
- Produces:
  ```python
  @dataclass class Stem: path: Path; name: str; role: str          # name is the slug, e.g. "lead-voc"
  @dataclass class Song: id: str; title: str; dir: Path; bpm: float; beats_per_bar: int; markers: list[tuple[int, str]]; stems: list[Stem]   # markers as (start_bar 1-based, label)
  def slug(text) -> str                       # "Head Down Lead Voc" -> "head-down-lead-voc"
  def read_midi(path) -> tuple[float, int, list[tuple[int, str]]]   # (bpm, beats_per_bar, markers)
  def role_of(stem_name) -> str                # one of ROLES
  def stem_names(filenames: list[str]) -> list[str]   # strips the prefix shared by >half the stems
  def find_songs(root) -> list[Song]           # one Song per direct subfolder of root that holds wavs
  def section_at(song, bar) -> str             # label of the last marker at or before bar, "" if none
  ROLES = ("vocal", "drums", "perc", "bass", "guitar", "keys", "drone", "synth", "other")
  ```

- [ ] **Step 1: failing tests**

```python
from pathlib import Path
from packer.source import read_midi, role_of, stem_names, slug, section_at, Song

def _vlq(n):  # midi variable-length quantity
    out = [n & 0x7F]; n >>= 7
    while n: out.append(0x80 | (n & 0x7F)); n >>= 7
    return bytes(reversed(out))

def _midi(tpb=480, bpm=120, markers=()):
    ev = b"\x00\xff\x51\x03" + int(60e6 / bpm).to_bytes(3, "big") + b"\x00\xff\x58\x04\x04\x02\x18\x08"
    tick = 0
    for bar, name in markers:
        t = (bar - 1) * tpb * 4; ev += _vlq(t - tick) + b"\xff\x06" + bytes([len(name)]) + name.encode(); tick = t
    ev += b"\x00\xff\x2f\x00"
    return b"MThd" + (6).to_bytes(4, "big") + b"\x00\x00\x00\x01" + tpb.to_bytes(2, "big") + b"MTrk" + len(ev).to_bytes(4, "big") + ev

def test_read_midi(tmp_path):
    p = tmp_path / "x.mid"; p.write_bytes(_midi(bpm=122, markers=[(1, "intro"), (9, "v1"), (25, "ch1")]))
    bpm, bpb, markers = read_midi(p)
    assert round(bpm) == 122 and bpb == 4 and markers == [(1, "intro"), (9, "v1"), (25, "ch1")]

def test_roles():
    assert role_of("Lead Voc") == "vocal" and role_of("BV") == "vocal" and role_of("LV") == "vocal"
    assert role_of("Drums") == "drums" and role_of("Tamb") == "perc" and role_of("Vostok Bass") == "bass"
    assert role_of("Gtr Riff") == "guitar" and role_of("Piano") == "keys" and role_of("Drone") == "drone"
    assert role_of("Xpander") == "synth" and role_of("Breakdown") == "other"

def test_stem_names_strip_shared_prefix():
    assert stem_names(["LITS Flute", "LITS Piano", "LITS Voc", "Lights Amb"]) == ["flute", "piano", "voc", "lights-amb"]
    assert stem_names(["Corona Radiata Drone", "Corona Radiata Gtr"]) == ["drone", "gtr"]
    assert slug("999,999 Bass") == "999-999-bass"

def test_section_at():
    song = Song(id="x", title="x", dir=Path("."), bpm=120, beats_per_bar=4, markers=[(1, "intro"), (9, "v1")], stems=[])
    assert section_at(song, 1) == "intro" and section_at(song, 8) == "intro" and section_at(song, 9) == "v1" and section_at(song, 40) == "v1"
```

- [ ] **Step 2: Run** `pytest tests/test_source.py -q` → FAIL (no module).
- [ ] **Step 3: implement**. MIDI: stdlib parser — read `MThd` (ticks per beat), for each `MTrk` walk events with running status, accumulating delta ticks; meta `0x51` → bpm (first wins), `0x58` → beats_per_bar, `0x06` → marker `(tick // (tpb * beats_per_bar) + 1, text.strip())`. Skip sysex (`F0`/`F7` + vlq len) and channel events (2 or 3 bytes by status high nibble; `C`/`D` are 2). Roles: ordered keyword tuples matched against the lowercase name; `vocal` first (`voc`, `vox`, `vx`, `lv`, `bv`, `woo`), then drums (`drum`), perc (`perc`, `tamb`, `clap`, `shaker`), bass, guitar (`gtr`, `guitar`, `riff`, `strum`), keys (`piano`, `keys`, `marimba`, `organ`, `rhodes`), drone (`drone`, `amb`, `noise`), synth (`synth`, `xpander`, `rozz`, `andromeda`, `vostok`, `pluck`, `expand`, `stab`, `crank`, `sweep`, `warped`, `tone`, `strings`). Match on whole words (`re.search(rf"\b{kw}", name)`) so `lv` doesn't hit `Lo Tone`... use `\b{kw}\b` for the two-letter ones. `stem_names`: word-prefix counts, pick the longest prefix shared by > len/2 stems, strip it where present, slug. `find_songs`: for each subdir of root: wavs = `rglob("*.wav")` sorted; skip if none; mid = first `rglob("*.mid")` (bpm 120, no markers if absent); title = `re.search(r"\d\d (.+?) \(", folder.name)` group or folder name; id = slug(title).
- [ ] **Step 4: Run** → PASS. Also run `python -c "from packer.source import find_songs; [print(s.id, s.bpm, [x.name+':'+x.role for x in s.stems]) for s in find_songs(Path(r'C:\Users\Jon\Downloads\nin'))]"` and eyeball the 10 songs.
- [ ] **Step 5: Commit** `feat: source discovery with midi tempo, markers and stem roles`

---

### Task 3: loops.py — bar-grid loop candidates

**Files:**
- Create: `packer/loops.py`
- Test: `tests/test_loops.py`

**Interfaces:**
- Consumes: `windowed_rms_db` output (`times`, `rms_db`).
- Produces:
  ```python
  @dataclass(frozen=True) class Loop: start_bar: int; bars: int; start_s: float; end_s: float
  def bar_seconds(bpm, beats_per_bar) -> float
  def bar_loops(times, rms_db, threshold_db, bpm, beats_per_bar, duration_s, sizes=(1, 2, 4), min_active=0.75) -> list[Loop]
  ```
  Windows are non-overlapping per size (start bars 1, 1+size, …), a window qualifies when the fraction of RMS samples inside it above `threshold_db` ≥ `min_active`, and it must end within `duration_s`.

- [ ] **Step 1: failing test**

```python
import numpy as np
from packer.loops import bar_loops, Loop, bar_seconds

def test_bar_loops_pick_active_windows():
    bpm, bpb = 120, 4                     # 2 s per bar
    times = np.arange(0, 16, 0.1, dtype=np.float32)
    rms = np.full(times.shape, -80.0, dtype=np.float32)
    rms[(times >= 2) & (times < 10)] = -20  # bars 2..5 active
    loops = bar_loops(times, rms, -55, bpm, bpb, 16.0, sizes=(1, 2, 4))
    assert bar_seconds(bpm, bpb) == 2.0
    assert [(l.start_bar, l.bars) for l in loops if l.bars == 1] == [(2, 1), (3, 1), (4, 1), (5, 1)]
    assert [(l.start_bar, l.bars) for l in loops if l.bars == 2] == [(3, 2)]   # 2-bar windows start at 1,3,5,7: only 3-4 fully active
    assert [(l.start_bar, l.bars) for l in loops if l.bars == 4] == []          # 1-4 and 5-8 are not >=75% active
    assert loops[0] == Loop(2, 1, 2.0, 4.0)
```

- [ ] **Step 2: Run** → FAIL. **Step 3: implement** with numpy boolean masks per window. **Step 4: Run** → PASS.
- [ ] **Step 5: Commit** `feat: bar-grid loop candidates`

---

### Task 4: voice.py — phrases and transcripts

**Files:**
- Create: `packer/voice.py`
- Test: `tests/test_voice.py`

**Interfaces:**
- Produces:
  ```python
  def to_mono16k(audio, sr) -> np.ndarray            # float32 mono at 16 kHz (numpy linear interp; no scipy)
  def transcribe(audio, sr, model_size="small") -> list[dict]   # [{start, end, text, words: [{start, end, word}]}]
  ```
  `transcribe` imports `faster_whisper` lazily; `WhisperModel(model_size, device="cpu", compute_type="int8")`, `model.transcribe(mono, word_timestamps=True, vad_filter=True, vad_parameters={"min_silence_duration_ms": 500, "speech_pad_ms": 200})`. Segments become phrases as-is. Times are seconds in the source stem.

- [ ] **Step 1: failing test** (only the pure helper; whisper is exercised by the real build)

```python
import numpy as np
from packer.voice import to_mono16k

def test_to_mono16k():
    sr = 44100
    stereo = np.stack([np.ones(sr), np.zeros(sr)], axis=1).astype(np.float32)
    mono = to_mono16k(stereo, sr)
    assert mono.shape == (16000,) and mono.dtype == np.float32 and abs(float(mono.mean()) - 0.5) < 1e-3
```

- [ ] **Step 2–4:** FAIL → implement → PASS.
- [ ] **Step 5:** `pip install faster-whisper` into the venv; if no wheel for 3.14, record that in README and keep `--no-voice` working. Smoke: `python -c "from packer.voice import transcribe; ..."` on 30 s of one LV stem, print segments.
- [ ] **Step 6: Commit** `feat: vocal phrase transcription via faster-whisper`

---

### Task 5: pack.py — write one pack

**Files:**
- Create: `packer/pack.py`, `packer/licensing.py` (from mvp, takes a plain dict)
- Test: `tests/test_pack.py`

**Interfaces:**
- Consumes: Task 1–4 functions, `Song`.
- Produces:
  ```python
  @dataclass class BuildConfig: sizes: tuple[int, ...] = (1, 2, 4); min_active: float = 0.75; threshold_db: float = -55.0; window_ms: float = 25; hop_ms: float = 10; merge_gap_ms: float = 300; minimum_region_ms: float = 150; pre_roll_ms: float = 30; post_roll_ms: float = 200; voice: bool = True; whisper_model: str = "small"
  LICENSE = {"license": "CC-BY-NC-SA-3.0", "license_url": "https://creativecommons.org/licenses/by-nc-sa/3.0/", "attribution": "Nine Inch Nails", "album": "The Slip", "source_url": "https://www.nin.com/"}
  def build_pack(song: Song, packs_dir: Path, cfg: BuildConfig) -> dict   # returns the manifest it wrote
  ```
  Output for song `discipline`, stem `drums`:
  - `packs/discipline/drums/drums-l1-001.wav` (1-bar loops), `drums-l2-…`, `drums-l4-…`, `drums-hit-001.wav`, and for vocal roles `lead-voc-ph-001.wav`.
  - `strudel.json`: `{"_base": "./", "discipline_drums": [files...], "discipline_drums_l1_001": "drums/drums-l1-001.wav", ..., "discipline_all": [...]}`.
  - `pack.json`: `{"deploy": false, "license": "CC-BY-NC-SA-3.0", "source": "Nine Inch Nails – The Slip – Discipline multitracks, 122 bpm", "song": {id,title,bpm,beats_per_bar,markers}, "samples": {"discipline_drums_l2_003": {"bars": 2, "role": "drums", "section": "ch1", "startBar": 25}, "discipline_lead_voc_ph_002": {"bars": 1.5, "role": "vocal", "transcript": "..."}}}` (`bars` for a phrase/hit = duration / bar_seconds rounded to 3 dp).
  - `manifest.json`: `{"song": {...}, "license": LICENSE, "generatedAt", "config", "stems": [{name, role, sourceFile, sha256, seconds, thresholdDb, clips: [{id, sound, kind, file, startSeconds, endSeconds, seconds, startBar, bars, section, rmsDb, peakDb, transcript?, words?}]}]}`.
  - `LICENSE-ASSETS.md` via `licensing.write_asset_license(pack_dir, song, LICENSE)`.
  Hits only for roles in `("perc", "vocal", "other")` — loops cover the rest. Phrases only for role `vocal` when `cfg.voice` and faster_whisper imports; phrases replace hits for vocal stems (fall back to hits when whisper is unavailable). Clip ids: `<stem>-<kind>-NNN`; sound name: `<pack>_<stem with - → _>_<kind>_<NNN>`.

- [ ] **Step 1: failing end-to-end test** on a synthetic song folder (tone bursts on the bar grid at 120 bpm, 8 kHz stereo, a `.mid` from Task 2's helper, folder named like the source):

```python
import json, numpy as np, soundfile as sf
from pathlib import Path
from packer.pack import build_pack, BuildConfig
from packer.source import find_songs
from tests.test_source import _midi

def test_build_pack(tmp_path):
    sr, bar = 8000, 2.0
    root = tmp_path / "nin"; d = root / "Official - The Slip 04 Discipline (original full-length wav)" / "Discipline Multi-Tracks"
    (d / "Audio Files").mkdir(parents=True)
    audio = np.zeros((int(sr * bar * 8), 2), np.float32)
    t = np.arange(int(sr * bar * 4)) / sr
    audio[int(sr * bar * 2):int(sr * bar * 6), 0] = 0.3 * np.sin(2 * np.pi * 220 * t)   # bars 3..6 active, left only
    audio[:, 1] = audio[:, 0] * 0.5
    sf.write(d / "Audio Files" / "Discipline Drums.wav", audio, sr, subtype="PCM_16")
    sf.write(d / "Audio Files" / "Discipline Perc.wav", audio, sr, subtype="PCM_16")
    (d / "Discipline Markers and Tempo.mid").write_bytes(_midi(bpm=120, markers=[(1, "intro"), (5, "ch1")]))
    song = find_songs(root)[0]
    m = build_pack(song, tmp_path / "packs", BuildConfig(voice=False))
    pack = tmp_path / "packs" / "discipline"
    drums = next(s for s in m["stems"] if s["name"] == "drums")
    kinds = {c["kind"] for c in drums["clips"]}
    assert kinds == {"loop"}
    l1 = [c for c in drums["clips"] if c["bars"] == 1]
    assert [c["startBar"] for c in l1] == [3, 4, 5, 6] and l1[2]["section"] == "ch1" and l1[0]["section"] == "intro"
    wav, wsr = sf.read(pack / l1[0]["file"], always_2d=True)
    assert wsr == sr and wav.shape == (int(sr * bar), 2)
    perc = next(s for s in m["stems"] if s["name"] == "perc")
    assert any(c["kind"] == "hit" for c in perc["clips"])
    smap = json.loads((pack / "strudel.json").read_text())
    assert smap["discipline_drums"][0] == l1[0]["file"] and smap[l1[0]["sound"]] == l1[0]["file"] and "discipline_all" in smap
    pj = json.loads((pack / "pack.json").read_text())
    assert pj["license"] == "CC-BY-NC-SA-3.0" and pj["samples"][l1[0]["sound"]]["bars"] == 1
    assert "CC-BY-NC-SA-3.0" in (pack / "LICENSE-ASSETS.md").read_text()
```

- [ ] **Step 2–4:** FAIL → implement → PASS. Loop clip = `audio[round(start_s*sr):round(end_s*sr)]`. Per-stem sha256 as in mvp `_sha256`. `pack_dir` is wiped and recreated on each build (it is generated output).
- [ ] **Step 5: Commit** `feat: build one pack per song`

---

### Task 6: index.py — the agent-facing index

**Files:**
- Create: `packer/index.py`
- Test: `tests/test_index.py`

**Interfaces:**
- Produces: `build_index(packs_dir: Path) -> dict` writing `packs/index.json` = `{"generatedAt", "packs": [{id, title, bpm, beats_per_bar, license, stems: [{name, role, clips}], clipCount, bytes, markers}], "clips": [{sound, pack, song, title, bpm, stem, role, kind, bars, seconds, startBar, section, rmsDb, peakDb, transcript, file}]}` and `packs/INDEX.md` = one heading per pack with a table of stems (name, role, loops, hits, phrases) and a table of every phrase (sound, section, transcript), plus a first paragraph explaining how to load a pack in Strudel and that `file` is relative to `packs/`.

- [ ] **Step 1: test** builds on Task 5's fixture (factor the fixture into `tests/conftest.py` as `nin_root(tmp_path)`), runs `build_pack` then `build_index`, asserts `index.json` has one pack, `clips[0]["file"]` starts with `discipline/`, INDEX.md mentions `discipline_drums`.
- [ ] **Step 2–4:** FAIL → implement → PASS.
- [ ] **Step 5: Commit** `feat: cross-pack index for agents`

---

### Task 7: cli.py and README

**Files:**
- Create: `packer/cli.py`, `packer/__main__.py` (calls `cli.main`), `README.md`

**Interfaces:**
- `packer build <nin-dir> [--out packs] [--only id,id] [--no-voice] [--sizes 1,2,4] [--threshold-db -55]` → builds packs then the index, prints per-pack clip count and MB and the total.
- `packer index [--out packs]`
- `packer serve [--port 8765]` → serves the repo root (parent of `packer/`), prints `http://127.0.0.1:8765/site/play.html`.

- [ ] **Step 1:** implement with argparse; `--only` filters `find_songs` by id.
- [ ] **Step 2:** README: what it is, layout (code vs packs vs site), install, build, serve, how the index is shaped for an agent, license note, and the "packs audio is gitignored until sizes are known" note.
- [ ] **Step 3:** `python -m packer build C:\Users\Jon\Downloads\nin --only discipline` → inspect `packs/discipline/`, sizes, `pack.json` phrases have transcripts.
- [ ] **Step 4: Commit** `feat: cli and readme`

---

### Task 8: site — pack browser and minimal runtime

**Files:**
- Create: `site/index.html`, `site/play.html`, `site/site.css`

- [ ] **Step 1: index.html**: fetch `../packs/index.json`; one card per pack (title, bpm, license, clip count, MB, markers); inside, a table per stem: role, kind, bars, section, transcript, an `<audio preload="none">` per clip pointing at `../packs/<file>`, and the sound name in a `<code>` (click copies). A text filter box over sound/role/section/transcript. Link to play.html.
- [ ] **Step 2: play.html**: `<script src="https://unpkg.com/@strudel/web@1.3.0/dist/index.js">` (fall back to jsdelivr if unpkg fails), a checkbox per pack from index.json (first one ticked), a `<textarea>` pre-filled with `s("discipline_drums:0")`, Play/Stop buttons, a status line. On Play: `initStrudel()` once (with `prebake: () => samples('github:tidalcycles/dirt-samples')` skipped — only our packs), then for each ticked pack `await samples('../packs/<id>/strudel.json')`, then `evaluate(text)`; Stop calls `hush()`. Ctrl+Enter plays. Errors go to the status line.
- [ ] **Step 3:** `python -m packer serve`, open with the Playwright browser tools, tick discipline, press Play, confirm no console errors and `getAudioContext().state === "running"` after a click. Screenshot both pages.
- [ ] **Step 4: Commit** `feat: static pack browser and minimal strudel runtime`

---

### Task 9: full build and size report

- [ ] **Step 1:** `python -m packer build C:\Users\Jon\Downloads\nin` (all 10 songs, voice on). Expect tens of minutes with CPU whisper.
- [ ] **Step 2:** record per-pack clip counts and MB from the CLI summary and the total into the final message; note anything that failed.
- [ ] **Step 3:** Commit generated JSON/MD (`packs/**/*.json`, `INDEX.md`, `LICENSE-ASSETS.md`), wavs stay ignored. `chore: build all ten packs (audio gitignored)`
