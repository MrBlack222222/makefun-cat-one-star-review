from pathlib import Path


ENTRY_TEXT = "One star. The human types during my nap, moves my sunny spot, and calls it 'work'. The lap is adequate. Would not recommend."
OUTPUT_PATH = Path("/output/entry.txt")


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()