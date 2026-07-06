from fastapi import APIRouter, HTTPException
from app.exceptions.tracks import TrackSearchError
from app.schemas.tracks import TrackIn
from app.schemas.user import SearchQuery

router = APIRouter(prefix="/api/tracks", tags=['tracks'])

tracks = [
    TrackIn(
        title='rah tah tah',
        artist='Tyler, The Creator',
        length_seconds=214,
        spotify_id=1,
        youtube_url=1,
    ),
    TrackIn(
        title="igor's theme",
        artist='Tyler, The Creator',
        length_seconds=207,
        spotify_id=2,
        youtube_url=2,
    ),
    TrackIn(
        title='911',
        artist='Tyler, The Creator',
        length_seconds=255,
        spotify_id=3,
        youtube_url=3,
    ),
]

@router.get('/get')
async def get_all_tracks():
    return tracks

@router.post('/search', response_model=list[TrackIn])
async def search_tracks(data: SearchQuery):
    search_type = data.type
    search_query = data.query

    final_candidates = []

    if search_type == 'title':
        for track in tracks:
            if search_query.lower() in track.title.lower():
                final_candidates.append(track)
    else:
        raise HTTPException(
            status_code=404,
            detail='Semantic search is not implemented yet'
        )

    if len(final_candidates) > 0:
        return final_candidates
    else:
        raise TrackSearchError(query_type=search_type, query=search_query)