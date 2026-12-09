# ⌨️ Typing Speed Tester

A Python-based terminal application to test and improve your typing speed, accuracy, and consistency.

## 📌 Features

- **Three Difficulty Levels**
  - 🌱 Easy — Short, simple sentences
  - 🔥 Medium — Longer, meaningful phrases
  - 💀 Hard — Technical & complex words
- ⏱️ Real-time WPM (Words Per Minute) calculation
- 📊 Word-level and character-level accuracy measurement
- 🏆 In-session leaderboard with medal rankings
- 🎨 Color-coded word-by-word error highlighting after each test
- 🔢 Speed ratings: Tortoise → Duckling → Rabbit → Cheetah → Rocket → ⚡ Lightning
- 3-2-1 countdown before each test

## 🧠 Concepts Used

- String manipulation and list comprehension
- `time` module for precise WPM calculation
- ANSI escape codes for terminal color formatting
- Functions, loops, and conditional logic
- In-memory leaderboard using Python lists and dictionaries

## 🚀 How to Run

### Prerequisites

- Python 3.6 or above (no external libraries required)

### Run

```bash
python typing_speed_test.py
```

## 📂 Project Structure

```
TypingSpeedTester/
├── typing_speed_test.py          # Main source file
├── README.md                     # This file
├── VIVA_NOTES.md                 # Viva preparation notes
├── TypingSpeedTester_Report.pdf  # Project report (PDF)
├── TypingSpeedTester_Report.docx # Project report (Word)
├── TypingSpeedTester_Viva_Questions.pdf  # Viva Q&A
└── TypingSpeedTester_Presentation.pptx  # Presentation slides
```

## 📸 Sample Output

```
╔══════════════════════════════════════════════════════╗
║  ⌨️   T Y P I N G   S P E E D   T E S T E R          ║
║  Test your WPM • Accuracy • Reaction Time             ║
╚══════════════════════════════════════════════════════╝

  Select Difficulty:

  [1]  🌱 Easy          Short, simple sentences
  [2]  🔥 Medium        Longer, meaningful phrases
  [3]  💀 Hard          Technical & complex words
  [4]  📊 Leaderboard
  [5]  ❌ Quit
```

## 📄 License

This project was developed as part of a Python programming course assignment.
