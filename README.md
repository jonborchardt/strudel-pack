# strudle-pack

Turns a folder of multitrack stems into [Strudel](https://strudel.cc) sample packs, one per song, with an index an AI agent (or you) can search by role, section, bar length or lyric. Built for the Nine Inch Nails *The Slip* multitracks (CC BY-NC-SA 3.0); the source audio stays outside the repo.

```
packer/     the code            python -m packer build <source-dir>
packs/      the packs           one folder per song; audio is gitignored until sizes are settled
site/       static pages        index.html browses the packs, play.html plays Strudel against them
tests/      one small test per module
```

## Install

```
python -m venv .venv
.venv\Scripts\pip install -e ".[dev,voice]"     # voice = faster-whisper (CPU); drop it to build without transcripts
```

## Build

```
python -m packer build C:\Users\Jon\Downloads\nin                 # all songs
python -m packer build C:\Users\Jon\Downloads\nin --only discipline --no-voice
python -m packer index                                            # rebuild packs/index.json + INDEX.md only
```

The source dir holds one subfolder per song; inside it any `*.wav` are stems (all the same length, starting at bar 1) and the first `*.mid` gives tempo, time signature and section markers. Stem names lose the prefix they share (`Discipline Drums` → `drums`) and get a role from keywords (`vocal`, `drums`, `perc`, `bass`, `guitar`, `keys`, `drone`, `synth`, `other`).

Each stem becomes:

- **loops** `l1` `l2` `l4`: 1, 2 and 4 bar windows on the song's bar grid where the stem is playing at least 75% of the time. They start and end exactly on the bar, so `bars` in `pack.json` makes them fit the tempo.
- **hits** (perc, other, and vocal without whisper): bursts found by RMS activity, with a short tail.
- **phrases** `ph` (vocal stems): faster-whisper (`small`, CPU, its own VAD) transcribes the stem, phrases are cut at word gaps over half a second, and the transcript rides along.

Clips keep the source format (stereo 16-bit 44.1 kHz). Nothing is normalized or resampled.

## A pack

```
packs/discipline/
  drums/drums-l2-003.wav       <stem>/<stem>-<kind>-NNN.wav
  lead-voc/lead-voc-ph-012.wav
  strudel.json                 the Strudel sample map: banks + one name per clip
  pack.json                    strudel-bench user-pack file: license, source, song, samples { name: { sound, bars } }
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

## The index

`packs/index.json` is the agent-facing view: `packs[]` (id, title, bpm, markers, stems with clip counts, bytes) and `clips[]`, one record per clip:

```
sound  pack  title  bpm  stem  role  kind  bars  seconds  startBar  section  rmsDb  peakDb  transcript  file
```

`packs/INDEX.md` is the same as tables, with every phrase's transcript. To find "a two-bar drum loop from a chorus" filter `role == drums`, `kind == l2`, `section` matching `ch`; to find a sung line, search `transcript`.

## Listen

```
start.cmd                       # serves the repo in the background and opens http://127.0.0.1:8765/site/play.html
stop.cmd                        # stops it
python -m packer serve          # the same server in the foreground
```

`play.html` loads `@strudel/web` from a CDN, ticks packs on and off, and plays what you type (Ctrl+Enter). `index.html` lists every clip with a player, a filter box and the sound name to copy. No node, no build.

## Tests

```
.venv\Scripts\pytest -q
```

## Origin

The audio core (RMS windows, region merge, WAV I/O, CORS server) comes from the multitrack-compiler-mvp. What changed: bar-grid loops from the MIDI tempo, vocal transcription, strudel-bench pack layout, a cross-pack index, and no review UI.
