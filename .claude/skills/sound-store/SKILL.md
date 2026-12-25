---
name: sound-store
description: Shop for Strudel samples from the strudel-pack store (Nine Inch Nails "The Slip" and "Ghosts I-IV" stems cut into bar-exact loops, hits and transcribed vocal phrases), and fetch other artists' officially released stems on request with their licence known. Use when a song, riff or Strudel project in this repo needs real drum/bass/guitar/synth loops or sung phrases, when the user mentions strudel-pack, NIN, The Slip, Ghosts, or "the sound store", asks whether a named artist's stems, voice or multitracks can be had ("is there any Bowie", "get the Year Zero drums"), or asks to add / export / pull in a sample pack. Searches the catalog, picks a subset, exports it as a self-contained pack folder into this repo.
---

# Sound store

The store is a separate clone of `strudel-pack`. Default location: `E:\github2\strudel-pack`. If it is not there, ask for the path. Everything below runs from that directory with its venv:

```
cd /d E:\github2\strudel-pack
.venv\Scripts\python -m packer <command>
```

## What it sells

Two Nine Inch Nails multitrack releases (CC BY-NC-SA 3.0, attribution required, no commercial use, ShareAlike): *The Slip*, ten songs with vocals, and *Ghosts I-IV*, thirty-eight instrumentals (drones, pianos, marimbas, banjos, modular synths, found sounds, beats) at tempos from 54 to 158 bpm. Each song is a pack; each stem of the song is cut into:

| kind | what | how to play |
|---|---|---|
| `l1` `l2` `l4` | 1 / 2 / 4 bar loops, cut exactly on the song's bar grid | `s("<sound>").fit()` at the song's tempo, `bars` tells Strudel the length |
| `hit` | a detected burst (perc, one-shots, wordless vocals) with a short tail | `s("~ <sound>")` |
| `ph` | a sung phrase with its transcript | `s("<sound>")` |

Sound names look like `discipline_drums_l2_015`: `<song>_<stem>_<kind>_<nnn>`. Every clip record has: `sound pack title album bpm stem role kind bars seconds startBar section rmsDb peakDb transcript file`. `section` is the song's own marker label at that bar (`Chorus 1`, `a2`, `Drm break`), `rmsDb` is loudness (higher is louder), `role` is one of `vocal drums perc bass guitar keys strings winds drone synth other` (guitar includes banjo and mandolin; keys includes vibes, kalimba, dulcimer, mellotron; drone includes the Ghosts saarang and atmosphere stems).

**Feel columns, in strudel-bench's own vocabulary.** Each clip also carries the strudel-bench axes as 0..1 percentiles of the whole store (0.5 is the middle clip): `density brightness weight space articulation aggression groove variation organicness width register` (register only on tonal stems). They are measured with a port of strudel-bench's `lib/analyze.mjs`, so a request like "darker, punchier" maps straight onto them: `brightness="<.3"`, `articulation=">.7"`. Two list columns spell them as words, using strudel-bench's descriptors and overlays: `feel` (dark, bright, punchy, smooth, sparse, busy, massive, light, dreamy, dry, wide, narrow, swung, straight, human, mechanical, aggressive; *very* when far out; a heavy clip is spelled `massive` and a spacious one `dreamy`, `feel=heavy` and `feel=spacious` match nothing) and `moods` (sad, happy, ominous, euphoric, hypnotic, chaotic, playful, cinematic). Vocal phrases add `pitchHz`, `pitchRange` (semitones spanned; under 3 is a held note, over 7 a melodic line) and `wordsPerSec` (over 3 is spoken or rapped, under 1.5 is sung slowly).

When the user's brief is in that vocabulary ("something ominous and sparse", "a punchy dark drum loop"), filter on `feel=` / `moods=` first, then tighten with an axis number. When the brief is about content ("a chorus bass line", "the line about falling"), start from `role`, `section`, `transcript`.

