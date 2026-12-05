"""Write the cat's one-star review to the make.fun output file."""

from pathlib import Path


ENTRY_TEXT = "One star. The human types during my nap, moves my sunny spot, and calls it 'work'. The lap is adequate. Would not recommend."
OUTPUT_PATH = Path("/output/entry.txt")
EXPECTED_LENGTH = 124


# Overwrite the file without adding a trailing newline.
def write_entry(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def main() -> None:
    entry_length = len(ENTRY_TEXT)
    if entry_length != EXPECTED_LENGTH:
        raise ValueError(f"Expected {EXPECTED_LENGTH} characters, got {entry_length}.")

    write_entry(OUTPUT_PATH, ENTRY_TEXT)


if __name__ == "__main__":
    main()