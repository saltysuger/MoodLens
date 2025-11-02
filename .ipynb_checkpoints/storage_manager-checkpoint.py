# storage_manager.py
import json
import os

class StorageManager:
    """
    Handles saving and loading mood entries from a JSON file.
    """

    def __init__(self, filepath="data/moods.json"):
        self.filepath = filepath
        os.makedirs(os.path.dirname(filepath), exist_ok=True)

    def load_entries(self):
        """Load mood entries from file. Return empty list if not found."""
        if not os.path.exists(self.filepath):
            return []
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            print("⚠️ Warning: Data file corrupted. Starting fresh.")
            return []

    def save_entries(self, entries):
        """Save all entries (list of dicts) into the JSON file."""
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(entries, f, ensure_ascii=False, indent=4)
