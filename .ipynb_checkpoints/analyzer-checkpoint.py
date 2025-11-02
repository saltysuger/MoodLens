# analyzer.py
from collections import Counter

class Analyzer:
    """
    Analyzes mood data to find emotional trends and keyword frequency.
    """

    def __init__(self, entries):
        self.entries = entries

    def summarize_emotions(self):
        """Count each emotion occurrence."""
        emotions = [e["emotion"] for e in self.entries]
        return Counter(emotions)

    def summarize_locations(self):
        """Count where emotions most frequently occur."""
        locations = [e["location"] for e in self.entries]
        return Counter(locations)

    def generate_report(self):
        """Generate a simple text-based report."""
        emotion_summary = self.summarize_emotions()
        location_summary = self.summarize_locations()

        report = "\n--- Weekly Emotion Summary ---\n"
        for emo, count in emotion_summary.items():
            report += f"{emo.capitalize():<10}: {count}\n"

        report += "\n--- Common Locations ---\n"
        for loc, count in location_summary.items():
            report += f"{loc.capitalize():<10}: {count}\n"

        return report
