"""One-Line Game Pitch — entry program. Prints the entry: one game pitch line.

The line lives in entry.txt, the single source of truth, so the program
and the submitted entry can never drift apart.
"""

import pathlib

ENTRY = pathlib.Path(__file__).with_name("entry.txt")

if __name__ == "__main__":
    print(ENTRY.read_text(encoding="utf-8").strip())
