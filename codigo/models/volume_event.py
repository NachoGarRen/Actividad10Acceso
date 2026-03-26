from datetime import datetime

class VolumeEvent:
    def __init__(self, volume_level, distance):
        self.timestamp = datetime.now()
        self.volume_level = volume_level
        self.distance = distance

    def to_dict(self):
        return {
            "timestamp": self.timestamp,
            "volume_level": self.volume_level,
            "distance_px": self.distance
        }