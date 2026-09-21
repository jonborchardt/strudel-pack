import numpy as np

from packer.models import Region
from packer.segmentation import active_windows_to_regions, merge_regions, pad_region, partition_short_regions


def test_activity_merge_filter_and_padding():
    active = np.array([False, True, True, False, True, False, False, True])
    raw = active_windows_to_regions(active, frames=100, hop_frames=10, window_frames=10)
    assert raw == [Region(10, 30), Region(40, 50), Region(70, 80)]
    merged = merge_regions(raw, max_gap_frames=10)
    assert merged == [Region(10, 50), Region(70, 80)]
    kept, discarded = partition_short_regions(merged, minimum_frames=20)
    assert kept == [Region(10, 50)]
    assert discarded == [Region(70, 80)]
    assert pad_region(kept[0], frames=100, pre_roll_frames=20, post_roll_frames=60) == Region(0, 100)

