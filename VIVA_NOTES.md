# 📝 Viva Notes — Typing Speed Tester

## Project Overview
Typing Speed Tester is a Python CLI application that measures a user's typing speed (WPM), word accuracy, and character accuracy across three difficulty levels, with a real-time leaderboard.

---

## Key Concepts to Explain

### 1. WPM Calculation
- **Formula:** `WPM = (number of words / time in seconds) × 60`
- Words in a sentence are split using `str.split()` which splits on whitespace
- Time is measured using `time.time()` before and after user input

### 2. Accuracy Calculation
- **Word Accuracy:** Compare each typed word against the original word at the same index using `zip()`
- **Character Accuracy:** Compare character-by-character using `zip(text, typed)`
- Formula: `(correct / total) × 100`

### 3. ANSI Escape Codes
- Used for terminal colors without any external library
- Format: `\033[CODEm` — e.g., `\033[92m` = green, `\033[91m` = red
- `\033[0m` resets all formatting

### 4. Data Structures Used
- **List of dicts** for the leaderboard: `[{"name": ..., "wpm": ..., "accuracy": ...}]`
- **Dict of lists** for text banks: `{"easy": [...], "medium": [...], "hard": [...]}`
- **Tuples** for rating definitions: `(min, max, label, color, message)`

### 5. `random.choice()`
- Picks a random sentence from the selected difficulty level each time

### 6. String Comparison
- `zip(orig_words, typed_words)` pairs words at the same position
- Words beyond the original length are considered missing

---

## OOP / Functional Design
- `C` class: holds all ANSI color constants (used as a namespace)
- Functions are single-responsibility (one job each)
- No global mutable state except the in-session leaderboard list

---

## Potential Viva Questions

**Q: Why use `time.time()` instead of `time.perf_counter()`?**
A: `time.time()` gives wall-clock time and is sufficient for WPM measurement. `perf_counter()` is more precise but overkill for this use case.

**Q: What happens if the user types more words than the original?**
A: Extra words are ignored. `zip()` stops at the shorter sequence, so only original-length words are compared.

**Q: How is difficulty implemented?**
A: Difficulty is a string key used to look up a list of sentences in the `TEXTS` dictionary. `random.choice()` picks one sentence from that list.

**Q: How would you save the leaderboard permanently?**
A: Use `json.dump()` to write the leaderboard list to a `.json` file, and `json.load()` to read it on startup.

**Q: What is the purpose of the `C` class?**
A: It acts as a constants namespace for ANSI color codes, making the code readable and avoiding magic strings scattered throughout.
