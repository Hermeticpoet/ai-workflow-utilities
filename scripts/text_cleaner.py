import sys
import string
from pathlib import Path

def clean_text(text: str, remove_punctuation: bool = True) -> str:
    text = text.strip().lower()
    if remove_punctuation:
        table = str.maketrans("", "", string.punctuation)
        text = text.translate(table)
    return " ".join(text.split())

def process_file(input_path: Path, output_path: Path) -> None:
    with input_path.open("r", encoding="utf-8") as infile, \
         output_path.open("w", encoding="utf-8") as outfile:
        for line in infile:
            cleaned = clean_text(line)
            if cleaned:
                outfile.write(cleaned + "\n")

def main() -> None:
    if len(sys.argv) != 3:
        print("Usage: python text_cleaner.py <input_file> <output_file>")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])

    if not input_path.exists():
        print(f"Input file not found: {input_path}")
        sys.exit(1)

    process_file(input_path, output_path)
    print(f"Done. Cleaned text written to: {output_path}")

if __name__ == "__main__":
    main()
