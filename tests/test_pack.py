import json
from dataclasses import replace

import soundfile as sf

from packer.index import build_index
from packer.pack import BuildConfig, build_pack
from packer.source import find_songs
from packer.store import export_pack, find
from tests.conftest import BAR, SR


def test_build_pack(nin_root, tmp_path):
    song = find_songs(nin_root)[0]
    m = build_pack(song, tmp_path / "packs", BuildConfig(voice=False))
    pack = tmp_path / "packs" / "discipline"
    drums = next(s for s in m["stems"] if s["name"] == "drums")
    assert {c["kind"] for c in drums["clips"]} == {"l1", "l2"}  # bars 3-6 active: no 4-bar window is 75% active
    assert [c["startBar"] for c in drums["clips"] if c["kind"] == "l2"] == [3, 5]
    l1 = [c for c in drums["clips"] if c["kind"] == "l1"]
    assert [c["startBar"] for c in l1] == [3, 4, 5, 6]
    assert l1[0]["section"] == "intro" and l1[2]["section"] == "ch1"
    wav, wsr = sf.read(pack / l1[0]["file"], always_2d=True)
    assert wsr == SR and wav.shape == (int(SR * BAR), 2)
    perc = next(s for s in m["stems"] if s["name"] == "perc")
    hits = [c for c in perc["clips"] if c["kind"] == "hit"]
    assert len(hits) == 1 and hits[0]["startBar"] == 3 and 3.9 < hits[0]["bars"] < 4.2
    smap = json.loads((pack / "strudel.json").read_text())
    assert smap["discipline_drums"][0] == l1[0]["file"] and smap["discipline_drums_l1"] == [c["file"] for c in l1]
    assert smap[l1[0]["sound"]] == l1[0]["file"] and l1[0]["sound"] == "discipline_drums_l1_001"
    pj = json.loads((pack / "pack.json").read_text())
    assert pj["license"] == "CC-BY-NC-SA-3.0" and pj["samples"][l1[0]["sound"]] == {"sound": "drums:0", "bars": 1}
    assert "CC-BY-NC-SA-3.0" in (pack / "LICENSE-ASSETS.md").read_text()
    assert m["clipCount"] == len(drums["clips"]) + len(perc["clips"]) and m["bytes"] > 0


def test_license_album_is_the_songs(nin_root, tmp_path):
    packs = tmp_path / "packs"
    song = replace(find_songs(nin_root)[0], album="Ghosts I-IV")
    assert build_pack(song, packs, BuildConfig(voice=False))["license"]["album"] == "Ghosts I-IV"
    index = build_index(packs)
    exported = export_pack(index, packs, find(index, {"kind": "l1"})[:1], tmp_path / "out")
    assert exported["license"]["album"] == "Ghosts I-IV"
