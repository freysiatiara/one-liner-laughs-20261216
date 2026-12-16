"""Entry program for a one-liner joke bounty, round two.

Running this file produces exactly one line of text: a self-deprecating
joke that borrows the self-checkout machine's favourite accusation and
applies it to social gatherings. The punchline is deliberately saved for
the closing words, so the line reads like a confession before it turns
into a joke.
"""

import os

# The complete entry. One constant, one line, nothing else is written.
LINE = "The self-checkout keeps calling me an 'unexpected item in the bagging area,' and honestly, same at parties."

# Where the grader expects the entry, and the filename used everywhere.
GRADER_DIR = "/output"
ENTRY_NAME = "entry.txt"


def destination():
    """Return the path to write, preferring /output when it is usable.

    The grading sandbox provides /output; a plain local run may not be
    allowed to create it, in which case the entry lands in the current
    working directory instead of crashing.
    """
    try:
        os.makedirs(GRADER_DIR, exist_ok=True)
        return os.path.join(GRADER_DIR, ENTRY_NAME)
    except OSError:
        return ENTRY_NAME


def main():
    """Write the one-liner, with no trailing decoration, and finish."""
    with open(destination(), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
