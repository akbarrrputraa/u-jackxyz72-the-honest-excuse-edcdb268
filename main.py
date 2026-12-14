"""The Honest Excuse: write one line to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry, I did the easy 90% three times because it felt like progress, "
    "and left the hard 10% until it became 100% of today."
)


def main() -> None:
    # Gate: one line of UTF-8 text, 1 to 280 characters, not only whitespace.
    assert 1 <= len(EXCUSE) <= 280 and EXCUSE.strip() and "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
