import numpy as np

from packer.loops import Loop, bar_loops, bar_seconds


def test_bar_loops_pick_active_windows():
    bpm, bpb = 120, 4  # 2 s per bar
    times = np.arange(0, 16, 0.1, dtype=np.float32)
    rms = np.full(times.shape, -80.0, dtype=np.float32)
    rms[(times >= 2) & (times < 10)] = -20  # bars 2..5 active
    loops = bar_loops(times, rms, -55, bpm, bpb, 16.0, sizes=(1, 2, 4))
    assert bar_seconds(bpm, bpb) == 2.0
    assert [(l.start_bar, l.bars) for l in loops if l.bars == 1] == [(2, 1), (3, 1), (4, 1), (5, 1)]
    assert [(l.start_bar, l.bars) for l in loops if l.bars == 2] == [(3, 2)]
    assert [(l.start_bar, l.bars) for l in loops if l.bars == 4] == [(1, 4)]  # bars 1-4 are exactly 75% active
    assert loops[0] == Loop(2, 1, 2.0, 4.0)
