# strudel-pack design

Turn the Nine Inch Nails *The Slip* multitracks (10 songs, 98 timeline-aligned stereo 44.1 kHz 16-bit WAV stems, a MIDI file per song with BPM and section markers) into Strudel sample packs, one per song, fully indexed so an AI agent can find a clip by role, section, bars or lyric text.

Source stays outside the repo (`C:\Users\Jon\Downloads\nin`). Code lives in `packer/`; generated packs in `packs/`; a static browser and a minimal Strudel runtime in `site/`.

## Layout

```
packer/           the code: python -m packer build <nin-dir> [--out packs]
  source.py       walk NIN folders -> Song(id, title, bpm, markers, stems); role from stem name
  audio.py        WAV read/write, dB helpers                 (from multitrack-compiler-mvp)
  analysis.py     windowed RMS                               (from mvp)
  segmentation.py activity regions, merge, pad               (from mvp)
  loops.py        bar-grid loop candidates (1/2/4 bars) where a stem is active
  voice.py        silero VAD phrases -> faster-whisper transcript with word times
  pack.py         write one pack folder: clips, pack.json, strudel.json, manifest.json, LICENSE-ASSETS.md
  index.py        packs/index.json + packs/INDEX.md over every pack
  server.py       stdlib http server for the repo root       (from mvp)
  cli.py          build / index / serve
packs/<song>/     output, strudel-bench user-pack layout:
  <sound>/<sound>-001.wav   a sound with numbered variants (s("discipline_drums:3"))
  pack.json       { deploy, license, source, bpm, samples: { name: { bars } } }
  strudel.json    plain Strudel sample map, _base "./"
  manifest.json   provenance: source file + sha256, region seconds, bar numbers, section marker, stats, transcript
  LICENSE-ASSETS.md
packs/index.json  flat list of every clip across packs (agent-facing)
packs/INDEX.md    same, as a table
site/index.html   pack browser over packs/index.json: cards, clip players, transcripts
site/play.html    runtime: pack checkboxes, textarea, Play/Stop; @strudel/web from CDN
tests/            one small test per non-trivial module
```

`packs/**/*.wav` is gitignored for now; once sizes are known we decide on dedupe / LFS / commit.

## Clip selection

- **Loops** (every stem): stems start at bar 1 (all stems of a song share one length), BPM from the MIDI tempo event. Slice on the bar grid into 1, 2 and 4 bar windows; keep a window when its RMS is above the activity threshold for most of its beats. No dedupe in v1; sizes get measured first.
- **Hits** (percussive / one-shot roles): the mvp activity-region extraction, so a clap or a shout comes out as its own sample.
- **Vocal phrases** (vocal roles): silero VAD splits into phrases; faster-whisper `small` (CPU) transcribes each with word timestamps. Transcript goes into manifest, pack.json and index.
- **Section**: each clip's start bar is looked up against the MIDI markers so the index says "chorus 1" etc.
- **Role** from stem name via a small keyword map: drums, perc, bass, guitar, vocal, keys, synth, drone, fx; unknown -> other.

Clips keep the source format (stereo, 16-bit, 44.1 kHz). Pre-roll 0, loops end exactly on the bar so they loop at tempo via `bars`.

## Index record (one per clip)

`sound` (strudel name), `pack`, `song`, `title`, `bpm`, `stem`, `role`, `kind` (loop|hit|phrase), `bars`, `seconds`, `startBar`, `section`, `rmsDb`, `peakDb`, `transcript`, `file`.

## License

The Slip: CC BY-NC-SA 3.0, attribution Nine Inch Nails. Written into every pack's LICENSE-ASSETS.md and pack.json (`license: "CC-BY-NC-SA-3.0"`).

## Runtime

`site/play.html` loads `@strudel/web` from a CDN, lists packs from `packs/index.json`, and on Play calls `samples('../packs/<p>/strudel.json')` for each ticked pack then `evaluate(textarea)`. Served by `python -m packer serve` (stdlib, CORS on). No node.

## Out of scope (v1)

Dedupe, LFS, accept/reject review UI, embeddings, cross-song role packs.
