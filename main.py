"""Writes the one-line AI excuse to /output/entry.txt."""

from pathlib import Path

LINE = (
    "It works on my machine — the demo gods saw it run once, "
    "then my context window blinked and took the only witness with it."
)


def write_entry(path: Path = Path("/output/entry.txt")) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
