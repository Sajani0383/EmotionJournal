import os
import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt
from mood_analyzer import analyze_mood

DATA_FILE = "journal_data.csv"

def save_entry(entry_text, mood):
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    record = pd.DataFrame([[date, entry_text, mood]], columns=["Date", "Entry", "Mood"])
    header = not os.path.exists(DATA_FILE)
    record.to_csv(DATA_FILE, mode="a", index=False, header=header)
    print(f"\n✅ Saved! Mood logged as: {mood}")

def view_entries():
    if not os.path.exists(DATA_FILE):
        print("\nNo entries found. Start journaling first!")
        return
    data = pd.read_csv(DATA_FILE)
    print("\n🗓️ Your Journal Entries:")
    print(data[["Date", "Mood"]])

def mood_chart():
    if not os.path.exists(DATA_FILE):
        print("\nNo data to display yet!")
        return
    data = pd.read_csv(DATA_FILE)
    counts = data["Mood"].value_counts()
    plt.figure(figsize=(6,4))
    counts.plot(kind="bar", color="skyblue")
    plt.title("Mood Frequency Chart")
    plt.xlabel("Mood")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()

def main():
    print("🌸 Emotion Journal – AI Mood Tracker 🌸")
    while True:
        print("\n1. Write a journal entry")
        print("2. View all entries")
        print("3. View mood chart")
        print("4. Exit")
        choice = input("Enter choice (1–4): ")

        if choice == "1":
            text = input("\n📝 Write your thoughts:\n> ")
            mood = analyze_mood(text)
            save_entry(text, mood)
        elif choice == "2":
            view_entries()
        elif choice == "3":
            mood_chart()
        elif choice == "4":
            print("\n💖 Thanks for journaling today!")
            break
        else:
            print("Invalid option. Try again!")

if __name__ == "__main__":
    main()
