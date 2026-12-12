"""Write one funny line: the Wi-Fi router's excuse for dropping you.

The line is in the router's own first-person voice: a concrete
router-specific detail (the blinking orange light), a small domestic
misreading ("the pretty one"), and a twist motive for the drop.
"""

import os

LINE = (
    "I blinked SOS with my orange light for an hour, you called it "
    "'the pretty one,' so I dropped you — it's the only way I get heard."
)


def check(line: str) -> str:
    """Fail loudly rather than ship an invalid entry."""
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line, "entry must be one line"
    assert len(line) <= 200, "entry must be at most 200 characters"
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(check(LINE))


if __name__ == "__main__":
    main()
