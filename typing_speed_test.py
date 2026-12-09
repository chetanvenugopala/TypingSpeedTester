"""
╔══════════════════════════════════════╗
║       ⌨️  TYPING SPEED TESTER        ║
║     Test Your Typing Speed & WPM     ║
╚══════════════════════════════════════╝
"""

import time
import os
import sys
import random

# ─── ANSI Color Codes ───────────────────────────────────────────────────────
class C:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    
    # Text colors
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    BLUE    = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    ORANGE  = "\033[38;5;208m"
    
    # Background colors
    BG_DARK  = "\033[48;5;234m"
    BG_BLUE  = "\033[48;5;17m"
    BG_GREEN = "\033[42m"
    BG_RED   = "\033[41m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def hr(char="─", width=56, color=C.CYAN):
    print(f"{color}{char * width}{C.RESET}")

def center(text, width=56):
    print(text.center(width))

def banner():
    clear()
    print()
    print(f"{C.CYAN}╔══════════════════════════════════════════════════════╗{C.RESET}")
    print(f"{C.CYAN}║{C.RESET}  {C.BOLD}{C.YELLOW}⌨️   T Y P I N G   S P E E D   T E S T E R          {C.CYAN}║{C.RESET}")
    print(f"{C.CYAN}║{C.RESET}  {C.DIM}Test your WPM • Accuracy • Reaction Time           {C.CYAN} ║{C.RESET}")
    print(f"{C.CYAN}╚══════════════════════════════════════════════════════╝{C.RESET}")
    print()

# ─── Word Bank ───────────────────────────────────────────────────────────────
TEXTS = {
    "easy": [
        "the cat sat on the mat and looked at the sun",
        "a big dog ran fast and jumped over the old fence",
        "she sells sea shells by the sea shore every day",
        "the quick brown fox jumps over the lazy sleeping dog",
        "blue birds fly high above the green grassy fields",
        "my friend likes to read books and drink hot tea",
        "the sun sets in the west and rises in the east",
    ],
    "medium": [
        "programming is the art of telling another human what one wants the computer to do",
        "the best way to predict the future is to invent it yourself",
        "code is like humor when you have to explain it it is not that good",
        "simplicity is the soul of efficiency in every great design",
        "every expert was once a beginner who refused to give up on their dreams",
        "in the middle of every difficulty lies a great and wonderful opportunity",
        "success is not final and failure is not fatal it is the courage to continue",
    ],
    "hard": [
        "the cryptographic algorithm efficiently encrypts sensitive data using asymmetric key pairs",
        "polymorphism enables objects of different classes to respond to the same interface dynamically",
        "asynchronous programming paradigms revolutionize how developers handle concurrent operations efficiently",
        "the distributed architecture significantly improves fault tolerance and horizontal scalability metrics",
        "machine learning algorithms continuously optimize themselves through iterative backpropagation processes",
        "kubernetes orchestrates containerized microservices across a cluster of heterogeneous computing nodes",
        "the fibonacci sequence demonstrates recursive mathematical relationships in computational complexity theory",
    ]
}

WPM_RATINGS = [
    (0,   20,  "🐢 Tortoise",    C.RED,     "Keep practicing! You'll improve!"),
    (21,  40,  "🦆 Duckling",    C.ORANGE,  "Good start! Rome wasn't built in a day."),
    (41,  60,  "🐇 Rabbit",      C.YELLOW,  "Decent pace! Above average human speed."),
    (61,  80,  "🐆 Cheetah",     C.GREEN,   "Impressive! You type faster than most."),
    (81,  100, "🚀 Rocket",      C.CYAN,    "Outstanding! Professional typing speed!"),
    (101, 999, "⚡ Lightning",   C.MAGENTA, "LEGENDARY! Are you even human?!"),
]

