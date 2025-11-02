# ...existing code...
from analyzer import Analyzer
from datetime import datetime, timedelta

def test_summaries():
    today = datetime.now().strftime("%Y-%m-%d")
    three_days = (datetime.now() - timedelta(days=3)).strftime("%Y-%m-%d")
    ten_days = (datetime.now() - timedelta(days=10)).strftime("%Y-%m-%d")

    entries = [
        {"date": today, "emotion": "happy", "note": "good", "location": "home"},
        {"date": today, "emotion": "sad", "note": "bad", "location": "work"},
        {"date": three_days, "emotion": "anxious", "note": "nervous", "location": "home"},
        {"date": ten_days, "emotion": "happy", "note": "old", "location": "cafe"},
    ]

    analyzer = Analyzer(entries)

    # overall counts
    emo_counts = analyzer.summarize_emotions()
    assert emo_counts["happy"] == 2
    assert emo_counts["sad"] == 1

    loc_counts = analyzer.summarize_locations()
    assert loc_counts["home"] == 2
    assert loc_counts["cafe"] == 1

    # sentiment breakdown
    sent = analyzer.summarize_sentiments()
    assert sent["positive"] == 2  # two 'happy'
    assert sent["negative"] >= 1  # sad + anxious -> negative >=1

    # recent filter (7 days) should exclude the 10-day-old entry
    recent = analyzer.filter_recent(days=7)
    assert all(e["date"] != ten_days for e in recent)
    assert len(recent) == 3

if __name__ == "__main__":
    test_summaries()
    print("All tests passed.")
# ...existing code...