import re
import sys
from pathlib import Path

URL_PATTERN = re.compile(
    r"https?://[^\s\"'>]+"
)

def extract_urls(text: str) -> list[str]:
    return URL_PATTERN.findall(text)

def process_file(input_path: Path, output_path: Path) -> None:
    seen = set()
    with input_path.open("r", encoding="utf-8") as infile, \
         output_path.open("w", encoding="utf-8") as outfile:
        for line in infile:
            urls = extract_urls(line)
            for url in urls:
                if url not in seen:
                    seen.add(url)
                    outfile.write(url + "\n")

def main() -> None:
    if len(sys.argv) != 3:
        print("Usage: python url_extractor.py <input_file> <output_file>")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])

    if not input_path.exists():
        print(f"Input file not found: {input_path}")
        sys.exit(1)

    process_file(input_path, output_path)
    print(f"Done. URLs written to: {output_path}")

if __name__ == "__main__":
    main()

