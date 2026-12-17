"""Your pillow texts you at midnight: one line, written to /output/entry.txt."""
from pathlib import Path

LINE = "Stop rehearsing tomorrow's argument on me — I'm memory foam, I remember every word and forgive none of them."
assert 1 <= len(LINE) <= 140, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE


def deliver() -> Path:
    folder = Path("/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except OSError:
        folder = Path("output")
        folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(deliver(), len(LINE), LINE)
