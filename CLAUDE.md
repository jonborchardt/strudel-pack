# strudle-pack

A sound store: multitrack stems in, one Strudel sample pack per song out, plus a catalog other repos shop from. Nine Inch Nails *The Slip* (CC BY-NC-SA 3.0) is the stock. README.md has the human walkthrough; this file is what an agent working in this repo needs.

## What is and is not in git

- Committed: `packer/`, `site/`, `tests/`, and the catalog: `packs/index.json`, `packs/INDEX.md`, every `packs/<song>/{pack,strudel,manifest}.json` and `LICENSE-ASSETS.md`.
- Ignored: `packs/**/*.wav` (5.3 GB when built) and the source stems (outside the repo, `C:\Users\Jon\Downloads\nin` on Jon's machine). Never try to commit audio. Never assume the wavs exist: `find` works on the JSON alone, `export`, `serve` and the site need a build.
- After any `packer build`, the catalog JSON changes (timestamps, whisper phrases). Commit it only when the build was intentional.

## Commands

```
python -m packer build <source-dir> [--only id,id] [--no-voice] [--force]   # cut packs + rebuild catalog; unchanged songs are kept unless --force
python -m packer index                                          # catalog only, from the manifests on disk
python -m packer find key=value ... [--sort col] [--desc] [--limit n] [--json]
python -m packer export DEST sound... key=value... [--dry-run] [--deploy]
python -m packer serve                                          # http://127.0.0.1:8765 for site/
.venv\Scripts\pytest -q
```

Use the venv: `.venv\Scripts\python -m packer ...`.

## Layout

- `packer/source.py` finds songs (folder per song, `*.wav` stems, first `*.mid` for bpm / meter / markers), names stems, assigns roles.
- `packer/loops.py`, `segmentation.py`, `analysis.py`, `audio.py`: bar-grid loops, activity hits, RMS, WAV I/O.
- `packer/voice.py`: faster-whisper phrases with word times (optional dependency).
- `packer/pack.py`: writes one pack folder. `packer/index.py`: folds manifests into the catalog.
- `packer/store.py`: `find` (filters over catalog clips) and `export_pack` (subset → self-contained pack folder). `cli.py` wires it all.
- `site/`: static, humans only. Do not add agent-facing features there; the CLI is the agent interface.
- `.claude/skills/sound-store/`: the skill a *different* repo's agent uses to shop here. Keep it in step with `find` / `export` flags.

## Conventions

- Sound name = `<pack>_<stem>_<kind>_<nnn>` with `-` → `_`; pack id = song title slug. Kinds: `l1` `l2` `l4` loops (bar-exact), `hit`, `ph` (phrase with transcript).
- Exported packs follow strudle-bench's user-pack layout (`E:\github2\strudle`, `samples/user/<pack>/`): loose wav per sound, `pack.json` `{ deploy, license, source, samples }`, `samples` defs only use keys strudle's `DEF_KEYS` accepts (`sound begin end bars slices stretch`). Extra metadata goes in `manifest.json`, not `pack.json`.
- Reuse what is here before writing a helper (audio/segmentation come from the multitrack-compiler-mvp). Clips are never normalized or resampled.
- Every module gets one small test in `tests/`; the `nin_root` fixture in `conftest.py` fakes a one-song source tree.
- License is CC BY-NC-SA 3.0, attribution Nine Inch Nails; every pack and every export carries LICENSE-ASSETS.md. Do not drop it.
