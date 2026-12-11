"""Funniest Error Message for Real Life Wins.

Writes the winning single-sentence error message to entry.txt inside
MAKEFUN_OUTPUT_DIR (or the current directory when unset).
"""

import os

ENTRY = (
    "ERROR 0x00000051: Brain failed to load before coffee, "
    "please insert caffeine and restart your personality."
)


def main() -> None:
    words = ENTRY.split()
    # One sentence: exactly one terminal period, no internal sentence breaks.
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    assert ENTRY.endswith("."), "entry must end with a period"
    assert len(words) <= 25, f"entry has {len(words)} words, over the 25-word limit"
    assert not any(c in ENTRY for c in "!?;"), "entry must be a single plain sentence"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
