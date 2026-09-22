---
name: sound-store
description: Shop for Strudel samples from the strudle-pack store (Nine Inch Nails "The Slip" stems cut into bar-exact loops, hits and transcribed vocal phrases). Use when a song, riff or Strudel project in this repo needs real drum/bass/guitar/synth loops or sung phrases, when the user mentions strudle-pack, NIN, The Slip, or "the sound store", or asks to add / export / pull in a sample pack. Searches the catalog, picks a subset, exports it as a self-contained pack folder into this repo.
---

# Sound store

The store is a separate clone of `strudle-pack`. Default location: `E:\github2\strudle-pack`. If it is not there, ask for the path. Everything below runs from that directory with its venv:

```
cd /d E:\github2\strudle-pack
.venv\Scripts\python -m packer <command>
```

## What it sells

Ten songs from Nine Inch Nails *The Slip* (CC BY-NC-SA 3.0, attribution required, no commercial use, ShareAlike). Each song is a pack; each stem of the song (drums, bass, guitars, synths, keys, vocals, perc) is cut into:

| kind | what | how to play |
|---|---|---|
| `l1` `l2` `l4` | 1 / 2 / 4 bar loops, cut exactly on the song's bar grid | `s("<sound>").fit()` at the song's tempo, `bars` tells Strudel the length |
| `hit` | a detected burst (perc, one-shots, wordless vocals) with a short tail | `s("~ <sound>")` |
| `ph` | a sung phrase with its transcript | `s("<sound>")` |

Sound names look like `discipline_drums_l2_015`: `<song>_<stem>_<kind>_<nnn>`. Every clip record has: `sound pack title bpm stem role kind bars seconds startBar section rmsDb peakDb transcript file`. `section` is the song's own marker label at that bar (`Chorus 1`, `a2`, `Drm break`), `rmsDb` is loudness (higher is louder), `role` is one of `vocal drums perc bass guitar keys drone synth other`.

Songs and tempos: 999-999 (91), 1-000-000 (136), letting-you (91), discipline (122), echoplex (124), head-down (122), lights-in-the-sky (55), corona-radiata (55), the-four-of-us-are-dying (83), demon-seed (132). Loops only fit a project at (or at a clean ratio of) the song's bpm, so filter by `pack` or `bpm` first.

## Search

```
.venv\Scripts\python -m packer find role=drums kind=l2 pack=discipline section=chorus --sort rmsDb --desc --limit 10
.venv\Scripts\python -m packer find transcript=feel                        # sung lines containing a word
.venv\Scripts\python -m packer find bpm=122 role=bass bars=2 --json        # any column; --json gives full records
```

Filters are `key=value`, all must hold. Text is a case-insensitive substring; numbers take `=`, `>x`, `<x` (quote them on Windows: `rmsDb=">-20"`). Sort with `--sort <col>` and `--desc`. The catalog is in git, so `find` works even before the audio is built; `export` needs the audio. If `export` says clips are not on disk, tell the user to build the packs (README, "Fabricate the packs") and stop.

For a human-readable overview, `packs/INDEX.md` lists every pack, its stems and every phrase transcript.

## Pick

Choose the fewest clips that do the job: one drum loop, one bass loop, a phrase, not a bank. Prefer `l2` (two bars is what most riffs want), the loudest few in the section you need, and clips from one song so tempo is consistent. Show the user the shortlist (`--dry-run` prints the table) before copying anything.

## Export into this repo

```
.venv\Scripts\python -m packer export <this-repo>\samples\user\<pack-name>  <sound> <sound> ...  [key=value ...] [--deploy]
```

Sound names and filters can mix; the result is their union. `<pack-name>` is yours to choose (`nin-discipline`, `slip-drums`). The folder is self-contained:

```
<pack-name>/
  <sound>.wav          one loose wav per sound, so s("<sound>") plays it
  pack.json            { deploy, license, source, samples: { <sound>: { bars } } }
  strudel.json         { <sound>: "<sound>.wav" }  for plain Strudel: samples('<url>/<pack-name>/strudel.json')
  manifest.json        the clips' records (section, transcript, bpm, markers)
  LICENSE-ASSETS.md    keep it with the audio
```

- **strudle-bench repo** (`samples/user/` exists, songs use `song({...})`): export straight into `samples/user/<pack-name>/`, add `packs: ['<pack-name>']` to the song, run `npm run check`. `--deploy` if the pack should ship with the Pages build (the license allows it; attribution is in the folder).
- **Any other Strudel project**: export anywhere it will be served, then `samples('<url>/<pack-name>/strudel.json', '<url>/<pack-name>/')` (the map, then its folder). Set `setcps(<bpm>/60/<beats per cycle>)` from the song's bpm so the loops line up.

Re-running `export` into the same folder adds files and rewrites the JSON to the new selection only, so export the full wanted set in one command. Never edit the wavs; never commit them without the LICENSE-ASSETS.md beside them.
