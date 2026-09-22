# strudle-pack

A sound store for [Strudel](https://strudel.cc). It cuts a folder of multitrack stems into sample packs, one per song, and keeps a catalog an AI agent (or you) can search by role, section, bar length or lyric. Built for the Nine Inch Nails *The Slip* multitracks (CC BY-NC-SA 3.0).

**What is in git:** the code, the catalog (`packs/index.json`, `packs/INDEX.md`, each pack's `pack.json` / `strudel.json` / `manifest.json`). **What is not:** the source stems and the cut audio. Clone the repo and you can browse and search everything; to hear or export anything, fabricate the packs once (below).

```
packer/     the code            python -m packer build | index | find | export | serve
packs/      the packs           one folder per song; the audio is gitignored, the JSON is not
site/       static pages        index.html browses the catalog, play.html plays Strudel against the packs (for humans)
tests/      one small test per module
.claude/skills/sound-store/     the skill an agent in another repo uses to shop here
```

## Install

```
python -m venv .venv
.venv\Scripts\pip install -e ".[dev,voice]"     # voice = faster-whisper (CPU); drop it to build without transcripts
```

## Fabricate the packs

The catalog in git was built from the official *The Slip* multitrack release: ten zips, one per song, each holding a `<Song> Multi-Tracks` folder with `Audio Files/*.wav` (stereo 16-bit 44.1 kHz stems, all the same length, starting at bar 1) and a `<Song> Markers and Tempo.mid`. nin.com's remix site is gone; the same zips are mirrored on archive.org (search "nine inch nails the slip multitracks").

1. Unzip each one into a folder named after the zip, all under one directory:

   ```
   C:\Users\Jon\Downloads\nin\
     Official - The Slip 01 999,999 (original full-length wav)\
     Official - The Slip 02 1,000,000 (original full-length wav)\
     ...
     Official - The Slip 10 Demon Seed (original full-length wav)\
   ```

   The pack id comes from the title between `NN ` and ` (` in the folder name (`discipline`, `1-000-000`), so keep those names or the ids in the catalog will not match yours.

2. Build:

   ```
   python -m packer build C:\Users\Jon\Downloads\nin                 # all ten, ~5.3 GB, whisper takes a while
   python -m packer build C:\Users\Jon\Downloads\nin --only discipline --no-voice
   ```

   Re-running `build` keeps any song whose stems (by sha256) and config match its manifest and only cuts the rest; `--force` rebuilds everything. Loops and hits are deterministic and land on the same names as the committed catalog. Phrase clips (`ph`) come from whisper and can differ slightly between faster-whisper versions. `build` rewrites the catalog from your output, so after a build the catalog always matches what is on your disk. `manifest.json` carries the sha256 of every source stem if you want to confirm you have the same files.

3. Check: `python -m packer find pack=discipline --limit 3` prints clips, and `packs/discipline/drums/` has wavs.

## How stems become clips

Stem names lose the prefix they share (`Discipline Drums` → `drums`) and get a role from keywords (`vocal`, `drums`, `perc`, `bass`, `guitar`, `keys`, `drone`, `synth`, `other`). Each stem becomes:

- **loops** `l1` `l2` `l4`: 1, 2 and 4 bar windows on the song's bar grid where the stem is playing at least 75% of the time. They start and end exactly on the bar, so `bars` makes them fit the tempo.
- **hits** (perc, other, and vocal without whisper): bursts found by RMS activity, with a short tail.
- **phrases** `ph` (vocal stems): faster-whisper (`small`, CPU, its own VAD) transcribes the stem, phrases are cut at word gaps over half a second, and the transcript rides along.

Clips keep the source format (stereo 16-bit 44.1 kHz). Nothing is normalized or resampled.

## A pack

```
packs/discipline/
  drums/drums-l2-003.wav       <stem>/<stem>-<kind>-NNN.wav          (gitignored)
  lead-voc/lead-voc-ph-012.wav
  strudel.json                 the Strudel sample map: banks + one name per clip
  pack.json                    strudle-bench user-pack file: license, source, song, samples { name: { sound, bars } }
  manifest.json                everything: source sha256, seconds, bars, section, levels, transcripts, words
  LICENSE-ASSETS.md
```

Sound names in `strudel.json`:

```js
samples('http://127.0.0.1:8765/packs/discipline/strudel.json', 'http://127.0.0.1:8765/packs/discipline/')  // the map, then its folder
s("discipline_drums_l2_003")          // one clip
s("discipline_drums_l2:2")            // bank of all 2-bar drum loops, by index
s("discipline_lead_voc_ph:5")         // bank of vocal phrases
s("discipline_drums:0")               // every drum clip, loops then hits
```

## The catalog

`packs/index.json` is the machine view: `packs[]` (id, title, bpm, markers, stems with clip counts, bytes) and `clips[]`, one record per clip:

```
sound  pack  title  bpm  stem  role  kind  bars  seconds  startBar  section  rmsDb  peakDb  transcript  file
```

`packs/INDEX.md` is the human view: per-pack tables and every phrase's transcript.

Search it from the command line (works with the JSON alone, no audio needed):

```
python -m packer find role=drums kind=l2 pack=discipline section=chorus --sort rmsDb --desc --limit 10
python -m packer find transcript=feel                       # sung lines containing "feel"
python -m packer find role=bass bars=4 rmsDb=">-20" --json  # full records
```

Filters are `key=value` over any clip column. Text matches as a case-insensitive substring; numbers take `=`, `>x` or `<x`. Every filter must hold.

## Shopping: take a subset into another repo

This repo is the store; other repos keep only what they use. `export` copies chosen clips into one self-contained pack folder:

```
python -m packer export ..\strudle\samples\user\nin-slip  discipline_drums_l2_015 discipline_bass_l2_009  pack=discipline kind=ph
python -m packer export ..\strudle\samples\user\nin-slip  role=drums kind=l2 section=chorus --dry-run   # list, copy nothing
```

Arguments are sound names and/or `find` filters (all filters apply together); the two sets are unioned. The folder gets:

```
nin-slip/
  discipline_drums_l2_015.wav       one loose wav per sound, named after the sound   → s("discipline_drums_l2_015")
  pack.json                         { deploy, license, source, samples: { <sound>: { bars } } }   strudle-bench user pack
  strudel.json                      { <sound>: "<sound>.wav" }                                     plain Strudel: samples('<url>/strudel.json')
  manifest.json                     the clips' catalog records (song, stem, bar, section, transcript) and the songs' tempo + markers
  LICENSE-ASSETS.md                 CC BY-NC-SA 3.0, attribution Nine Inch Nails
```

In a [strudle-bench](../strudle) repo the destination is `samples/user/<pack>/`, the song declares `packs: ['<pack>']`, and `npm run check` will confirm every sound resolves. `--deploy` writes `deploy: true` so the pack ships with a Pages build. Sound names carry the song id, so packs exported from different songs never collide; two exports of the same clip into two pack folders would.

An agent in another repo does this through the skill in [.claude/skills/sound-store/SKILL.md](.claude/skills/sound-store/SKILL.md): copy that folder into the other repo's `.claude/skills/` (or into `~/.claude/skills/` to have it everywhere) and tell it where this clone lives.

## Listen (humans)

```
start.cmd                       # serves the repo in the background and opens http://127.0.0.1:8765/site/play.html
stop.cmd                        # stops it
python -m packer serve          # the same server in the foreground
```

`index.html` is the catalog as a sortable, filterable table with a player per clip and a riff button. `play.html` loads `@strudel/web` from a CDN and plays what you type (Ctrl+Enter). No node, no build. The pages are for people; agents use `find` and `export`.

## Tests

```
.venv\Scripts\pytest -q
```

## Origin

The audio core (RMS windows, region merge, WAV I/O, CORS server) comes from the multitrack-compiler-mvp. What changed: bar-grid loops from the MIDI tempo, vocal transcription, strudle-bench pack layout, a cross-pack catalog, find/export, and no review UI.
