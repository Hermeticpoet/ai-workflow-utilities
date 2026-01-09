# AI Workflow Utilities

![version](https://img.shields.io/badge/version-0.1.0-blue)

Small, focused Python utilities to support AI-assisted workflows, text processing, and OSINT-style analysis.
These scripts are intentionally lightweight, readable, and easy to adapt.

---

## Why These Scripts Exist

These utilities reflect practical tasks that come up frequently in AI‑assisted research, OSINT‑style analysis, and LLM evaluation. They are designed to solve small but recurring problems: validating domains, cleaning text for analysis, extracting URLs from mixed content, and preparing data for downstream workflows. Each script is simple by design, making it easy to understand, extend, or integrate into larger processes.

---

## Scripts

- **domain_validator.py**  
  Takes a file of domains (one per line) and outputs whether each looks like a valid domain.

- **text_cleaner.py**  
  Normalises text (lowercase, trims whitespace, removes punctuation) for analysis or evaluation.

- **url_extractor.py**  
  Extracts unique URLs from a text file (e.g., logs, notes, scraped content).

## Usage

From the repository root:

```zsh
python3 scripts/domain_validator.py input_domains.txt output_results.txt
python3 scripts/text_cleaner.py raw_text.txt cleaned_text.txt
python3 scripts/url_extractor.py mixed_content.txt urls.txt
```

---

## Testing the Utilities

The `__tests__` folder contains small input files used to manually verify that each script behaves as expected.
These are not automated tests — just simple, reproducible examples.

To run the tests, execute the scripts from the repository root and point them at the files inside `__tests__`:

```zsh
python3 scripts/domain_validator.py __tests__/test_domains.txt __tests__/results_domains.txt
python3 scripts/text_cleaner.py __tests__/test_text.txt __tests__/cleaned_text.txt
python3 scripts/url_extractor.py __tests__/test_mixed.txt __tests__/urls.txt
```

After running the commands, the output files will appear inside the `__tests__` directory.

## How I Used AI to Build These Utilities

These utilities were created using an AI‑assisted workflow. I defined the requirements, logic, and structure for each script, then used AI tools to help generate and refine the Python code. This approach allowed me to focus on clarity, correctness, and reproducibility while keeping the scripts small, readable, and easy to adapt. Each utility demonstrates how AI can support lightweight automation without replacing human oversight or reasoning.

---

### Notes

These scripts are intentionally minimal and designed for clarity.
They can be extended with additional logic, integrated into larger workflows, or adapted for more advanced use cases.

---

### MIT License

Copyright (c) 2026 Kevin Walton

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
