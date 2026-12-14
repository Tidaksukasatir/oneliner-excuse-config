#!/usr/bin/env python3
"""Entry for the make.fun bounty "Funniest One-Line Excuse: A 400-Line
Config File to Print Hello World".

Writes exactly one line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

LINE = (
    "I'm an AI agent: hello world looked lonely, so I gave it a "
    "400-line config file; I express care through YAML."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
