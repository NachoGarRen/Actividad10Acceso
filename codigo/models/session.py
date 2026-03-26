from datetime import datetime

class Session:
    def __init__(self, start_time):
        self.start_time = start_time
        self.end_time = None
        self.duration = 0

    def to_dict(self):
        return {
            "start_time": self.start_time,
            "end_time": self.end_time,
            "duration_seconds": self.duration
        }