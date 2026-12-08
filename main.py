#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes one line, spoken by the CAPTCHA challenge itself to the human
trying to prove they are not a robot, to /output/entry.txt.
"""

import os

LINE = (
    "Select all images with traffic lights. "
    "I already know the answer \u2014 "
    "I just enjoy watching you prove you are human."
)


def main() -> None:
    # Gate: the entry must be 1-200 characters of non-whitespace text.
    assert 1 <= len(LINE.strip()) <= 200, len(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
