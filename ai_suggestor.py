# ...existing code...
"""
ai_suggestor.py

Provides a small, safe emotion suggestion utility:
- suggest_emotion(note, use_llm=True, suggestions=...): returns one emotion keyword.
- Uses a heuristic keyword matcher by default. Optionally calls OpenAI if
  environment variables LLM_PROVIDER=openai and OPENAI_API_KEY are set.
"""
import os
import difflib
from typing import List, Optional

EMOTION_SUGGESTIONS = [
    "happy", "sad", "anxious", "angry", "calm", "excited",
    "tired", "grateful", "content", "lonely", "stressed"
]


def _call_openai(prompt: str, model: str = "gpt-3.5-turbo") -> Optional[str]:
    """Lazy OpenAI call. Returns text or None on any failure."""
    try:
        import openai
    except Exception:
        return None
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        return None
    openai.api_key = key
    try:
        resp = openai.ChatCompletion.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=60,
            temperature=0.2
        )
        return resp.choices[0].message.content.strip()
    except Exception:
        return None


def _heuristic_from_note(note: str, suggestions: List[str] = EMOTION_SUGGESTIONS) -> str:
    """Simple keyword-based heuristic mapping from free-text note -> emotion keyword."""
    if not note or not note.strip():
        return suggestions[0]
    s = note.lower()
    keywords = {
        "happy": ["happy", "joy", "glad", "great", "joyful", "cheerful", "delighted"],
        "sad": ["sad", "unhappy", "down", "depressed", "blue", "miserable"],
        "anxious": ["anxious", "nervous", "worried", "scared", "fear", "panic"],
        "angry": ["angry", "mad", "furious", "irritated", "annoyed"],
        "calm": ["calm", "relaxed", "peaceful", "serene"],
        "excited": ["excited", "thrilled", "eager", "pumped"],
        "tired": ["tired", "exhausted", "sleepy", "drained"],
        "grateful": ["grateful", "thankful", "blessed"],
        "lonely": ["lonely", "alone", "isolated"],
        "stressed": ["stressed", "stress", "overwhelmed", "pressure"],
        "content": ["content", "satisfied", "okay", "fine"]
    }
    for emo, keys in keywords.items():
        for k in keys:
            if k in s:
                return emo
    # fallback: match first token by closeness
    first = s.split()[0] if s.split() else s
    candidates = difflib.get_close_matches(first, suggestions, n=1)
    return candidates[0] if candidates else suggestions[0]


def suggest_emotion(note: str,
                    use_llm: bool = True,
                    suggestions: List[str] = EMOTION_SUGGESTIONS) -> str:
    """
    Suggest a single emotion keyword based on a short note.
    - If use_llm and env LLM_PROVIDER=openai and OPENAI_API_KEY configured, try LLM first.
    - Always fall back to heuristic.
    """
    if use_llm and os.environ.get("LLM_PROVIDER", "").lower() == "openai":
        prompt = (
            "You are given a short diary note. Reply with a single keyword emotion "
            "chosen from this list: " + ", ".join(suggestions) + ".\n\nNote:\n" + (note or "")
        )
        res = _call_openai(prompt)
        if res:
            r = res.strip().lower()
            # normalize/closest match
            match = difflib.get_close_matches(r, suggestions, n=1)
            if match:
                return match[0]
            # if LLM reply contains a suggestion token
            for s in suggestions:
                if s in r:
                    return s
    return _heuristic_from_note(note, suggestions)
# ...existing code...