ACCURACY_RATINGS = [
    (0,   60,  "Needs Work",   C.RED),
    (61,  75,  "Okay",         C.ORANGE),
    (76,  85,  "Good",         C.YELLOW),
    (86,  95,  "Great",        C.GREEN),
    (96,  100, "Perfect",      C.CYAN),
]

leaderboard = []

# ─── Helper Functions ─────────────────────────────────────────────────────────
def get_wpm_rating(wpm):
    for lo, hi, label, color, msg in WPM_RATINGS:
        if lo <= wpm <= hi:
            return label, color, msg
    return WPM_RATINGS[-1][2], WPM_RATINGS[-1][3], WPM_RATINGS[-1][4]

def get_accuracy_rating(acc):
    for lo, hi, label, color in ACCURACY_RATINGS:
        if lo <= acc <= hi:
            return label, color
    return ACCURACY_RATINGS[-1][2], ACCURACY_RATINGS[-1][3]

def calculate_accuracy(original, typed):
    orig_words  = original.split()
    typed_words = typed.split()
    correct = sum(1 for o, t in zip(orig_words, typed_words) if o == t)
    total   = max(len(orig_words), 1)
    return round((correct / total) * 100, 1)

def calculate_wpm(text, seconds):
    words = len(text.split())
    minutes = seconds / 60
    return round(words / minutes) if minutes > 0 else 0

def highlight_errors(original, typed):
    orig_words  = original.split()
    typed_words = typed.split()
    result = []
    for i, word in enumerate(orig_words):
        if i < len(typed_words):
            if typed_words[i] == word:
                result.append(f"{C.GREEN}{word}{C.RESET}")
            else:
                result.append(f"{C.RED}{word}{C.RESET}")
        else:
            result.append(f"{C.DIM}{word}{C.RESET}")
    return " ".join(result)

def typing_progress_bar(accuracy, width=40):
    filled = int(width * accuracy / 100)
    color  = C.GREEN if accuracy >= 86 else C.YELLOW if accuracy >= 76 else C.RED
    bar    = "█" * filled + "░" * (width - filled)
    return f"{color}{bar}{C.RESET}"

# ─── Screens ─────────────────────────────────────────────────────────────────
def choose_difficulty():
    banner()
    print(f"  {C.BOLD}{C.WHITE}Select Difficulty:{C.RESET}")
    print()
    difficulties = [
        ("1", "easy",   "🌱 Easy",   "Short, simple sentences",    C.GREEN),
        ("2", "medium", "🔥 Medium", "Longer, meaningful phrases",  C.YELLOW),
        ("3", "hard",   "💀 Hard",   "Technical & complex words",   C.RED),
    ]
    for key, _, label, desc, color in difficulties:
        print(f"  {color}[{key}]{C.RESET}  {C.BOLD}{label:<14}{C.RESET}  {C.DIM}{desc}{C.RESET}")
    print()
    print(f"  {C.CYAN}[4]{C.RESET}  {C.BOLD}📊 Leaderboard{C.RESET}")
    print(f"  {C.CYAN}[5]{C.RESET}  {C.BOLD}❌ Quit{C.RESET}")
    print()
    
    while True:
        choice = input(f"  {C.YELLOW}➤  Enter your choice: {C.RESET}").strip()
        if choice in ("1", "2", "3"):
            diff = {"1": "easy", "2": "medium", "3": "hard"}[choice]
            return diff
        elif choice == "4":
            show_leaderboard()
            return choose_difficulty()
        elif choice == "5":
            goodbye()
            sys.exit(0)
        else:
            print(f"  {C.RED}✗ Invalid choice. Try again.{C.RESET}")

def show_countdown():
    for i in (3, 2, 1):
        clear()
        banner()
        print()
        print(f"\n\n  {C.BOLD}{C.YELLOW}Get ready... {C.MAGENTA}{i}{C.RESET}\n\n")
        time.sleep(1)
    clear()
    banner()
    print(f"\n  {C.BOLD}{C.GREEN}  GO! START TYPING!{C.RESET}\n")
    time.sleep(0.3)

