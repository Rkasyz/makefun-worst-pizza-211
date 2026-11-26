#!/usr/bin/env python3
"""The Worst Pizza Topping — make.fun entry.

Writes a single funny line pitching a terrible pizza topping to
$MAKEFUN_OUTPUT_DIR/entry.txt (UTF-8, no trailing newline).
"""

import os

ENTRY = (
    "Introducing: lukewarm soup, ladled straight onto the crust. "
    "It is a pizza. It is a soup. It is a cry for help."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
