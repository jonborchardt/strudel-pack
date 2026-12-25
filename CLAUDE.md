# strudel-pack

A sound store: multitrack stems in, one Strudel sample pack per song out, plus a catalog other repos shop from. Nine Inch Nails *The Slip* (10 songs) and *Ghosts I-IV* (38 instrumentals), both CC BY-NC-SA 3.0, are the stock. README.md has the human walkthrough; this file is what an agent working in this repo needs.

## What is and is not in git

- Committed: `packer/`, `site/`, `tests/`, `pyproject.toml`, `factory.json`, `.github/workflows/ci.yml`, `start.cmd`, `stop.cmd`, `.claude/skills/sound-store/`, the source manifest `packer/sources.json`, the tempo maps `packer/tempo/` (json and `.mid`), and the catalog: `packs/index.json`, `packs/INDEX.md`, every `packs/<song>/{pack,strudel,manifest}.json` and `LICENSE-ASSETS.md`.
- Ignored: `packs/**/*.wav` (about 18 GB when built), `docs/` (local-only; do not add tracked files there), `stems/` (what `fetch` downloads) and the source stems (outside the repo, `C:\Users\Jon\Downloads\nin` on Jon's machine). Never try to commit audio. Never assume the wavs exist: `find` works on the JSON alone, `export`, `serve` and the site need a build.
- After any `packer build`, the catalog JSON changes (timestamps, whisper phrases). Commit it only when the build was intentional.
- `build` keeps a pack when its stems (sha256), their roles and the config match its manifest, so editing the role keywords in source.py rebuilds exactly the packs whose stems change role on the next `build`. No `--force` needed.

## Commands

```
python -m packer build <source-dir> [--only id,id] [--no-voice] [--force]   # cut packs + rebuild catalog; unchanged songs are kept unless --force
                           [--out dir] [--sizes 1,2,4] [--threshold-db -55] [--whisper-model small]
python -m packer analyze [--only id,id] [--out dir]             # measure clips on disk into manifests (metrics), then reindex
python -m packer index [--out dir]                              # catalog only, from the manifests on disk
python -m packer find key=value ... [--sort col] [--desc] [--limit n] [--json] [--packs dir]
python -m packer export DEST sound... key=value... [--dry-run] [--deploy] [--packs dir]
python -m packer serve [--port 8765]                            # http://127.0.0.1:8765 for site/
python -m packer sources [key=value ...] [--json]               # what can be fetched and on what terms (packer/sources.json)
python -m packer fetch <id> [--only text] [--dest dir] [--dry-run]   # download one source into stems/<id> (gitignored) and drop its tempo map into each song folder that has none, then `build` that folder
python -m packer tempo [key=value ...] [--write]                # the tempo maps in packer/tempo/ (source, song, bpm, meter, key, where the number came from); --write remakes the .mid files
```

Use the venv: `.venv\Scripts\python -m packer ...`. `pip install -e .` also installs a `packer` console script (same `main`). Python 3.11+ (`requires-python` in `pyproject.toml`). `start.cmd` / `stop.cmd` run and stop `serve` in the background on port 8765 (Windows, needs `.venv`).

## Validate a change

```
uv run --no-project --with-editable ".[dev]" pytest -q      # the factory.json check `test`; what orch holds a change to
.venv\Scripts\pytest -q                                     # local shortcut, same suite
```

This repo is run by orch. `factory.json` holds the checks a job must pass (today the one above); `orch verify` runs them. CI (`.github/workflows/ci.yml`, workflow `ci`, job `test`) runs `pip install -e ".[dev]"` then `pytest -q` on Ubuntu, Python 3.12, for every PR and every push to `main`. `main` is protected: required CI check, no direct push, no force-push. Changes land by PR. Do not edit `factory.json` or the workflow to make a check pass.

## Layout

- `packer/source.py` finds songs (folder per song; stems are the wav, flac or mp3 files of the one folder nearest the top that holds audio, so a release's subfolder of extras is not stems; first `*.mid` for bpm / meter / markers; a loose audio file in the source folder is a one-stem song), names stems, assigns roles.
- `packer/loops.py`, `segmentation.py`, `analysis.py`, `audio.py`: bar-grid loops, activity hits, RMS, audio I/O (libsndfile reads wav, flac and mp3; clips are always written as wav, 16-bit when the stem was mp3).
- `build` rebuilds a song when its tempo map changes too (bpm, meter or markers against the manifest), and says so when a song has no map: its loops are then cut as if 120 bpm 4/4.
- `packer/voice.py`: faster-whisper phrases with word times (optional dependency).
- `packer/pack.py`: writes one pack folder. `packer/features.py`: numpy port of strudel-bench's `lib/analyze.mjs` plus pitch; `analyze_pack` writes `metrics` on each manifest clip. `packer/index.py`: folds manifests into the catalog and turns metrics into the 0..1 axes (percentile over the store), `feel` and `moods`.
- `packer/vocab/`: strudel-bench's `descriptors.json` and `overlays.json`, copied, plus `describe` (their `describeAxes` rule) and `moods`. `AXES` there maps axis → metric. Refresh by copying the JSON again; do not edit the words here.
- `packer/store.py`: `find` (filters over catalog clips) and `export_pack` (subset → self-contained pack folder). `cli.py` wires it all; `__main__.py` makes `python -m packer` work.
- `packer/sources.json`: the source manifest, no audio. One row per release that can be fetched (archive.org item, which files, licence, the page the licence was read from, a quote, a note saying what was not read first-hand), plus `nothing_to_fetch` (artists asked for, with what exists and why it cannot be taken) and `rejected` (game rips, separated stems, third-party uploads of paid stems). `packer/sources.py`: `fetch` (stdlib download, checked against archive.org's sha1, zips unpacked one folder each, `SOURCE.json` left in the folder) and `source_license`, which `build` reads so the packs carry that row's licence and not the stock's.
- `packer/tempo/`: the tempo maps, the value this repo adds to a release that ships without one. `tempo.json` is the record: one row per song with `bpm`, `beats_per_bar`, `markers`, `key`, `from` (`release`: the release's own MIDI or readme, quoted; `measured`: found from the audio, with the fit), `check` where a map was held against real stems, and `file`, the `.mid` under `packer/tempo/<source>/`. A song the release gives two tempos or meters for has a row, a `note` and no file. `packer/midi.py` writes the files (`write_midi`, the inverse of `source.read_midi`), `packer tempo --write` remakes them all from the json, `install_maps` is what `fetch` calls, and `tests/test_midi.py` holds every `.mid` to its row. Edit the json, never a `.mid`.
- `packer/licensing.py`: the `LICENSE` dict (the stock's, and the default for a folder with no `SOURCE.json`) and the per-pack `LICENSE-ASSETS.md` writer. `packer/models.py`: `Region`. `packer/server.py`: the CORS static server behind `serve`.
- `site/`: `index.html` (catalog table), `play.html` (Strudel player), `site.css`. Static, humans only. Do not add agent-facing features there; the CLI is the agent interface.
- `site/brand/`: the brand kit. `BRAND.md` is the guide and says how the logo is wired into the site and README; follow it when touching either. `strudel-pack-logo.svg` and `strudel-pack-favicon.svg` are the masters: never edit or redraw them. The `-black` / `-white` copies are generated, never hand-edited: `python site/brand/make_copies.py` rewrites them and `tests/test_brand.py` fails when they drift.
- `.claude/skills/sound-store/`: the skill a *different* repo's agent uses to shop here. Keep it in step with `find` / `export` flags.

## Conventions

- Sound name = `<pack>_<stem>_<kind>_<nnn>` with `-` → `_`; pack id = song title slug, with the track number prepended when titles collide within the source (`1-ghosts-i`). Album comes from the folder name (`song_title` in source.py) and rides in `song.album` everywhere a license is written. Kinds: `l1` `l2` `l4` loops (bar-exact), `hit`, `ph` (phrase with transcript).
- Catalog columns beyond the basics: eleven axes (`density brightness weight space articulation aggression groove variation organicness width register`, 0..1, None when unmeasured), `feel` and `moods` (lists of strudel-bench words), `pitchHz`, `pitchRange`, `wordsPerSec`. Adding a metric: compute it in `features.analyze`, map it in `vocab.AXES` if it is an axis, add it to `METRIC_KEYS` in index.py if it deserves a raw column, then to `NUMERIC` in store.py and `COLS` in site/index.html. Raw `metrics` never reach index.json.
- Axes are percentiles over the whole store, not per role. A build or `analyze` of one pack shifts every clip's percentile a little; that is expected.
- Exported packs follow strudel-bench's user-pack layout (`E:\github2\strudle`, `samples/user/<pack>/`): loose wav per sound, `pack.json` `{ deploy, license, source, samples }`, `samples` defs only use keys strudel-bench's `DEF_KEYS` accepts (`sound begin end bars slices stretch`). Extra metadata goes in `manifest.json`, not `pack.json`.
- Reuse what is here before writing a helper (audio/segmentation come from the multitrack-compiler-mvp). Clips are never normalized or resampled.
- A new or changed module gets one small test in `tests/`; the `nin_root` fixture in `conftest.py` fakes a one-song source tree.
- The stock's license is CC BY-NC-SA 3.0, attribution Nine Inch Nails; every pack and every export carries LICENSE-ASSETS.md. Do not drop it.
- A source row is `use: open` (a public licence or the public domain, read from a page named in `evidence`), `use: granted` (given away to remix, no public licence read, but Jon has said the use is covered: the three other Nine Inch Nails rows, 2026-12-24; treated as open, and only Jon moves a row into it) or `use: personal` (the artist gave it away to remix, no public licence found: work with it on this machine, never commit a clip, and `export --deploy` refuses). Each pack's licence lives in its own `manifest.json`; `export` reads it from there, so a pack built from a `personal` source stays marked through an export.
- Adding a row: read the licence at its source and put that URL in `evidence` and the sentence in `quote`; what was not read goes in `note` in those words. Only what the rights holder gave away free gets a row. A paid release, a contest whose download is gone or a search that found nothing goes in `nothing_to_fetch` with the date, so the next request is answered without repeating the search. `fetch --dry-run` proves the `files` substrings match before committing.
- A tempo map is one tempo, one meter and bar 1 at the first sample of the stems. That last part is an assumption of the format (a MIDI file cannot say where the audio starts); it held on every release tested, and `check` on a row says which were. A map from a readme has no section markers. Adding one: the number the release states, quoted, before any measurement; a measured tempo is kept only when the onsets stay on the grid from the first third of the song to the last.
- Known ceilings: `fetch` reads archive.org only and does not unpack `.7z`; the Wired CD, NASA and Byrne/Eno rows have no tempo map (no stated tempo, not measured: 120 bpm assumed), so their hits are usable and their loops are not on the bars.