def run_test(difficulty):
    text = random.choice(TEXTS[difficulty])
    
    clear()
    banner()
    
    diff_colors = {"easy": C.GREEN, "medium": C.YELLOW, "hard": C.RED}
    diff_labels = {"easy": "🌱 EASY", "medium": "🔥 MEDIUM", "hard": "💀 HARD"}
    
    print(f"  Difficulty: {diff_colors[difficulty]}{C.BOLD}{diff_labels[difficulty]}{C.RESET}")
    print(f"  Words: {C.CYAN}{len(text.split())}{C.RESET}   |   Characters: {C.CYAN}{len(text)}{C.RESET}")
    print()
    hr()
    print()
    print(f"  {C.BOLD}Type this text:{C.RESET}")
    print()
    
    # Word wrap at ~52 chars
    words = text.split()
    line, lines = "", []
    for w in words:
        if len(line) + len(w) + 1 > 52:
            lines.append(line.strip())
            line = w + " "
        else:
            line += w + " "
    if line.strip():
        lines.append(line.strip())
    
    for ln in lines:
        print(f"  {C.BOLD}{C.WHITE}{ln}{C.RESET}")
    
    print()
    hr()
    print()
    print(f"  {C.DIM}Press Enter when done. Timer starts on first keystroke.{C.RESET}")
    print()
    
    show_countdown()
    
    start_time = time.time()
    try:
        typed = input(f"  {C.CYAN}▶  {C.RESET}")
    except KeyboardInterrupt:
        print(f"\n\n  {C.RED}Test cancelled.{C.RESET}")
        time.sleep(1)
        return
    end_time = time.time()
    
    elapsed   = end_time - start_time
    wpm       = calculate_wpm(text, elapsed)
    accuracy  = calculate_accuracy(text, typed)
    char_acc  = round((sum(1 for a, b in zip(text, typed) if a == b) / max(len(text), 1)) * 100, 1)
    
    show_results(text, typed, wpm, accuracy, char_acc, elapsed, difficulty)

def show_results(original, typed, wpm, word_acc, char_acc, elapsed, difficulty):
    clear()
    banner()
    
    rating_label, rating_color, rating_msg = get_wpm_rating(wpm)
    acc_label, acc_color = get_accuracy_rating(word_acc)
    
    print(f"  {C.BOLD}{C.WHITE}📊  RESULTS{C.RESET}")
    print()
    hr("═")
    print()
    
    # WPM display (big)
    wpm_str = str(wpm)
    print(f"  {rating_color}{C.BOLD}{'WPM':>10}  {wpm_str:>5} {'words/min':}{C.RESET}   {rating_color}{rating_label}{C.RESET}")
    print(f"  {C.WHITE}{'Accuracy':>10}  {C.BOLD}{acc_color}{word_acc:>4}%{C.RESET}            {acc_color}{acc_label}{C.RESET}")
    print(f"  {C.WHITE}{'Char Acc':>10}  {C.BOLD}{C.CYAN}{char_acc:>4}%{C.RESET}")
    print(f"  {C.WHITE}{'Time':>10}  {C.BOLD}{C.YELLOW}{elapsed:.1f}s{C.RESET}")
    print(f"  {C.WHITE}{'Difficulty':>10}  {C.BOLD}{difficulty.upper()}{C.RESET}")
    print()
    
    # Accuracy bar
    print(f"  {'Accuracy bar':}")
    print(f"  {typing_progress_bar(word_acc)}  {acc_color}{word_acc}%{C.RESET}")
    print()
    hr()
    print()
    
    # Motivation message
    print(f"  {C.ITALIC if hasattr(C, 'ITALIC') else ''}{rating_color}✦ {rating_msg}{C.RESET}")
    print()
    
    # Highlighted comparison
    print(f"  {C.BOLD}Word-by-word check:{C.RESET}")
    highlighted = highlight_errors(original, typed)
    words_hl    = highlighted.split()
    line_buf    = "  "
    raw_len     = 0
    for w in words_hl:
        raw = w.replace(C.GREEN, "").replace(C.RED, "").replace(C.RESET, "").replace(C.DIM, "")
        if raw_len + len(raw) + 1 > 52:
            print(line_buf)
            line_buf = "  " + w + " "
            raw_len  = len(raw) + 1
        else:
            line_buf += w + " "
            raw_len  += len(raw) + 1
    if line_buf.strip():
        print(line_buf)
    
    print()
    print(f"  {C.GREEN}■{C.RESET} Correct   {C.RED}■{C.RESET} Wrong   {C.DIM}■{C.RESET} Missed")
    print()
    hr("═")
    print()
    
    # Save to leaderboard
    name = input(f"  {C.YELLOW}✎ Enter your name for the leaderboard (or press Enter to skip): {C.RESET}").strip()
    if name:
        leaderboard.append({
            "name": name, "wpm": wpm, "accuracy": word_acc,
            "difficulty": difficulty, "time": elapsed
        })
        print(f"  {C.GREEN}✓ Score saved!{C.RESET}")
    
    print()
    input(f"  {C.CYAN}Press Enter to continue...{C.RESET}")

