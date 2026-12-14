"""Emit the tiny-holiday line for today's entry."""

import os

LINE = "Mystery Jar Day: label the oldest nameless jar 'Probably Fine,' bow to it once, and let it keep its official mystery."


def validate(line: str) -> None:
    """Guard the contest shape: one non-empty line within the cap."""
    assert line.strip() == line and line
    assert "\n" not in line and "\r" not in line
    assert len(line) <= 140


def main() -> None:
    validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        target = "./entry.txt"
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
