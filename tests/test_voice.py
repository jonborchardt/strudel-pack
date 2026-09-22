import numpy as np

from packer.voice import to_mono16k


def test_to_mono16k():
    sr = 44100
    stereo = np.stack([np.ones(sr), np.zeros(sr)], axis=1).astype(np.float32)
    mono = to_mono16k(stereo, sr)
    assert mono.shape == (16000,) and mono.dtype == np.float32
    assert abs(float(mono.mean()) - 0.5) < 1e-3


def test_split_phrases_cuts_on_word_gaps():
    from packer.voice import split_phrases
    words = [{"start": 1.0, "end": 1.4, "word": "a"}, {"start": 1.5, "end": 1.9, "word": "b"},
             {"start": 4.0, "end": 4.3, "word": "c"}]
    seg = {"start": 1.0, "end": 4.3, "text": "a b c", "words": words}
    phrases = split_phrases([seg], max_gap=0.5, pad=0.1)
    assert [(p["start"], p["end"], p["text"]) for p in phrases] == [(0.9, 2.0, "a b"), (3.9, 4.4, "c")]
