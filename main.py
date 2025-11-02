# ...existing code...
"""
main.py - MoodLens CLI entrypoint

Responsibilities:
- Terminal UI for adding / viewing / analyzing mood entries.
- Light input validation and optional hooks to ai_suggestor / predictor / viz modules.
Keep heavy logic in analyzer/ai_suggestor/predictor/viz.
"""

from mood import Mood
from storage_manager import StorageManager
from analyzer import Analyzer
from utils import classify_sentiment

from typing import List
import os

# Optional modules: import if present, fail gracefully.
try:
    from ai_suggestor import suggest_emotion
except Exception:
    suggest_emotion = None

try:
    from predictor import predict_trends
except Exception:
    predict_trends = None

try:
    from viz import generate_visual_report
except Exception:
    generate_visual_report = None


EMOTION_SUGGESTIONS = [
    "happy", "sad", "anxious", "angry", "calm", "excited",
    "tired", "grateful", "content", "lonely", "stressed"
]


def display_menu() -> None:
    """Print main menu options."""
    print("\n🌿 MoodLens - Emotion Reflection Tracker 🌿")
    print("1. Add new mood entry")
    print("2. View history")
    print("3. Analyze trends & visualize")
    print("4. Exit")


def prompt_with_suggestions(prompt_text: str, suggestions: List[str]) -> str:
    """Show small numbered suggestion list; accept number / 0 to type / free text."""
    print(prompt_text)
    for i, s in enumerate(suggestions, start=1):
        print(f"  {i}. {s}")
    print("  0. Type your own")

    while True:
        choice = input("Select number or type emotion: ").strip()
        if not choice:
            print("Please enter a number or emotion text.")
            continue

        if choice.isdigit():
            idx = int(choice)
            if idx == 0:
                custom = input("Type your emotion: ").strip()
                if custom:
                    return custom
                print("Empty input, try again.")
            elif 1 <= idx <= len(suggestions):
                return suggestions[idx - 1]
            else:
                print("Number out of range. Try again.")
        else:
            return choice  # accept typed emotion


def prompt_nonempty(prompt_text: str) -> str:
    """Prompt until non-empty trimmed input is provided."""
    while True:
        v = input(prompt_text).strip()
        if v:
            return v
        print("Input cannot be empty. Please try again.")


def confirm(prompt_text: str, default_yes: bool = True) -> bool:
    """Yes/no confirmation helper. Returns True for yes."""
    default = "Y/n" if default_yes else "y/N"
    resp = input(f"{prompt_text} ({default}): ").strip().lower()
    if resp == "":
        return default_yes
    return resp in ("y", "yes")


def main() -> None:
    """Main CLI loop."""
    storage = StorageManager()
    entries = storage.load_entries() or []

    while True:
        display_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            # Add new mood entry
            emotion_raw = prompt_with_suggestions(
                "How do you feel today? Choose a suggestion or type your own:",
                EMOTION_SUGGESTIONS
            ).strip()

            note = input("Write a short note about your day (optional): ").strip()

            # If ai_suggestor available, offer suggestion based on note
            if suggest_emotion and note:
                suggested = suggest_emotion(note, use_llm=False, suggestions=EMOTION_SUGGESTIONS)
                if suggested and suggested.lower() != emotion_raw.lower():
                    print(f"Suggestion based on note: '{suggested}'")
                    if confirm("Use suggested emotion instead of your selection?"):
                        emotion_raw = suggested

            location = prompt_nonempty("Where are you? (home/work/cafe/etc.): ").lower().strip()

            mood = Mood(emotion_raw.lower(), note, location)
            entries.append(mood.to_dict())
            try:
                storage.save_entries(entries)
            except Exception as e:
                print("⚠️  Failed to save entry:", e)
            else:
                print("✅ Entry saved successfully!\n")

        elif choice == "2":
            # View history - show up to last 10 entries
            if not entries:
                print("No mood records yet. Try adding one first!")
            else:
                print("\nYour mood history (most recent last):")
                for e in entries[-10:]:
                    ts = e.get("timestamp") or e.get("date") or "(no date)"
                    print(f"- [{ts}] {e.get('emotion','(unknown)')} @ {e.get('location','(unknown)')} → {e.get('note','')}")
            print()

        elif choice == "3":
            # Analyze & optional visualization / prediction
            if not entries:
                print("No data to analyze yet!")
            else:
                try:
                    days_input = input("Analyze last how many days? (default 7): ").strip()
                    days = int(days_input) if days_input else 7
                    if days <= 0:
                        print("Number of days must be positive. Using 7.")
                        days = 7
                except ValueError:
                    print("Invalid number. Using 7 days.")
                    days = 7

                analyzer = Analyzer(entries)
                report = analyzer.generate_report(days=days)
                print(report)

                if predict_trends:
                    trends = predict_trends(entries, days=max(7, days))
                    print("\nQuick trend summary:")
                    for s, info in trends.items():
                        print(f" - {s.capitalize():<8}: {info['trend']} (slope={info['slope']:.6f}, next≈{info['next']})")
                    print()

                if generate_visual_report:
                    if confirm("Generate image visualization?"):
                        try:
                            img_path = generate_visual_report(entries, days=days)
                            print(f"✅ Visual report saved and opened: {img_path}")
                        except RuntimeError as e:
                            print("Cannot generate visual report:", e)
                            print("Install matplotlib: pip install matplotlib")
                        except Exception as e:
                            print("Failed to create visual report:", e)
                else:
                    print("Visualization module not available. Add viz.py to enable image reports.")

        elif choice == "4":
            print("🌼 Thanks for using MoodLens! Take care of yourself.")
            break

        else:
            print("❌ Invalid option. Please choose again.")


if __name__ == "__main__":
    main()
# ...existing code...