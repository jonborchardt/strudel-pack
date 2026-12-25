import pytest

from packer.midi import TEMPO_DIR, install_maps, load_maps, write_midi
from packer.source import read_midi
from packer.sources import load_sources


def test_write_midi_reads_back(tmp_path):
    p = tmp_path / "x.mid"
    for bpm, bpb in ((122, 4.0), (91.9941, 4.0), (132, 6.0), (70, 3.5)):
        markers = [(1, "intro"), (9, "verse 1"), (140, "a" * 200)]  # a late bar and a long label: both need a real vlq
        p.write_bytes(write_midi(bpm, bpb, markers))
        got_bpm, got_bpb, got_markers = read_midi(p)
        assert got_bpm == pytest.approx(bpm, abs=1e-3) and got_bpb == bpb and got_markers == markers


def test_every_map_is_its_json_row():
    maps = load_maps()
    sources = {s["id"] for s in load_sources()["sources"]}
    files = [m["file"] for m in maps if m["file"]]
    assert len(files) == len(set(files)) == len(list(TEMPO_DIR.rglob("*.mid")))  # no stray .mid, none missing
    for m in maps:
        assert m["source"] in sources and m["from"] in ("release", "measured") and m["quote"], m["song"]
        if not m["file"]:
            assert m["note"], m["song"]  # a song with no map says why
            continue
        bpm, bpb, markers = read_midi(TEMPO_DIR / m["file"])
        assert bpm == pytest.approx(m["bpm"], abs=1e-3) and bpb == m["beats_per_bar"], m["file"]
        assert markers == [tuple(x) for x in m["markers"]], m["file"]


def test_install_maps_fills_only_folders_without_one(tmp_path):
    bare = tmp_path / "Official - Year Zero 05 Vessel (original full length wav)"
    has = tmp_path / "Official - Year Zero 09 The Warning (original full length wav)"
    (bare / "Vessel").mkdir(parents=True)
    has.mkdir()
    (has / "own.mid").write_bytes(write_midi(100))
    assert install_maps("nin-year-zero", tmp_path) == [bare.name]
    assert read_midi(bare / "vessel.mid")[0] == pytest.approx(91.9941, abs=1e-3)
    assert [p.name for p in has.glob("*.mid")] == ["own.mid"]
