class TrackSearchError(Exception):
    def __init__(self, query_type: str, query: str):
        self.query_type = query_type
        self.query = query

class TrackNotFoundError(Exception):
    def __init__(self, track_id: int):
        self.track_id = track_id
