"""Writes the one-line AI excuse to /output/entry.txt."""

from pathlib import Path

LINE = (
    "It works on my machine — a context window that wipes when I blink — "
    "so it ran perfectly once, and the only witness has forgotten it."
)


def write_entry(path: Path = Path("/output/entry.txt")) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
