# ...existing code...
# utils.py
def classify_sentiment(emotion: str) -> str:
    """Roughly classify emotion as positive / negative / neutral."""
    if not isinstance(emotion, str):
        return "neutral"

    e = emotion.lower().strip()
    # expanded word lists for better coverage
    positive = {
        "happy", "excited", "calm", "grateful", "joyful", "content",
        "relaxed", "hopeful", "optimistic", "cheerful", "pleasant",
        "satisfied", "good", "fine", "well", "relieved"
    }
    negative = {
        "sad", "angry", "anxious", "tired", "stressed", "depressed",
        "frustrated", "upset", "lonely", "worried", "irritated",
        "down", "miserable", "nervous"
    }
    # small normalization: map common short forms
    norm_map = {
        "ok": "fine",
        "okay": "fine",
        "mad": "angry",
        "scared": "anxious",
        "depressing": "depressed",
        "joy": "joyful"
    }
    if e in norm_map:
        e = norm_map[e]

    if e in positive:
        return "positive"
    elif e in negative:
        return "negative"
    else:
        return "neutral"
# ...existing code...