def show_leaderboard():
    clear()
    banner()
    print(f"  {C.BOLD}{C.YELLOW}🏆  LEADERBOARD{C.RESET}")
    print()
    
    if not leaderboard:
        print(f"  {C.DIM}No scores yet. Play a game first!{C.RESET}")
    else:
        sorted_lb = sorted(leaderboard, key=lambda x: (-x["wpm"], -x["accuracy"]))
        
        medals = ["🥇", "🥈", "🥉"] + ["  "] * 20
        
        print(f"  {'#':<3}  {'Name':<15}  {'WPM':>5}  {'Accuracy':>8}  {'Diff':<8}  {'Time':>6}")
        hr()
        
        for i, entry in enumerate(sorted_lb[:10]):
            medal   = medals[i]
            diff_c  = {"easy": C.GREEN, "medium": C.YELLOW, "hard": C.RED}.get(entry["difficulty"], C.WHITE)
            wpm_c   = get_wpm_rating(entry["wpm"])[1]
            
            print(f"  {medal} {C.BOLD}{entry['name']:<15}{C.RESET}  "
                  f"{wpm_c}{entry['wpm']:>5}{C.RESET}  "
                  f"{C.CYAN}{entry['accuracy']:>7}%{C.RESET}  "
                  f"{diff_c}{entry['difficulty']:<8}{C.RESET}  "
                  f"{C.DIM}{entry['time']:>5.1f}s{C.RESET}")
    
    print()
    input(f"  {C.CYAN}Press Enter to go back...{C.RESET}")

def goodbye():
    clear()
    banner()
    print(f"\n  {C.BOLD}{C.MAGENTA}Thanks for playing! Keep typing! ⌨️{C.RESET}\n")
    time.sleep(1.5)
    clear()

def main():
    while True:
        difficulty = choose_difficulty()
        run_test(difficulty)
        
        banner()
        print(f"  {C.BOLD}What next?{C.RESET}")
        print()
        print(f"  {C.GREEN}[1]{C.RESET}  Play again (same difficulty)")
        print(f"  {C.YELLOW}[2]{C.RESET}  Choose different difficulty")
        print(f"  {C.CYAN}[3]{C.RESET}  View leaderboard")
        print(f"  {C.RED}[4]{C.RESET}  Quit")
        print()
        
        c = input(f"  {C.YELLOW}➤  {C.RESET}").strip()
        if c == "1":
            run_test(difficulty)
        elif c == "2":
            continue
        elif c == "3":
            show_leaderboard()
        elif c == "4":
            goodbye()
            sys.exit(0)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n  {C.YELLOW}Goodbye! Keep practicing! ⌨️{C.RESET}\n")
        sys.exit(0)
