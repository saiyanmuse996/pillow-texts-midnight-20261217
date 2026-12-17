"""Midnight pillow text: memory foam keeps receipts."""
import os

TEXT = (
    "Stop rehearsing tomorrow's argument on me — I'm memory foam, "
    "I remember every word and forgive none of them."
)
assert 1 <= len(TEXT) <= 140, len(TEXT)
assert TEXT.endswith(".") and "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(len(TEXT), TEXT)


if __name__ == "__main__":
    main()
