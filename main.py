"""Write the umbrella's one-line excuse to /output/entry.txt.

Entry for make.fun bounty
u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68:
one funny line, at most 280 characters, in the umbrella's own voice.
Pure standard library, Python 3.13.
"""

import os

LINE = (
    "I didn't vanish, Marcus — after 4,096 drips down your neck in one "
    "commute, I filed for custody of myself, and the judge awarded me to "
    "the woman at the bus stop who has never once used me to poke an "
    "elevator button, unlike you."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Guard the gate rules: one non-empty line of 1 to 280 characters."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > 280:
        raise ValueError(f"entry is {len(line)} characters, over the 280 cap")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
