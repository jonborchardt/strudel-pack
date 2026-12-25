from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

from .features import analyze_pack
from .index import build_index
from .pack import BuildConfig, build_pack, unchanged
from .server import serve
from .licensing import LICENSE
from .midi import install_maps, load_maps, write_maps
from .source import find_songs
from .sources import fetch, find_sources, license_of, load_sources, source_row
from .store import COLUMNS, export_pack, find, load_index, pack_licenses, table
from .vocab import AXES

REPO = Path(__file__).resolve().parent.parent


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="packer", description="Make indexed Strudel packs from multitrack stems.")
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build", help="build one pack per song folder, then the index")
    b.add_argument("source", type=Path, help="folder holding one subfolder per song (the NIN download)")
    b.add_argument("--out", type=Path, default=REPO / "packs")
    b.add_argument("--only", help="comma-separated song ids to build")
    b.add_argument("--force", action="store_true", help="rebuild every song; without it a song whose stems and config match its manifest is kept")
    b.add_argument("--no-voice", action="store_true", help="skip transcription; vocal stems get hits instead of phrases")
    b.add_argument("--sizes", default="1,2,4", help="loop lengths in bars")
    b.add_argument("--threshold-db", type=float, default=-55.0)
    b.add_argument("--whisper-model", default="small")
    i = sub.add_parser("index", help="rebuild packs/index.json and INDEX.md from the pack manifests")
    i.add_argument("--out", type=Path, default=REPO / "packs")
    z = sub.add_parser("analyze", help="measure every clip on disk (strudel-bench's metrics, pitch) into the manifests, then reindex")
    z.add_argument("--out", type=Path, default=REPO / "packs")
    z.add_argument("--only", help="comma-separated pack ids")
    s = sub.add_parser("serve", help="serve the repo so site/play.html can load the packs")
    s.add_argument("--port", type=int, default=8765)
    q = sub.add_parser("find", help="search the catalog: packer find role=drums kind=l2 section=chorus --sort rmsDb --desc")
    q.add_argument("filters", nargs="*", metavar="key=value",
                   help=f"{', '.join(COLUMNS)}, startBar, peakDb, pitchHz, pitchRange, wordsPerSec, and the axes "
                        f"{' '.join(AXES)} (0..1); text is a substring, numbers take =, >x, <x")
    q.add_argument("--sort", help="column to sort by")
    q.add_argument("--desc", action="store_true", help="sort descending (loudest first: --sort rmsDb --desc)")
    q.add_argument("--limit", type=int, default=50)
    q.add_argument("--json", action="store_true", help="print the full records as JSON instead of a table")
    q.add_argument("--packs", type=Path, default=REPO / "packs")
    e = sub.add_parser("export", help="copy clips into a pack folder another repo can keep: packer export DEST sound... key=value...")
    e.add_argument("dest", type=Path, help="the pack folder to write, e.g. ../strudel-bench/samples/user/nin-slip")
    e.add_argument("what", nargs="+", metavar="sound|key=value", help="sound names and/or find filters; all filters apply together")
    e.add_argument("--deploy", action="store_true", help="pack.json deploy: true (ship with a strudel-bench Pages build)")
    e.add_argument("--dry-run", action="store_true", help="list what would be copied and stop")
    e.add_argument("--packs", type=Path, default=REPO / "packs")
    o = sub.add_parser("sources", help="list what can be fetched and on what terms: packer sources artist=reznor use=open")
    o.add_argument("filters", nargs="*", metavar="key=value", help="any manifest field as a substring: artist, title, use, license, kind, status")
    o.add_argument("--json", action="store_true", help="print the full rows, with evidence, quotes and notes")
    f = sub.add_parser("fetch", help="download one source from the manifest: packer fetch nin-year-zero --only survivalism")
    f.add_argument("id", help="a source id from `packer sources`")
    f.add_argument("--dest", type=Path, help="where to put it (default stems/<id>, gitignored)")
    f.add_argument("--only", help="keep only files whose name contains this")
    f.add_argument("--dry-run", action="store_true", help="list the files and sizes and stop")
    t = sub.add_parser("tempo", help="list the tempo maps in packer/tempo (packer tempo source=year song=vessel); --write remakes the .mid files from tempo.json")
    t.add_argument("filters", nargs="*", metavar="key=value", help="source, song, from, key as substrings")
    t.add_argument("--write", action="store_true", help="rewrite every .mid from tempo.json")
    a = p.parse_args(argv)

    if a.cmd == "build":
        row = source_row(a.source)  # a fetched folder carries its release and licence; the stock's otherwise
        songs = find_songs(a.source, row["title"]) if row else find_songs(a.source)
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
        license = license_of(row) if row else LICENSE
        if license["use"] == "personal":
            print(f"note: {license['terms']}", file=sys.stderr)
        total_clips = total_bytes = built = 0
        for song in songs:
            t0 = time.time()
            m = None if a.force else unchanged(song, a.out, cfg)
            if m is None:
                print(f"{song.id}: {song.title}, {song.bpm:g} bpm, {len(song.stems)} stems", file=sys.stderr)
                if not (song.dir.is_dir() and any(song.dir.rglob("*.mid"))):
                    print(f"{song.id}: no tempo map, so loops are cut as if 120 bpm 4/4 and are off the song's bars; "
                          "hits and phrases are unaffected", file=sys.stderr)
                build_pack(song, a.out, cfg, license)
                m = analyze_pack(a.out / song.id)
                built += 1
                print(f"{song.id}: {m['clipCount']} clips, {m['bytes'] / 1e6:.0f} MB, {time.time() - t0:.0f}s", file=sys.stderr)
            else:
                print(f"{song.id}: unchanged, kept ({m['clipCount']} clips)", file=sys.stderr)
            total_clips += m["clipCount"]
            total_bytes += m["bytes"]
        build_index(a.out)
        print(f"total: {len(songs)} packs ({built} built, {len(songs) - built} kept), {total_clips} clips, {total_bytes / 1e6:.0f} MB -> {a.out}", file=sys.stderr)
    elif a.cmd == "index":
        index = build_index(a.out)
        print(f"{len(index['packs'])} packs, {len(index['clips'])} clips -> {a.out / 'index.json'}")
    elif a.cmd == "analyze":
        for path in sorted(a.out.glob("*/manifest.json")):
            if a.only and path.parent.name not in a.only.split(","):
                continue
            t0 = time.time()
            m = analyze_pack(path.parent)
            print(f"{path.parent.name}: {m['clipCount']} clips measured, {time.time() - t0:.0f}s", file=sys.stderr)
        index = build_index(a.out)
        print(f"{len(index['packs'])} packs, {len(index['clips'])} clips -> {a.out / 'index.json'}", file=sys.stderr)
    elif a.cmd == "serve":
        serve(REPO, port=a.port)
    elif a.cmd == "find":
        clips = find(load_index(a.packs), _filters(a.filters), a.sort, a.desc, a.limit)
        print(json.dumps(clips, indent=1) if a.json else table(clips))
        print(f"{len(clips)} clips" + (f" (first {a.limit})" if len(clips) == a.limit else ""), file=sys.stderr)
    elif a.cmd == "export":
        index = load_index(a.packs)
        names = [w for w in a.what if "=" not in w]
        filters = _filters([w for w in a.what if "=" in w])
        by_name = {c["sound"]: c for c in index["clips"]}
        missing = [n for n in names if n not in by_name]
        if missing:
            print(f"unknown sound(s): {', '.join(missing)}", file=sys.stderr)
            return 2
        clips = [by_name[n] for n in names] + (find(index, filters) if filters else [])
        clips = list({c["sound"]: c for c in clips}.values())
        absent = [c["sound"] for c in clips if not (a.packs / c["file"]).exists()]
        if absent:
            print(f"{len(absent)} clip(s) are not on disk (build the packs first, see README): {absent[0]} ...", file=sys.stderr)
            return 2
        mb = sum((a.packs / c["file"]).stat().st_size for c in clips) / 1e6
        if a.dry_run:
            print(table(clips))
            print(f"{len(clips)} clips, {mb:.1f} MB -> {a.dest}", file=sys.stderr)
            return 0
        closed = [lic["terms"] for lic in pack_licenses(a.packs, clips) if lic["use"] == "personal"]
        if closed and a.deploy:
            print("--deploy refused. " + " ".join(closed), file=sys.stderr)
            return 2
        export_pack(index, a.packs, clips, a.dest, deploy=a.deploy)
        print(f"{len(clips)} clips, {mb:.1f} MB -> {a.dest}  (pack.json, strudel.json, manifest.json, LICENSE-ASSETS.md)", file=sys.stderr)
        for terms in closed:
            print(f"note: {terms}", file=sys.stderr)
    elif a.cmd == "sources":
        manifest = load_sources()
        rows = find_sources(manifest, _filters(a.filters))
        print(json.dumps(rows, indent=1) if a.json else table(rows, ("id", "artist", "title", "kind", "use", "license", "mb", "status")))
        print(f"{len(rows)} sources, checked {manifest['checked']}; --json shows evidence and notes. Asked for, nothing to fetch: "
              + ", ".join(k for k in manifest["nothing_to_fetch"] if k != "about"), file=sys.stderr)
    elif a.cmd == "fetch":
        rows = [s for s in load_sources()["sources"] if s["id"] == a.id]
        if not rows:
            print(f"unknown source id: {a.id} (see `packer sources`)", file=sys.stderr)
            return 2
        dest = a.dest or REPO / "stems" / a.id
        files = fetch(rows[0], dest, a.only, a.dry_run)
        mapped = [] if a.dry_run or not files else install_maps(a.id, dest)
        if not files:
            print("no files match", file=sys.stderr)
            return 2
        for x in files:
            print(f"{int(x['size']) / 1e6:8.1f} MB  {x['name']}")
        print(f"{len(files)} files, {sum(int(x['size']) for x in files) / 1e6:.0f} MB {'would go to' if a.dry_run else '->'} {dest}", file=sys.stderr)
        if mapped:
            print(f"tempo map added to: {', '.join(mapped)}", file=sys.stderr)
        print(f"{rows[0]['license']} ({rows[0]['use']}): {rows[0]['terms']}", file=sys.stderr)
    elif a.cmd == "tempo":
        if a.write:
            print(f"{write_maps()} .mid files written", file=sys.stderr)
        want = _filters(a.filters)
        rows = [m for m in load_maps() if all(v.lower() in str(m.get(k, "")).lower() for k, v in want.items())]
        print(table(rows, ("source", "song", "bpm", "beats_per_bar", "key", "from", "check", "file")))
        print(f"{len(rows)} maps, {sum(1 for m in rows if m.get('file'))} with a .mid under packer/tempo/", file=sys.stderr)
    return 0


def _filters(pairs: list[str]) -> dict[str, str]:
    bad = [x for x in pairs if "=" not in x]
    if bad:
        raise SystemExit(f"filters look like key=value, not: {' '.join(bad)}")
    return dict(x.split("=", 1) for x in pairs)
