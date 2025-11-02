# ...existing code...
"""
analyzer.py - Lightweight analysis helpers for MoodLens

Provides Analyzer class:
- Analyzer(entries) : constructor with raw entry list
- filter_recent(days) -> list of entries within window
- summarize_emotions(entries) -> dict emotion -> count
- generate_report(days) -> short text summary
No imports of main or storage_manager here (avoid circular imports).
"""
from datetime import datetime, timedelta
from collections import Counter, defaultdict
from typing import List, Dict


class Analyzer:
    def __init__(self, entries: List[Dict]):
        # expect entries as list of dicts with keys: timestamp/date, emotion, note, location
        self.entries = entries or []

    def _parse_date(self, raw: str):
        if not raw or not isinstance(raw, str):
            return None
        try:
            if "T" in raw:
                return datetime.fromisoformat(raw).date()
            return datetime.strptime(raw[:10], "%Y-%m-%d").date()
        except Exception:
            return None

    def filter_recent(self, days: int = 7) -> List[Dict]:
        if days <= 0:
            days = 7
        cutoff = datetime.now().date() - timedelta(days=days - 1)
        out = []
        for e in self.entries:
            raw = e.get("timestamp") or e.get("date") or ""
            d = self._parse_date(raw)
            if d and d >= cutoff:
                out.append(e)
        return out

    def summarize_emotions(self, entries: List[Dict]) -> Dict[str, int]:
        ctr = Counter()
        for e in entries or []:
            emo = (e.get("emotion") or "").strip().lower() or "(unknown)"
            ctr[emo] += 1
        return dict(ctr)

    def generate_report(self, days: int = 7) -> str:
        recent = self.filter_recent(days)
        counts = self.summarize_emotions(recent)
        total = sum(counts.values())
        lines = [f"MoodLens report — last {days} days", f"Total entries: {total}"]
        if not counts:
            lines.append("No entries in the selected window.")
            return "\n".join(lines)
        # top emotions
        sorted_em = sorted(counts.items(), key=lambda x: x[1], reverse=True)
        lines.append("Top emotions:")
        for emo, c in sorted_em[:10]:
            pct = (c / total * 100) if total else 0
            lines.append(f" - {emo.capitalize():<12}: {c} ({pct:.0f}%)")
        return "\n".join(lines)
# ...existing code...