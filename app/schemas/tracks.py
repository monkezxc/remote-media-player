from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional

class TrackStatus(str, Enum):
    paused = 'paused'
    playing = 'playing'
    queued = 'queued'
    repeat = 'repeat'

class TrackIn(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    artist: str = Field(min_length=1, max_length=100)
    length_seconds: int
    spotify_id: int
    youtube_url: int

class TrackDelete(BaseModel):
    id: int
    reason: Optional[str]