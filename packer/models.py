from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Region:
    start_frame: int
    end_frame: int

    def duration_seconds(self, sample_rate: int) -> float:
        return (self.end_frame - self.start_frame) / sample_rate
