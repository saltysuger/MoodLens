# ...existing code...
"""
viz.py - Generate PNG visualization for MoodLens (bar + sentiment trend lines).

Requires: matplotlib (optional). If not installed, generate_visual_report raises RuntimeError.
On macOS the generated PNG will be opened with `open`.
"""
import os
import subprocess
from datetime import datetime
from typing import List, Dict

try:
    import matplotlib.pyplot as plt
except Exception:
    plt = None

from analyzer import Analyzer
from predictor import daily_sentiment_counts

OUT_DIR = os.path.join(os.path.dirname(__file__), "reports")
os.makedirs(OUT_DIR, exist_ok=True)


def _ensure_matplotlib():
    if plt is None:
        raise RuntimeError("matplotlib not available. Install with: pip install matplotlib")


def generate_visual_report(entries: List[Dict], days: int = 14) -> str:
    """
    Generate PNG visual report (emotion counts bar + sentiment trend lines).
    Returns path to saved image. Raises RuntimeError if matplotlib missing.
    """
    _ensure_matplotlib()

    analyzer = Analyzer(entries)
    recent = analyzer.filter_recent(days)
    emo_counts = analyzer.summarize_emotions(recent)
    daily = daily_sentiment_counts(entries, days=days)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_path = os.path.join(OUT_DIR, f"mood_report_{timestamp}.png")

    fig, axes = plt.subplots(2, 1, figsize=(10, 8), constrained_layout=True)

    # Bar chart: emotion counts
    if emo_counts:
        labels = [k.capitalize() for k in emo_counts.keys()]
        values = [v for v in emo_counts.values()]
    else:
        labels = ["(none)"]
        values = [0]
    axes[0].bar(labels, values, color="#4c72b0")
    axes[0].set_title(f"Emotion Counts (last {days} days)")
    axes[0].set_ylabel("Count")
    axes[0].tick_params(axis='x', rotation=45)

    # Line chart: sentiment trends over time
    dates = [d for d, _ in daily.get("positive", [])]
    if not dates:
        dates = [datetime.now().date().isoformat()]
        x_labels = [dates[0][5:]]
    else:
        x_labels = [d[5:] for d in dates]  # show MM-DD

    for sentiment, series in daily.items():
        ys = [c for (_, c) in series]
        axes[1].plot(x_labels, ys, marker='o', label=sentiment.capitalize())
    axes[1].set_title("Sentiment Trend (last {} days)".format(days))
    axes[1].set_ylabel("Count")
    axes[1].legend()
    axes[1].tick_params(axis='x', rotation=45)

    fig.suptitle(f"MoodLens Report — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", fontsize=14)
    fig.savefig(out_path, dpi=150)
    plt.close(fig)

    # try to open on macOS
    try:
        subprocess.run(["open", out_path], check=False)
    except Exception:
        pass

    return out_path
# ...existing code...