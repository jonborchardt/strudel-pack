from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

from .index import build_index
from .pack import BuildConfig, build_pack
from .server import serve
from .source import find_songs

REPO = Path(__file__).resolve().parent.parent


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="packer", description="Make indexed Strudel packs from multitrack stems.")
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build", help="build one pack per song folder, then the index")
    b.add_argument("source", type=Path, help="folder holding one subfolder per song (the NIN download)")
    b.add_argument("--out", type=Path, default=REPO / "packs")
    b.add_argument("--only", help="comma-separated song ids to build")
    b.add_argument("--no-voice", action="store_true", help="skip transcription; vocal stems get hits instead of phrases")
    b.add_argument("--sizes", default="1,2,4", help="loop lengths in bars")
    b.add_argument("--threshold-db", type=float, default=-55.0)
    b.add_argument("--whisper-model", default="small")
    i = sub.add_parser("index", help="rebuild packs/index.json and INDEX.md from the pack manifests")
    i.add_argument("--out", type=Path, default=REPO / "packs")
    s = sub.add_parser("serve", help="serve the repo so site/play.html can load the packs")
    s.add_argument("--port", type=int, default=8765)
    a = p.parse_args(argv)

    if a.cmd == "build":
        songs = find_songs(a.source)
        if a.only:
            wanted = set(a.only.split(","))
            songs = [x for x in songs if x.id in wanted]
            missing = wanted - {x.id for x in songs}
            if missing:
                print(f"unknown song id(s): {', '.join(sorted(missing))}", file=sys.stderr)
                return 2
        if not songs:
            print(f"no songs found under {a.source}", file=sys.stderr)
            return 2
        cfg = BuildConfig(sizes=tuple(int(x) for x in a.sizes.split(",")), threshold_db=a.threshold_db,
                          voice=not a.no_voice, whisper_model=a.whisper_model)
        total_clips = total_bytes = 0
        for song in songs:
            t0 = time.time()
            print(f"{song.id}: {song.title}, {song.bpm:g} bpm, {len(song.stems)} stems", file=sys.stderr)
            m = build_pack(song, a.out, cfg)
            total_clips += m["clipCount"]
            total_bytes += m["bytes"]
            print(f"{song.id}: {m['clipCount']} clips, {m['bytes'] / 1e6:.0f} MB, {time.time() - t0:.0f}s", file=sys.stderr)
        build_index(a.out)
        print(f"total: {len(songs)} packs, {total_clips} clips, {total_bytes / 1e6:.0f} MB -> {a.out}", file=sys.stderr)
    elif a.cmd == "index":
        index = build_index(a.out)
        print(f"{len(index['packs'])} packs, {len(index['clips'])} clips -> {a.out / 'index.json'}")
    elif a.cmd == "serve":
        serve(REPO, port=a.port)
    return 0
