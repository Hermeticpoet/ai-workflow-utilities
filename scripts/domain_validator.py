import re
import sys
from pathlib import Path

DOMAIN_PATTERN = re.compile(
    r"^(?!-)(?:[a-zA-Z0-9-]{1,63}\.)+[a-zA-Z]{2,63}$"
)

def is_valid_domain(domain: str) -> bool:
    domain = domain.strip()
    if not domain:
        return False
    return bool(DOMAIN_PATTERN.match(domain))

def process_file(input_path: Path, output_path: Path) -> None:
    with input_path.open("r", encoding="utf-8") as infile, \
         output_path.open("w", encoding="utf-8") as outfile:
        for line in infile:
            domain = line.strip()
            if not domain:
                continue
            result = "VALID" if is_valid_domain(domain) else "INVALID"
            outfile.write(f"{domain}\t{result}\n")

def main() -> None:
    if len(sys.argv) != 3:
        print("Usage: python domain_validator.py <input_file> <output_file>")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])

    if not input_path.exists():
        print(f"Input file not found: {input_path}")
        sys.exit(1)

    process_file(input_path, output_path)
    print(f"Done. Results written to: {output_path}")

if __name__ == "__main__":
    main()
