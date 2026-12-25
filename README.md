<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/brand/strudel-pack-logo-white.svg">
  <img src="site/brand/strudel-pack-logo-black.svg" alt="" width="288">
</picture>

# strudel-pack

A sound store for [Strudel](https://strudel.cc). It cuts a folder of multitrack stems into sample packs, one per song, and keeps a catalog an AI agent (or you) can search by role, section, bar length, lyric or feel. Built for the Nine Inch Nails multitrack releases: *The Slip* (10 songs) and *Ghosts I-IV* (38 instrumentals), both CC BY-NC-SA 3.0.

**What is in git:** the code, the catalog (`packs/index.json`, `packs/INDEX.md`, each pack's `pack.json` / `strudel.json` / `manifest.json`), the list of where more stems can be fetched and on what terms (`packer/sources.json`), and a tempo map for each of their songs (`packer/tempo/`). **What is not:** the source stems and the cut audio. Clone the repo and you can browse and search everything; to hear or export anything, fabricate the packs once (below).

```
packer/     the code            python -m packer build | analyze | index | find | export | serve | sources | fetch | tempo
packs/      the packs           one folder per song; the audio is gitignored, the JSON is not
site/       static pages        index.html browses the catalog, play.html plays Strudel against the packs (for humans)
site/brand/ the brand kit       the logo, the favicon and BRAND.md, the guide to using them
tests/      a small pytest suite; conftest.py fakes a one-song source tree
pyproject.toml                  dependencies and the `packer` command
.claude/skills/sound-store/     the skill an agent in another repo uses to shop here
```

## Install

Python 3.11 or newer (CI uses 3.12).

```
python -m venv .venv
.venv\Scripts\pip install -e ".[dev,voice]"     # voice = faster-whisper (CPU); drop it to build without transcripts
```

## Fabricate the packs

The catalog in git was built from the official multitrack releases of *The Slip* and *Ghosts I-IV*: one zip per song, each holding a song folder with `Audio Files/*.wav` (stereo 16-bit 44.1 kHz stems, all the same length, starting at bar 1) and one `.mid` with tempo, meter and section markers. nin.com's remix site is gone; the same zips are mirrored on archive.org (search "nine inch nails the slip multitracks", "ghosts i-iv multitracks").

1. Unzip each one into a folder named after the zip, all under one directory:

   ```
   C:\Users\Jon\Downloads\nin\
     Official - Ghosts I-IV 01 Ghosts I (original full length wav)\
     ...
     Official - Ghosts I-IV 38 Ghosts (original full length wav)\
     Official - The Slip 01 999,999 (original full-length wav)\
     ...
     Official - The Slip 10 Demon Seed (original full-length wav)\
   ```

   The folder name gives the album, track number and title (`Official - <Album> <NN> <Title> (`). The pack id is the title's slug (`discipline`, `1-000-000`); when several songs share a title, as the Ghosts tracks do, the track number is prepended, which is how the album names them anyway (`1 Ghosts I` → `1-ghosts-i`, `37 Ghosts` → `37-ghosts`). Keep the folder names or the ids in the catalog will not match yours.

2. Build:

   ```
   python -m packer build C:\Users\Jon\Downloads\nin                 # every song; whisper takes a while on the Slip vocals
   python -m packer build C:\Users\Jon\Downloads\nin --only discipline --no-voice
   ```

   Re-running `build` keeps any song whose stems (by sha256) and config match its manifest and only cuts the rest; `--force` rebuilds everything. Loops and hits are deterministic and land on the same names as the committed catalog. Phrase clips (`ph`) come from whisper and can differ slightly between faster-whisper versions. `build` rewrites the catalog from your output, so after a build the catalog always matches what is on your disk. `manifest.json` carries the sha256 of every source stem if you want to confirm you have the same files.

3. Check: `python -m packer find pack=discipline --limit 3` prints clips, and `packs/discipline/drums/` has wavs.

## How stems become clips

Stem names lose the prefix they share (`Discipline Drums` → `drums`) and a shared last word (`Drone 37` → `drone`), and get a role from keywords (`vocal`, `drums`, `perc`, `bass`, `guitar`, `keys`, `strings`, `winds`, `drone`, `synth`, `other`; the map is in `source.py` and a change to it rebuilds the packs it touches on the next `build`). Each stem becomes:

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

## The catalog

`packs/index.json` is the machine view: `packs[]` (id, title, bpm, markers, stems with clip counts, bytes) and `clips[]`, one record per clip:

```
sound  pack  title  album  bpm  stem  role  kind  bars  seconds  startBar  section  rmsDb  peakDb  transcript  file
```

plus, per clip, the **feel**: strudel-bench's axes and the words they spell.

```
density brightness weight space articulation aggression groove variation organicness width register   0..1 each
feel    ["dark", "punchy", "very sparse"]        moods  ["ominous"]        pitchHz  pitchRange  wordsPerSec
```

`packs/INDEX.md` is the human view: per-pack tables and every phrase's transcript with its feel.

Search it from the command line (works with the JSON alone, no audio needed):

```
python -m packer find role=drums kind=l2 pack=discipline section=chorus --sort rmsDb --desc --limit 10
python -m packer find transcript=feel                       # sung lines containing "feel"
python -m packer find role=bass bars=4 rmsDb=">-20" --json  # full records
python -m packer find feel=dark role=guitar kind=l2         # by vocabulary word
python -m packer find moods=ominous density="<.3"           # by mood and axis
python -m packer find role=vocal kind=ph pitchRange=">7" wordsPerSec="<1.5"   # a long melodic line, not a shout
```

Filters are `key=value` over any clip column. Text matches as a case-insensitive substring (a list column like `feel` matches any of its words); numbers take `=`, `>x` or `<x`. Every filter must hold.

## Feel: the strudel-bench vocabulary, measured

[strudel-bench](https://github.com/jonborchardt/strudel-bench) describes music with twelve axes in 0..1 (0.5 is baseline) and words that move them: *dark* is brightness −0.3, *punchy* is articulation +0.4, *sparse* is density −0.35, *ominous* is a mood over several. Ten of the axes have a measurement in its `lib/analyze.mjs`, the code its Verify card runs on renders. `packer/features.py` is a numpy port of that file, metric for metric, so a clip's numbers are the ones strudel-bench would measure back:

| axis | metric | what it reads |
|---|---|---|
| density | onsetsPerSec | how many hits |
| brightness | centroidHz | spectral centre |
| weight | lowRatio | energy under 150 Hz |
| space | tail | energy at the end of a bar vs its start |
| articulation | crest | peak over rms: punchy vs sustained |
| aggression | flatness | noise-like vs tonal spectrum |
| groove | swing | lateness of off-beat eighths |
| variation | novelty | how unlike consecutive half-bars are |
| organicness | jitter | spread around the sixteenth grid |
| width | width | side/mid energy |
| register | pitchHz | autocorrelation pitch, tonal stems only |

`drive` has no honest measurement in strudel-bench either, so it is left out. Each axis is the clip's **percentile within the whole store** (so brightness 0.9 is brighter than 90% of every clip here, and 0.5 is the middle), computed at index time. `feel` applies strudel-bench's own `describeAxes` rule with a vendored copy of its `descriptors.json` (`packer/vocab/`): every axis at least 0.15 from the middle names its strongest word, *very* at 0.35. `moods` are the overlays (`overlays.json`) whose direction the clip's axes agree with. Vocal phrases add `pitchHz`, `pitchRange` (semitones between the 10th and 90th percentile) and `wordsPerSec`.

The raw metrics live on each clip in `manifest.json` under `metrics`; `build` measures a pack as it cuts it, and `python -m packer analyze [--only id]` re-measures the packs already on disk and rebuilds the catalog. The vocabulary is copied, not linked: when strudel-bench's words change, copy the two JSON files again.

## Shopping: take a subset into another repo

This repo is the store; other repos keep only what they use. `export` copies chosen clips into one self-contained pack folder:

```
python -m packer export ..\strudel-bench\samples\user\nin-slip  discipline_drums_l2_015 discipline_bass_l2_009  pack=discipline kind=ph
python -m packer export ..\strudel-bench\samples\user\nin-slip  role=drums kind=l2 section=chorus --dry-run   # list, copy nothing
```

Arguments are sound names and/or `find` filters (all filters apply together); the two sets are unioned. The folder gets:

```
nin-slip/
  discipline_drums_l2_015.wav       one loose wav per sound, named after the sound   → s("discipline_drums_l2_015")
  pack.json                         { deploy, license, source, samples: { <sound>: { bars } } }   strudel-bench user pack
  strudel.json                      { <sound>: "<sound>.wav" }                                     plain Strudel: samples('<url>/strudel.json')
  manifest.json                     the clips' catalog records (song, stem, bar, section, transcript) and the songs' tempo + markers
  LICENSE-ASSETS.md                 CC BY-NC-SA 3.0, attribution Nine Inch Nails
```

In a [strudel-bench](https://github.com/jonborchardt/strudel-bench) repo the destination is `samples/user/<pack>/`, the song declares `packs: ['<pack>']`, and `npm run check` will confirm every sound resolves. `--deploy` writes `deploy: true` so the pack ships with a Pages build. Sound names carry the song id, so packs exported from different songs never collide; two exports of the same clip into two pack folders would.

An agent in another repo does this through the skill in [.claude/skills/sound-store/SKILL.md](.claude/skills/sound-store/SKILL.md): copy that folder into the other repo's `.claude/skills/` (or into `~/.claude/skills/` to have it everywhere) and tell it where this clone lives.

## More sources, fetched when asked for

The store does not hold other artists' stems. It holds a list of where they are and on what terms, [packer/sources.json](packer/sources.json), and downloads one when a song needs it:

```
python -m packer sources                          # every row: artist, title, kind, use, licence, MB
python -m packer sources artist=reznor --json     # with the evidence URL, the quoted sentence and the caveats
python -m packer fetch nin-year-zero --only survivalism --dry-run    # which files, how big
python -m packer fetch nin-year-zero --only survivalism              # into stems/nin-year-zero/ (gitignored)
python -m packer build stems\nin-year-zero --no-voice                # packs stamped with that row's licence
```

Each row is one of three kinds, and the difference decides what may leave this machine:

| `use` | meaning | today |
|---|---|---|
| `open` | a public licence or the public domain, read from the page named in the row | The Slip, Ghosts I-IV, the two Byrne/Eno *Bush of Ghosts* multitracks, the Wired CD, NASA Apollo audio |
| `granted` | the artist gave the session away to remix, no public licence was read, and the owner of this repo has said the use is covered; treated as open, on that word | Nine Inch Nails: Year Zero, The Hand That Feeds, Only |
| `personal` | the artist gave the session away to remix, and no public licence was found | two *Social Network* cues, How To Destroy Angels, Saul Williams |

A pack built from a `personal` source says so in its `LICENSE-ASSETS.md`, and `export --deploy` refuses it. The same file lists the artists that were asked for and have nothing to fetch (sold stems, closed contests, app-only releases, or nothing at all), and what must never be added: game rips, stems separated from a released record, third-party uploads of paid stems.

`fetch` checks every download against the sha1 archive.org publishes, unpacks zips one folder each, and drops the song's tempo map into any song folder that has none. It does not unpack `.7z`. `build` reads wav, flac and mp3: a song folder's stems are the audio files of the one folder nearest the top that holds any, and a loose audio file (a whole mix, a recording) is a one-stem song. A song with no tempo map is cut as if 120 bpm 4/4 and `build` says so: its hits are usable, its loops are not on the song's bars.

## Tempo maps

Most of these releases ship no tempo map, and without one a stem is just a long file. This repo keeps one per song in [packer/tempo/](packer/tempo/): a small MIDI file with the tempo, the meter and, where the release had them, the section markers on their bar lines. Drop it into a DAW beside the stems and the grid is right. The audio is yours to fetch; the map is here.

```
python -m packer tempo                      # every map: source, song, bpm, meter, key, where the number came from
python -m packer tempo source=year song=vessel
```

`packer/tempo/tempo.json` is the record and says where each number came from:

- `from: release` is the release's own word, quoted in the row: the *Markers and Tempo* MIDI file of *The Slip* and *Ghosts I-IV* (with section markers), or the readme beside the stems ("Recorded at 91.9941 BPM 4/4 and in the key of G").
- `from: measured` was found from the fetched audio, and the row says how well it fits.
- `check` is on a row whose map was held against real stems: the drum onsets stay on the grid from the start of the song to the end.

Every map assumes bar 1 starts at the first sample of the stems, which is how these sessions were bounced and what the checks found. A song the release gives two tempos or two meters for (*Another Version of the Truth*, Saul Williams' *Break*) has a row and no map, because the release does not say where they change. *Survivalism* is stated at 260 BPM: its bars are half as long as the ones a listener counts.

## Listen (humans)

```
start.cmd                       # serves the repo in the background and opens http://127.0.0.1:8765/site/play.html
stop.cmd                        # stops it
python -m packer serve          # the same server in the foreground
```

`index.html` is the catalog as a sortable, filterable table with a player per clip, a riff button, and the feel, moods and axis columns (`<.3` in the brightness box is the darkest third). `play.html` loads `@strudel/web` from a CDN and plays what you type (Ctrl+Enter). No node, no build. The pages are for people; agents use `find` and `export`.

## Tests

```
.venv\Scripts\pytest -q
```

This repo is run by orch, and `main` is protected (required CI check, no direct push, no force-push), so every change goes through a pull request. CI runs `pytest -q` (Ubuntu, Python 3.12) on every pull request and every push to `main`. The check an orch job must pass, in `factory.json`, is the same suite in a throwaway environment:

```
uv run --no-project --with-editable ".[dev]" pytest -q
```

## Origin

The audio core (RMS windows, region merge, WAV I/O, CORS server) comes from the multitrack-compiler-mvp. What changed: bar-grid loops from the MIDI tempo, vocal transcription, strudel-bench pack layout, a cross-pack catalog, find/export, and no review UI.
