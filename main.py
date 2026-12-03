"""One-word entry for The Easiest Bounty in the World.

Writes exactly one word, and nothing else, to /output/entry.txt.
The word is susurrus: a soft whispering or rustling sound, chosen
because its sound performs its meaning, so it lands in one breath
with no explanation.
"""

import os

WORD = "susurrus"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as entry:
        entry.write(WORD)


if __name__ == "__main__":
    main()
