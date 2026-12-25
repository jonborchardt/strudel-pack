from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Region:
    start_frame: int
    end_frame: int


def active_windows_to_regions(
    active: np.ndarray,
    frames: int,
    hop_frames: int,
    window_frames: int,
) -> list[Region]:
    regions: list[Region] = []
    start_index: int | None = None
    for index, is_active in enumerate(active.tolist() + [False]):
        if is_active and start_index is None:
            start_index = index
        elif not is_active and start_index is not None:
            end_index = index - 1
            start_frame = start_index * hop_frames
            end_frame = min(frames, end_index * hop_frames + window_frames)
            regions.append(Region(start_frame, end_frame))
            start_index = None
    return regions


def merge_regions(regions: list[Region], max_gap_frames: int) -> list[Region]:
    if not regions:
        return []
    merged = [regions[0]]
    for region in regions[1:]:
        previous = merged[-1]
        if region.start_frame - previous.end_frame <= max_gap_frames:
            merged[-1] = Region(previous.start_frame, max(previous.end_frame, region.end_frame))
        else:
            merged.append(region)
    return merged


def partition_short_regions(
    regions: list[Region], minimum_frames: int
) -> tuple[list[Region], list[Region]]:
    kept, discarded = [], []
    for region in regions:
        (kept if region.end_frame - region.start_frame >= minimum_frames else discarded).append(region)
    return kept, discarded


def pad_region(region: Region, frames: int, pre_roll_frames: int, post_roll_frames: int) -> Region:
    return Region(
        max(0, region.start_frame - pre_roll_frames),
        min(frames, region.end_frame + post_roll_frames),
    )

