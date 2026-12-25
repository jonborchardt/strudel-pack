from pathlib import Path

from packer.source import Song, find_songs, read_midi, role_of, section_at, slug, song_title, stem_names


def _vlq(n):
    out = [n & 0x7F]
    n >>= 7
    while n:
        out.append(0x80 | (n & 0x7F))
        n >>= 7
    return bytes(reversed(out))


def _midi(tpb=480, bpm=120, markers=()):
    ev = b"\x00\xff\x51\x03" + int(60e6 / bpm).to_bytes(3, "big") + b"\x00\xff\x58\x04\x04\x02\x18\x08"
    tick = 0
    for bar, name in markers:
        t = (bar - 1) * tpb * 4
        ev += _vlq(t - tick) + b"\xff\x06" + bytes([len(name)]) + name.encode()
        tick = t
    ev += b"\x00\xff\x2f\x00"
    return (b"MThd" + (6).to_bytes(4, "big") + b"\x00\x00\x00\x01" + tpb.to_bytes(2, "big")
            + b"MTrk" + len(ev).to_bytes(4, "big") + ev)


def test_read_midi_six_eight(tmp_path):
    p = tmp_path / "x.mid"
    raw = _midi(bpm=132, markers=[(1, "start")]).replace(bytes.fromhex("ff58040402"), bytes.fromhex("ff58040603"))
    p.write_bytes(raw)
    bpm, bpb, markers = read_midi(p)
    assert bpm == 132 and bpb == 3.0 and markers == [(1, "start")]


def test_read_midi(tmp_path):
    p = tmp_path / "x.mid"
    p.write_bytes(_midi(bpm=122, markers=[(1, "intro"), (9, "v1"), (25, "ch1")]))
    bpm, bpb, markers = read_midi(p)
    assert round(bpm) == 122 and bpb == 4 and markers == [(1, "intro"), (9, "v1"), (25, "ch1")]


def test_roles():
    assert role_of("Lead Voc") == "vocal" and role_of("BV") == "vocal" and role_of("LV") == "vocal"
    assert role_of("Drums") == "drums" and role_of("Tamb") == "perc" and role_of("Vostok Bass") == "bass"
    assert role_of("Gtr Riff") == "guitar" and role_of("Piano") == "keys" and role_of("Drone") == "drone"
    assert role_of("Xpander") == "synth" and role_of("Breakdown") == "other" and role_of("Lo Tone") == "synth"
    assert role_of("weirdGtr") == "guitar"
    # Ghosts I-IV names
    assert role_of("Mox Kick") == "drums" and role_of("Beat FX") == "drums" and role_of("Konga") == "perc"
    assert role_of("Banjo B Hi") == "guitar" and role_of("Mando Chops") == "guitar" and role_of("Vibes Dly") == "keys"
    assert role_of("Violin Rhythms") == "strings" and role_of("French Horns") == "winds" and role_of("Scary Atmos") == "drone"
    assert role_of("Buchla Sub") == "bass" and role_of("Modular Solo") == "synth" and role_of("Oct Voice") == "vocal"
    assert role_of("Saarang Plucks") == "drone" and role_of("Elephant") == "other"
    assert role_of("Discipline Lead") == "vocal" and role_of("M Tron 6") == "keys" and role_of("Space Echo Hi") == "synth"


def test_stem_names_strip_shared_prefix():
    assert stem_names(["LITS Flute", "LITS Piano", "LITS Voc", "Lights Amb"]) == ["flute", "piano", "voc", "lights-amb"]
    assert stem_names(["Corona Radiata Drone", "Corona Radiata Gtr"]) == ["drone", "gtr"]
    assert stem_names(["Drone 37", "Ali Beeps 37", "Saarang Plucks", "Elephant 37"]) == ["drone", "ali-beeps", "saarang-plucks", "elephant"]


def test_song_title_and_collisions(tmp_path):
    assert song_title("Official - Ghosts I-IV 03 Ghosts I (original full length wav)") == ("Ghosts I-IV", "03", "Ghosts I")
    assert song_title("Official - The Slip 04 Discipline (original full-length wav)") == ("The Slip", "04", "Discipline")
    assert song_title("loose folder") == ("", "", "loose folder")
    for name in ("Official - Ghosts I-IV 01 Ghosts I (x)", "Official - Ghosts I-IV 02 Ghosts I (x)", "Official - The Slip 04 Discipline (x)"):
        (tmp_path / name).mkdir()
        (tmp_path / name / "a.wav").write_bytes(b"")
    songs = find_songs(tmp_path)
    assert [(s.id, s.title, s.album) for s in songs] == [
        ("1-ghosts-i", "1 Ghosts I", "Ghosts I-IV"), ("2-ghosts-i", "2 Ghosts I", "Ghosts I-IV"), ("discipline", "Discipline", "The Slip")]
    assert slug("999,999 Bass") == "999-999-bass"


def test_section_at():
    song = Song(id="x", title="x", dir=Path("."), bpm=120, beats_per_bar=4, markers=[(1, "intro"), (9, "v1")], stems=[])
    assert section_at(song, 1) == "intro" and section_at(song, 8) == "intro"
    assert section_at(song, 9) == "v1" and section_at(song, 40) == "v1"


def test_flac_and_mp3_stems_build(tmp_path):
    import numpy as np
    import soundfile as sf

    from packer.pack import BuildConfig, build_pack

    sr = 44100
    tone = (0.3 * np.sin(2 * np.pi * 220 * np.arange(sr * 4) / sr)).astype(np.float32)  # two bars at 120
    song = tmp_path / "Official - The Hand That Feeds - (converted - full length from garageband)"
    (song / "original short samples").mkdir(parents=True)
    sf.write(song / "THTF 12 Bass.flac", tone, sr, subtype="PCM_24")
    sf.write(song / "THTF 14 Drum Comp.flac", tone, sr, subtype="PCM_24")
    sf.write(song / "original short samples" / "THTF coco loop 1.flac", tone[:sr], sr)  # an extra, not a stem
    sf.write(tmp_path / "Beastie_Boys_-_01_-_Now_Get_Busy.mp3", tone, sr)  # a loose file is a one-stem song
    (tmp_path / "SOURCE.json").write_text("{}")
    songs = find_songs(tmp_path, "Some Release")
    assert [(s.id, s.album, [x.name for x in s.stems]) for s in songs] == [
        ("beastie-boys-01-now-get-busy", "Some Release", ["beastie-boys-01-now-get-busy"]),
        ("the-hand-that-feeds", "Some Release", ["12-bass", "14-drum-comp"])]
    for s in songs:
        m = build_pack(s, tmp_path / "packs", BuildConfig(voice=False))
        assert m["clipCount"] and all(c["file"].endswith(".wav") for st in m["stems"] for c in st["clips"])
    clip = next((tmp_path / "packs" / "beastie-boys-01-now-get-busy").rglob("*.wav"))
    assert sf.info(clip).subtype == "PCM_16" and sf.info(next((tmp_path / "packs" / "the-hand-that-feeds").rglob("*.wav"))).subtype == "PCM_24"