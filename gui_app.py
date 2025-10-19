import os
import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import messagebox, scrolledtext
from mood_analyzer import analyze_mood

FILE = "journal_data.csv"

def save_entry(entry, mood):
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    df = pd.DataFrame([[date, entry, mood]], columns=["Date", "Entry", "Mood"])
    header = not os.path.exists(FILE)
    df.to_csv(FILE, mode='a', header=header, index=False)
    messagebox.showinfo("Saved", f"Your entry has been saved!\nMood: {mood}")

def show_chart():
    if not os.path.exists(FILE):
        messagebox.showwarning("No Data", "No journal data found!")
        return
    data = pd.read_csv(FILE)
    mood_counts = data["Mood"].value_counts()

    plt.figure(figsize=(6,4))
    mood_counts.plot(kind="bar", color="plum", edgecolor="black")
    plt.title("Mood Trend")
    plt.xlabel("Mood")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.show()

def analyze_and_save():
    entry = text_area.get("1.0", tk.END).strip()
    if not entry:
        messagebox.showwarning("Empty Entry", "Please write something before analyzing.")
        return
    mood = analyze_mood(entry)
    mood_label.config(text=f"Detected Mood: {mood}")
    save_entry(entry, mood)
    text_area.delete("1.0", tk.END)

# --- GUI Setup ---
root = tk.Tk()
root.title("🌸 Emotion Journal – AI Mood Tracker 🌸")
root.geometry("600x400")
root.resizable(False, False)
root.configure(bg="#f9f5f6")

# Title Label
title_label = tk.Label(root, text="Emotion Journal", font=("Arial Rounded MT Bold", 20), bg="#f9f5f6", fg="#6a0dad")
title_label.pack(pady=10)

# Instruction Label
instr_label = tk.Label(root, text="🪶 Write your journal entry below:", font=("Arial", 12), bg="#f9f5f6")
instr_label.pack()

# Text Area
text_area = scrolledtext.ScrolledText(root, width=60, height=8, wrap=tk.WORD, font=("Arial", 11))
text_area.pack(pady=5)

# Buttons Frame
btn_frame = tk.Frame(root, bg="#f9f5f6")
btn_frame.pack(pady=10)

analyze_btn = tk.Button(btn_frame, text="Analyze Mood", command=analyze_and_save, bg="#c49bdf", fg="white", font=("Arial", 12, "bold"), width=14)
analyze_btn.grid(row=0, column=0, padx=10)

chart_btn = tk.Button(btn_frame, text="View Mood Chart", command=show_chart, bg="#b88ac8", fg="white", font=("Arial", 12, "bold"), width=16)
chart_btn.grid(row=0, column=1, padx=10)

exit_btn = tk.Button(btn_frame, text="Exit", command=root.quit, bg="#a36ca8", fg="white", font=("Arial", 12, "bold"), width=10)
exit_btn.grid(row=0, column=2, padx=10)

# Mood Label
mood_label = tk.Label(root, text="", font=("Arial", 13, "bold"), bg="#f9f5f6", fg="#4b0082")
mood_label.pack(pady=10)

root.mainloop()
