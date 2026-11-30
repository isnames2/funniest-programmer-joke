#!/usr/bin/env python3
"""Write one programmer joke to $MAKEFUN_OUTPUT_DIR/entry.txt.

Pure Python standard library. Deterministic: the same bytes on every run.
"""

import os

JOKE = "I fixed the bug by deleting the feature; the users haven't noticed, and neither has QA."

# The gate: entry.txt must be UTF-8 text of 1 to 140 characters.
assert 1 <= len(JOKE.encode("utf-8")) <= 140, "joke breaks the 140-character gate"


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(JOKE.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
