# 🌼 Emotion Journal – AI Mood Tracker

A medium-level Python project by **Sajani G**.

This application lets you write short daily thoughts.  
It automatically detects your mood using **VADER sentiment analysis**,  
stores your entries, and shows your overall mood trend.

---

## 🧩 Features
- Detects emotions from text (Happy, Sad, Neutral, etc.) using VADER sentiment analysis
- Saves all entries with date and time
- Displays a mood-frequency chart
- Available as a console app and as a GUI app

---

## ⚙️ Run Instructions
```bash
pip install -r requirements.txt
```

Console version:
```bash
python main.py
```

GUI version:
```bash
python gui_app.py
```

> **Note:** On macOS with Homebrew Python, run `brew install python-tk` if the GUI shows No module named '_tkinter'.
