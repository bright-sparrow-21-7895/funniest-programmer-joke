"""Write one programmer joke to /output/entry.txt.

The entry is one line of programming comedy about a bug
that got rebranded as a feature and simply never left.
This program writes that line, unchanged, to the output file.
The line stays within the competition's 140-character limit.
"""

import os

ENTRY = "I told the bug it was a feature, and now it has tenure, a corner office, and better job security than me."

assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
