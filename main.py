"""Pets Complain: One Line, One Laugh — a cat's grievance, in one line.

The cat brings its human a gift (a dead mouse, caught with pride) and gets
screamed at for it — the complaint of an unappreciated gift-giver.

Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt),
with no trailing newline, and prints it to stdout.
"""

import os

LINE = "I brought you a dead mouse and you screamed like I'm the one who doesn't understand gifts."
# One line, 90 characters: inside the gate of 1 to 140 characters.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE, end="")


if __name__ == "__main__":
    main()