The Slip packs and tempos: 999-999 (91), 1-000-000 (136), letting-you (91), discipline (122), echoplex (124), head-down (122), lights-in-the-sky (55), corona-radiata (55), the-four-of-us-are-dying (83), demon-seed (132). Ghosts packs are `1-ghosts-i` … `36-ghosts-iv`, `37-ghosts`, `38-ghosts`; `packs/INDEX.md` lists each with its tempo, stems and sections. Loops only fit a project at (or at a clean ratio of) the song's bpm, so filter by `pack` or `bpm` first, or `album=ghosts` / `album=slip` to stay in one release.

## Something the store does not stock

When the user asks for another artist's voice or instruments ("get me a Reznor piano", "is there any Bowie?"), the store keeps a manifest of what can be fetched on demand and on what terms, with no audio until asked:

```
.venv\Scripts\python -m packer sources artist=<name>            # rows that match; stderr lists the artists with nothing to fetch
.venv\Scripts\python -m packer sources --json                   # evidence URL, quoted licence sentence, caveats
.venv\Scripts\python -m packer fetch <id> --only <song> --dry-run
.venv\Scripts\python -m packer fetch <id> --only <song>         # into the store's stems/<id>/
.venv\Scripts\python -m packer build stems\<id> --no-voice      # then find / export as below
```

- Read the row's `use` before anything else. `open`: export and commit under the row's terms (most are NonCommercial and ShareAlike; say so to the user). `granted` (the other Nine Inch Nails sessions): the same, on the store owner's word that the use is covered. `personal`: the artist gave it away to remix but no public licence was found, so the clips stay on this machine. Do not commit them, do not `--deploy` (export refuses), do not publish a render that plays them, and tell the user that a song using them will not check clean on a fresh clone.
- An artist listed under `nothing_to_fetch` in `packer/sources.json` has been looked for: tell the user what that line says and stop. Do not go looking for a rip, a leak, a game extraction or a separated stem; `rejected` in the same file says why.
- Fetch one song, not a release (`--only`); a release is gigabytes.
- **Tempo maps.** `.venv\Scripts\python -m packer tempo source=<id>` lists the store's map for each song (bpm, meter, key, and whether the number is the release's own or measured); the `.mid` files are in `packer/tempo/<id>/`. `fetch` puts the map into each song folder that has none, which is what makes `build` cut on the right bars. Use the map's bpm for the song, never a guess from the audio. A song listed with no file has more than one tempo or meter: its loops are not bar-exact, take hits and phrases only.
- `build` cuts wav, flac and mp3 stems on a MIDI tempo map, and a loose audio file as a one-stem song. The Wired CD, NASA and Byrne/Eno rows have no map: `build` says so and cuts them as if 120 bpm 4/4, so take their hits, not their loops, or measure a tempo and add a row to `packer/tempo/tempo.json` first.
- A release that is in neither list: say so, and offer to look for it. A new row needs the licence read at its source (the store's CLAUDE.md, "Adding a row").

## Search

```
.venv\Scripts\python -m packer find role=drums kind=l2 pack=discipline section=chorus --sort rmsDb --desc --limit 10
.venv\Scripts\python -m packer find transcript=feel                        # sung lines containing a word
.venv\Scripts\python -m packer find bpm=122 role=bass bars=2 --json        # any column; --json gives full records
.venv\Scripts\python -m packer find feel=punchy feel=dark role=drums kind=l2 --sort rmsDb --desc
.venv\Scripts\python -m packer find moods=ominous role=synth density="<.3" space=">.6"
.venv\Scripts\python -m packer find role=vocal kind=ph pitchRange=">7" wordsPerSec="<1.5" --sort seconds --desc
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

- **strudel-bench repo** (`samples/user/` exists, songs use `song({...})`): export straight into `samples/user/<pack-name>/`, add `packs: ['<pack-name>']` to the song, run `npm run check`. `--deploy` if the pack should ship with the Pages build (the license allows it; attribution is in the folder).
- **Any other Strudel project**: export anywhere it will be served, then `samples('<url>/<pack-name>/strudel.json', '<url>/<pack-name>/')` (the map, then its folder). Set `setcps(<bpm>/60/<beats per cycle>)` from the song's bpm so the loops line up.

Re-running `export` into the same folder adds files and rewrites the JSON to the new selection only, so export the full wanted set in one command. Never edit the wavs; never commit them without the LICENSE-ASSETS.md beside them.
