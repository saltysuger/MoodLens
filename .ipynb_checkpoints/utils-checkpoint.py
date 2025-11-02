# utils.py
def classify_sentiment(emotion: str):
    """Roughly classify emotion as positive or negative."""
    positive = ["happy", "excited", "calm", "grateful"]
    negative = ["sad", "angry", "anxious", "tired"]
    if emotion.lower() in positive:
        return "positive"
    elif emotion.lower() in negative:
        return "negative"
    else:
        return "neutral"
