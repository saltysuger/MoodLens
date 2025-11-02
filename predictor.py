# ...existing code...
"""
predictor.py - Simple trend predictor for MoodLens

Provides:
- daily_sentiment_counts(entries, days=14): returns per-day counts for each sentiment.
- predict_trends(entries, days=14): fits a least-squares line to each sentiment series
  and returns slope, next-day estimate and a simple trend label.

No external dependencies required.
"""
from datetime import datetime, timedelta
from collections import defaultdict
from typing import List, Dict, Tuple, Optional

# Defensive import: give a clear error if utils.classify_sentiment is missing.
try:
    from utils import classify_sentiment
except Exception as e:
    raise ImportError(f"predictor.py: failed to import classify_sentiment from utils.py: {e}")


def _parse_date_to_iso(raw: str) -> Optional[str]:
    """Parse an ISO or YYYY-MM-DD-like string to YYYY-MM-DD or return None."""
    if not raw or not isinstance(raw, str):
        return None
    try:
        if "T" in raw:
            return datetime.fromisoformat(raw).date().isoformat()
        return datetime.strptime(raw[:10], "%Y-%m-%d").date().isoformat()
    except Exception:
        return None


def daily_sentiment_counts(entries: List[Dict], days: int = 14) -> Dict[str, List[Tuple[str, int]]]:
    """
    Build time-ordered list of (date_iso, count) for each sentiment over the last `days`.
    Returns dict: { "positive": [(date,count), ...], "negative": [...], "neutral": [...] }.
    Invalid/missing dates are ignored.
    """
    if days <= 0:
        days = 14
    today = datetime.now().date()
    window = [(today - timedelta(days=i)).isoformat() for i in range(days - 1, -1, -1)]
    counts_by_date = {d: defaultdict(int) for d in window}

    for e in entries or []:
        raw = e.get("timestamp") or e.get("date") or ""
        date_iso = _parse_date_to_iso(raw)
        if not date_iso or date_iso not in counts_by_date:
            continue
        sent = classify_sentiment(e.get("emotion", ""))
        counts_by_date[date_iso][sent] += 1

    out: Dict[str, List[Tuple[str, int]]] = {}
    for sentiment in ("positive", "negative", "neutral"):
        out[sentiment] = [(d, counts_by_date[d][sentiment]) for d in window]
    return out


def _fit_line(xs: List[float], ys: List[float]) -> Tuple[float, float]:
    """
    Ordinary least-squares slope/intercept for ys ~ slope * xs + intercept.
    Returns (slope, intercept). If series empty or constant, returns (0.0, mean_y).
    """
    n = len(xs)
    if n == 0:
        return 0.0, 0.0
    mean_x = sum(xs) / n
    mean_y = sum(ys) / n
    num = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    den = sum((x - mean_x) ** 2 for x in xs)
    if den == 0:
        return 0.0, mean_y
    slope = num / den
    intercept = mean_y - slope * mean_x
    return slope, intercept


def predict_trends(entries: List[Dict], days: int = 14) -> Dict[str, Dict]:
    """
    For each sentiment, fit a line across the last `days` daily counts and return:
      { sentiment: { "slope": float, "next": float, "trend": str, "history": [...] } }
    Trend labels: "increasing", "decreasing", "flat".
    """
    daily = daily_sentiment_counts(entries, days=days)
    n = max(1, days)
    xs = list(range(n))
    results: Dict[str, Dict] = {}

    for sentiment, series in daily.items():
        ys = [c for (_, c) in series]
        slope, intercept = _fit_line(xs, ys)
        next_pred = max(0.0, slope * n + intercept)
        if abs(slope) < 1e-6:
            trend = "flat"
        elif slope > 0:
            trend = "increasing"
        else:
            trend = "decreasing"
        results[sentiment] = {
            "slope": round(slope, 6),
            "next": round(next_pred, 2),
            "trend": trend,
            "history": series
        }
    return results
# ...existing code...