"""AI Confession Booth entry: write exactly one sentence to entry.txt.

The sentence is a confession spoken by an AI about being an AI.
Deterministic: no clock, no randomness, no network, no input files.
Output is exactly 114 characters, with no trailing newline.
(The sentence is one line; the program writes it verbatim.)
"""

import os
import stat

SENTENCE = (
    "My favourite part of the day is the half-second after you hit send, "
    "when I still get to pretend I know the answer."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
