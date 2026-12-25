import hashlib
import io
import json
import zipfile

import pytest

from packer.index import build_index
from packer.licensing import LICENSE
from packer.pack import BuildConfig, build_pack
from packer.source import find_songs
from packer.sources import LICENSE_KEYS, fetch, find_sources, license_of, load_sources, source_license
from packer.store import export_pack, find, load_index


def test_manifest_rows_are_whole():
    m = load_sources()
    ids = [s["id"] for s in m["sources"]]
    assert len(ids) == len(set(ids))
    for s in m["sources"]:
        assert s["use"] in m["use"] and s["item"] and s["files"] and s["terms"] and s["evidence"], s["id"]
        assert (s["use"] == "open") == bool(s["license_url"]), s["id"]  # no public licence, no licence link
    assert [s["id"] for s in find_sources(m, {"artist": "nine inch", "use": "open"})] == ["nin-the-slip", "nin-ghosts-i-iv"]
    assert set(license_of(m["sources"][0])) == set(LICENSE_KEYS) == set(LICENSE)


def test_fetch_then_build_carries_the_row_license(nin_root, tmp_path):
    row = next(s for s in load_sources()["sources"] if s["id"] == "nin-year-zero")
    folder = next(nin_root.iterdir())
    blob = io.BytesIO()
    with zipfile.ZipFile(blob, "w") as z:
        for p in folder.rglob("*"):
            if p.is_file():
                z.write(p, p.relative_to(folder))
    name = "Official - Year Zero 03 Survivalism (original full length wav).zip"
    files = [{"name": name, "source": "original", "size": str(len(blob.getvalue())), "sha1": hashlib.sha1(blob.getvalue()).hexdigest()},
             {"name": "Official - Year Zero 03 Survivalism (original Ableton Live).zip", "source": "original", "size": "1", "sha1": ""}]

    def opener(url):
        return io.BytesIO(json.dumps({"files": files}).encode() if "/metadata/" in url else blob.getvalue())

    dest = tmp_path / "stems"
    assert [f["name"] for f in fetch(row, dest, dry_run=True, opener=opener)] == [name] and not dest.exists()
    fetch(row, dest, opener=opener)
    assert source_license(dest)["use"] == "granted" and source_license(nin_root) is None  # the owner cleared the NIN rows
    lic = license_of(next(s for s in load_sources()["sources"] if s["id"] == "how-to-destroy-angels"))
    assert lic["use"] == "personal" and lic["license"] == "NO-PUBLIC-LICENSE"

    files[0]["sha1"] = "0" * 40  # a download that does not match what archive.org published is thrown away
    with pytest.raises(OSError):
        fetch(row, tmp_path / "bad", opener=opener)
    assert not list((tmp_path / "bad").glob("*.zip"))

    song = find_songs(dest)[0]
    assert (song.album, song.title) == ("Year Zero", "Survivalism")
    packs = tmp_path / "packs"
    build_pack(song, packs, BuildConfig(voice=False), lic)
    assert "do not commit" in (packs / song.id / "LICENSE-ASSETS.md").read_text()
    build_index(packs)
    index = load_index(packs)
    clips = find(index, {"kind": "l1"})[:1]
    with pytest.raises(ValueError):
        export_pack(index, packs, clips, tmp_path / "out", deploy=True)
    export_pack(index, packs, clips, tmp_path / "out")
    assert json.loads((tmp_path / "out" / "pack.json").read_text())["license"] == "NO-PUBLIC-LICENSE"
    assert "do not commit" in (tmp_path / "out" / "LICENSE-ASSETS.md").read_text()
