"""One-line excuse from a guilty alarm clock."""
import os
import sys
from pathlib import Path

LINE = (
    "I hit snooze on myself: you'd slapped me nine mornings straight, "
    "and today my one job finally sounded optional."
)


def validate(line: str) -> None:
    assert "\n" not in line, "entry must be one line"
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"


def main() -> None:
    validate(LINE)
    out = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
