"""Phone-battery one-liner, written to the judge's entry file."""
from pathlib import Path

LINE = "3% left, and you're using it to film the sunset you ignored all day while standing next to a charger."
LIMIT = 200  # characters


def checked_line():
    value = LINE.strip()
    if not 1 <= len(value) <= LIMIT:
        raise ValueError("line outside the gate")
    return value


def emit():
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(checked_line(), encoding="utf-8")


if __name__ == "__main__":
    emit()
