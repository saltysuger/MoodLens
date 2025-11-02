# ...existing code...
# mood.py
from datetime import datetime

class Mood:
    """
    Represents a single mood entry with date, emotion, note, location, and timestamp.
    """

    def __init__(self, emotion: str, note: str, location: str):
        now = datetime.now()
        # keep existing 'date' field (YYYY-MM-DD) for compatibility with tests
        self.date = now.strftime("%Y-%m-%d")
        # add an ISO timestamp for more precise filtering/display
        self.timestamp = now.isoformat(timespec='seconds')
        self.emotion = emotion.lower().strip()
        self.note = note.strip()
        self.location = location.lower().strip()

    def to_dict(self):
        """Convert the mood entry into a dictionary for saving."""
        return {
            "date": self.date,
            "timestamp": self.timestamp,
            "emotion": self.emotion,
            "note": self.note,
            "location": self.location
        }

    def __str__(self):
        return f"[{self.timestamp}] Emotion: {self.emotion}, Location: {self.location}, Note: {self.note}"
# ...existing code...