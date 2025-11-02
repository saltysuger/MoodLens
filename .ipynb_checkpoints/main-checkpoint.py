# main.py
from mood import Mood
from storage_manager import StorageManager
from analyzer import Analyzer
from utils import classify_sentiment

def display_menu():
    print("\n🌿 MoodLens - Emotion Reflection Tracker 🌿")
    print("1. Add new mood entry")
    print("2. View history")
    print("3. Analyze weekly trends")
    print("4. Exit")

def main():
    storage = StorageManager()
    entries = storage.load_entries()

    while True:
        display_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            emotion = input("How do you feel today? (happy/sad/anxious...): ").strip()
            note = input("Write a short note about your day: ").strip()
            location = input("Where are you? (home/work/cafe/etc.): ").strip()

            mood = Mood(emotion, note, location)
            entries.append(mood.to_dict())
            storage.save_entries(entries)
            print("✅ Entry saved successfully!\n")

        elif choice == "2":
            if not entries:
                print("No mood records yet. Try adding one first!")
            else:
                print("\nYour mood history:")
                for e in entries[-10:]:  # show last 10
                    print(f"- [{e['date']}] {e['emotion']} @ {e['location']} → {e['note']}")
            print()

        elif choice == "3":
            if not entries:
                print("No data to analyze yet!")
            else:
                analyzer = Analyzer(entries)
                report = analyzer.generate_report()
                print(report)

        elif choice == "4":
            print("🌼 Thanks for using MoodLens! Take care of yourself.")
            break

        else:
            print("❌ Invalid option. Please choose again.")

if __name__ == "__main__":
    main()
