class QueueEmptyError(Exception):
    pass

class TrackNotInQueueError(Exception):
    def __init__(self, track_id: int):
        self.track_id = track_id