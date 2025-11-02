# ...existing code...
"""
storage_manager.py - simple JSON-backed storage for MoodLens

Implements StorageManager with:
- load_entries() -> List[Dict]
- save_entries(entries: List[Dict]) -> None
Creates data directory and file if missing.
"""
import os
import json
from typing import List, Dict


class StorageManager:
    """Lightweight JSON file storage for mood entries."""

    def __init__(self, data_dir: str = "data", filename: str = "moods.json") -> None:
        self.data_dir = os.path.abspath(data_dir)
        os.makedirs(self.data_dir, exist_ok=True)
        self.path = os.path.join(self.data_dir, filename)
        # ensure file exists
        if not os.path.exists(self.path):
            self._write([])

    def _write(self, entries: List[Dict]) -> None:
        tmp = self.path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(entries or [], f, ensure_ascii=False, indent=2)
        os.replace(tmp, self.path)

    def load_entries(self) -> List[Dict]:
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                data = json.load(f)
            return data if isinstance(data, list) else []
        except Exception:
            return []

    def save_entries(self, entries: List[Dict]) -> None:
        if entries is None:
            entries = []
        self._write(entries)

    def append_entry(self, entry: Dict) -> None:
        entries = self.load_entries()
        entries.append(entry)
        self.save_entries(entries)


if __name__ == "__main__":
    sm = StorageManager()
    sm.append_entry({"timestamp": None, "emotion": "test", "note": "smoke", "location": "home"})
    print("Wrote test entry. Total entries:", len(sm.load_entries()))
# ...existing code...