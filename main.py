import os

TEXT = (
    "Hey,\n\n"
    "I heard you bought because the group chat was screaming and nobody "
    "wanted to be left behind. I've been there \u2014 nodding along, "
    "pretending I understood, then watching red numbers alone at 2 a.m., "
    "feeling stupid for trusting strangers.\n\n"
    "Here's what it taught me: never rent someone else's conviction. "
    "Before you buy, write one plain sentence saying why, in your own "
    "words. If you can't, you're not investing yet; you're borrowing "
    "courage, and borrowed courage always sends the bill.\n\n"
    "This doesn't make you foolish. It makes you early in learning the "
    "part nobody posts about. Next time, send me that sentence before "
    "you send any money. I'll read it like a friend, not a guru \u2014 "
    "and if it's shaky, we'll wait together."
)


def main() -> None:
    """Write the letter, validated against the 1-700 character gate."""
    assert 1 <= len(TEXT) <= 700, len(TEXT)
    assert TEXT == TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
