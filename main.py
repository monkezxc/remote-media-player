from fastapi import FastAPI
from app.routes.tracks import router as tracks_router
from app.routes.queue import router as queue_router

app = FastAPI()

app.include_router(tracks_router)
app.include_router(queue_router)
