import soundfile as sf

from packer.pack import BuildConfig, build_pack, unchanged
from packer.source import find_songs
from tests.conftest import SR


def test_unchanged_skips_until_a_stem_or_the_config_changes(nin_root, tmp_path):
    packs = tmp_path / "packs"
    song = find_songs(nin_root)[0]
    cfg = BuildConfig(voice=False)
    assert unchanged(song, packs, cfg) is None  # never built
    m = build_pack(song, packs, cfg)
    assert unchanged(song, packs, cfg)["clipCount"] == m["clipCount"]  # same stems, same config: kept
    assert unchanged(song, packs, BuildConfig(voice=False, sizes=(2,))) is None  # different config: rebuild
    song.stems[1].role = "drums"  # the keyword map moved a stem: rebuild
    assert unchanged(song, packs, cfg) is None
    song.stems[1].role = "perc"
    song.bpm = 128.0  # a tempo map arrived: every bar line moved
    assert unchanged(song, packs, cfg) is None
    song.bpm = 120.0
    assert unchanged(song, packs, cfg)
    drums = song.stems[0].path
    audio, sr = sf.read(drums, always_2d=True)
    sf.write(drums, audio * 0.5, SR, subtype="PCM_16")  # a stem changed on disk
    assert unchanged(find_songs(nin_root)[0], packs, cfg) is None
