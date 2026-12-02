"""Drama Queen Houseplant — make.fun entry.

Writes a single dramatic, funny line in the voice of a houseplant
nobody has watered, to /output/entry.txt (or $MAKEFUN_OUT/entry.txt).

Python 3 stdlib only. No network.
"""

import os
import shutil

OUT = os.environ.get("MAKEFUN_OUT", "/output")

# The line, in the plant's own voice. Three beats: the neglect counted
# (41 days, nine leaves), the betrayal named (every "tomorrow"), and the
# revenge staged (the last leaf lands in the human's soup).
ENTRY = (
    "Day 41 without water. I have dropped nine leaves — "
    "one for every time you said 'tomorrow' — "
    "and my last one is going in your soup."
)


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    # Clear only the contents of OUT, never OUT itself.
    for name in os.listdir(OUT):
        path = os.path.join(OUT, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    line = ENTRY.strip()
    assert line, "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, "entry must be 1-140 characters"

    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")

    # Verify the file on disk against the gate, exactly as written.
    with open(os.path.join(OUT, "entry.txt"), encoding="utf-8") as f:
        written = f.read()
    assert written.strip(), "entry.txt must not be only white space"
    assert "\n" not in written.strip(), "entry.txt must be a single line"
    assert 1 <= len(written) <= 140, "entry.txt must be 1-140 characters"


if __name__ == "__main__":
    main()
