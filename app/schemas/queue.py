from pydantic import BaseModel, Field
from typing import Optional

from app.schemas.tracks import TrackIn


class Queue(BaseModel):
    tracks: list[TrackIn] = Field(default_factory=list)
    length: int = 0

    def update_length(self):
        self.length = len(self.tracks)


class QueueItemOut(BaseModel):
    id: int
    track: TrackIn
    position: int
    reason: Optional[str]


class QueueItemIn(BaseModel):
    track: TrackIn


class QueueItemUpdate(BaseModel):
    old_position: Optional[int]
    new_position: Optional[int]
