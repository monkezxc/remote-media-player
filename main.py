from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.routes.tracks import router as tracks_router
from app.routes.queue import router as queue_router
from app.exceptions.tracks import TrackSearchError, TrackNotFoundError
from app.exceptions.queue import TrackNotInQueueError, QueueEmptyError
from app.middleware.timer import timing_middleware
from fastapi.middleware.cors import CORSMiddleware
import logging

logger = logging.getLogger('__name__')

app = FastAPI()

app.middleware("http")(timing_middleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
    )

app.include_router(tracks_router)
app.include_router(queue_router)

@app.exception_handler(TrackSearchError)
async def track_search_error_handler(request: Request, exc: TrackSearchError):
    return JSONResponse(
        status_code=404,
        content={"detail": f'No tracks were found for {exc.query_type.lower()} search: {exc.query}'}
    )

@app.exception_handler(TrackNotFoundError)
async def track_not_found_error_handler(request: Request, exc: TrackNotFoundError):
    return JSONResponse(
        status_code=404,
        content={"detail": f'Track {exc.track_id} was not found'}
    )

@app.exception_handler(QueueEmptyError)
async def queue_empty_error_handler(request: Request, exc: QueueEmptyError):
    return JSONResponse(
        status_code=404,
        content={'detail': f'Queue is empty'}
    )

@app.exception_handler(TrackNotInQueueError)
async def track_not_in_queue_error_handler(request: Request, exc: TrackNotInQueueError):
    return JSONResponse(
        status_code=404,
        content={"detail": f'Track {exc.track_id} was not found in queue'}
    )