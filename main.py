"""One-liner joke entry: writes the single line to the output file."""

import os

# The joke itself, kept as one constant so the entry text is easy to audit.
LINE = 'The recipe said "serves four," so I ate it in four sittings and called that portion control.'

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def output_path():
    """Prefer the grader's /output directory; fall back to the cwd."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        return os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    except OSError:
        return OUTPUT_NAME


def main():
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
