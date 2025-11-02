# mood.py
from datetime import datetime

class Mood:
    """
    Represents a single mood entry with date, emotion, note, and location.
    """

    def __init__(self, emotion: str, note: str, location: str):
        self.date = datetime.now().strftime("%Y-%m-%d")
        self.emotion = emotion.lower()
        self.note = note
        self.location = location.lower()

    def to_dict(self):
        """Convert the mood entry into a dictionary for saving."""
        return {
            "date": self.date,
            "emotion": self.emotion,
            "note": self.note,
            "location": self.location
        }

    def __str__(self):
        return f"[{self.date}] Emotion: {self.emotion}, Location: {self.location}, Note: {self.note}"
