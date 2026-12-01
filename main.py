# Placard from 3026: a museum wall card explaining a 2026 television remote control to future archaeologists.

import os
import sys

# Design: the placard is one fixed constant — no generation, no input, no
# randomness — so the output is byte-identical on every run.
TEXT = (
    "Remote control, 2026: a palm-sized wand of some two dozen labeled buttons, "
    "aimed from the sofa at a screen fixed to the opposite wall, pressed with ever "
    "greater force when the screen disobeyed, as though volume were a matter of "
    "conviction rather than signal."
)

OUTPUT_DIR = sys.argv[1] if len(sys.argv) > 1 else "/output"


def main():
    # Defensive gate: the placard must stay within the 1-280 character limit.
    assert 1 <= len(TEXT) <= 280, "placard text must be 1-280 characters"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
