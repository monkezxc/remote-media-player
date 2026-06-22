from fastapi import APIRouter, HTTPException

from app.schemas.queue import Queue, QueueItemIn, QueueItemOut, QueueItemUpdate
from app.schemas.tracks import TrackIn
from app.schemas.user import SearchQuery

router = APIRouter(prefix='/api/queue', tags=['queue'])

queue = Queue()

@router.get('/', response_model = Queue)
async def get_queue():
    return queue

@router.post('/enqueue', response_model = Queue)
async def enqueue_track(track: TrackIn):
    queue.tracks.append(track)
    queue.update_length()

    return queue

@router.get('/current', response_model=TrackIn)
async def get_active_track():
    return queue.tracks[0]

@router.post('/dequeue', response_model = Queue)
async def dequeue_track():
    track = queue.tracks.pop()
    queue.update_length()
    return track