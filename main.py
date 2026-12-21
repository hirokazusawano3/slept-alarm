import os

# Construction notes:
# - First-person confession opens it: "I didn't ignore it, honest"
#   is exactly how a caught-out sleeper starts, denying before asked.
# - Believable specific details sell the lie: 14 rings, at 6:03 —
#   absurdly exact numbers no honest person would bother inventing.
# - The twist is that he did hear it, but only inside the dream, so
#   the alarm technically reached him and still failed completely.
# - Ending reframes blame onto a second self: dream-me promised
#   real-me he'd handle it, and dream-me is a notorious liar.

ENTRY = "I didn't ignore it, honest — my alarm rang 14 times at 6:03, I heard every single one in my dream, and dream-me told real-me he'd definitely handle it."
MAX_CHARS = 170


def check_entry(text=ENTRY):
    """Self-check: verify the line stays within the target length."""
    assert len(text) <= MAX_CHARS, f"{len(text)} chars exceeds {MAX_CHARS}"
    assert "\n" not in text, "entry must stay one line"
    return len(text)


def main():
    check_entry()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
