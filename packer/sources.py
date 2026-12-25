"""The source manifest: where stems can be fetched from and on what terms (sources.json), and the fetch itself.

The manifest holds no audio. `fetch` downloads one row's files from archive.org, checks each against the sha1 archive.org
publishes, unpacks the zips, and leaves SOURCE.json beside them so `build` stamps the packs with that row's licence.
"""
from __future__ import annotations

import hashlib
import json
import sys
import zipfile
from pathlib import Path
from typing import Any, Callable
from urllib.parse import quote
from urllib.request import Request, urlopen

MANIFEST = Path(__file__).with_name("sources.json")
SOURCE_FILE = "SOURCE.json"
LICENSE_KEYS = ("license", "license_url", "attribution", "source_url", "use", "terms")


def load_sources() -> dict[str, Any]:
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def find_sources(manifest: dict[str, Any], filters: dict[str, str]) -> list[dict[str, Any]]:
    """Rows where every filter is a case-insensitive substring of that field."""
    return [s for s in manifest["sources"] if all(v.lower() in str(s.get(k, "")).lower() for k, v in filters.items())]


def license_of(row: dict[str, Any]) -> dict[str, str]:
    """A manifest row as the licence dict the packs carry (the shape of licensing.LICENSE)."""
    return {**{k: row.get(k, "") for k in LICENSE_KEYS}, "source_url": f"https://archive.org/details/{row['item']}"}


def source_license(source_dir: Path) -> dict[str, str] | None:
    """The licence a fetched folder carries, or None for a folder fetch did not make."""
    path = source_dir / SOURCE_FILE
    return license_of(json.loads(path.read_text(encoding="utf-8"))) if path.exists() else None


def _open(url: str):
    return urlopen(Request(url, headers={"User-Agent": "strudel-pack-fetch"}), timeout=120)


def fetch(row: dict[str, Any], dest: Path, only: str | None = None, dry_run: bool = False,
          opener: Callable[[str], Any] = _open) -> list[dict[str, Any]]:
    """Download the row's files into `dest`. Returns the remote file records chosen (name, size, sha1)."""
    with opener(f"https://archive.org/metadata/{row['item']}") as r:
        remote = json.load(r).get("files", [])
    wanted = [w.lower() for w in row["files"]]
    files = [f for f in remote if f.get("source") == "original" and any(w in f["name"].lower() for w in wanted)
             and (not only or only.lower() in f["name"].lower())]
    if dry_run or not files:
        return files
    dest.mkdir(parents=True, exist_ok=True)
    for f in files:
        out = dest / Path(f["name"]).name  # an item's file may sit in a folder; a name never leaves dest
        if not (out.exists() and out.stat().st_size == int(f["size"])):
            print(f"  {f['name']} ({int(f['size']) / 1e6:.0f} MB)", file=sys.stderr, flush=True)
            sha, part = hashlib.sha1(), out.with_name(out.name + ".part")
            with opener(f"https://archive.org/download/{row['item']}/{quote(f['name'])}") as r, part.open("wb") as w:
                while chunk := r.read(1 << 20):
                    sha.update(chunk)
                    w.write(chunk)
            if f.get("sha1") and sha.hexdigest() != f["sha1"]:
                part.unlink()
                raise OSError(f"{f['name']}: sha1 does not match archive.org's, download discarded")
            part.replace(out)
        if out.suffix.lower() == ".zip" and not (dest / out.stem).exists():
            with zipfile.ZipFile(out) as z:
                z.extractall(dest / out.stem)  # one folder per zip: the song folder `build` looks for
    (dest / SOURCE_FILE).write_text(json.dumps(row, indent=1) + "\n", encoding="utf-8", newline="\n")
    return files
