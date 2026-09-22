import numpy as np
import pytest
import soundfile as sf

from tests.test_source import _midi

SR, BAR = 8000, 2.0  # 120 bpm 4/4 at 8 kHz


@pytest.fixture
def nin_root(tmp_path):
    """A one-song source tree shaped like the NIN download: bars 3..6 of an 8-bar stereo tone, plus a MIDI file."""
    root = tmp_path / "nin"
    d = root / "Official - The Slip 04 Discipline (original full-length wav)" / "Discipline Multi-Tracks"
    (d / "Audio Files").mkdir(parents=True)
    audio = np.zeros((int(SR * BAR * 8), 2), np.float32)
    t = np.arange(int(SR * BAR * 4)) / SR
    audio[int(SR * BAR * 2):int(SR * BAR * 6), 0] = 0.3 * np.sin(2 * np.pi * 220 * t)
    audio[:, 1] = audio[:, 0] * 0.5
    sf.write(d / "Audio Files" / "Discipline Drums.wav", audio, SR, subtype="PCM_16")
    sf.write(d / "Audio Files" / "Discipline Perc.wav", audio, SR, subtype="PCM_16")
    (d / "Discipline Markers and Tempo.mid").write_bytes(_midi(bpm=120, markers=[(1, "intro"), (5, "ch1")]))
    return root
