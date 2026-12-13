"""One-line excuse for being late.

Writes exactly one deadpan excuse to /output/entry.txt.
"""

import os

ENTRY = "A goose blocked my driveway and demanded a toll I did not have in exact change."


def main() -> None:
    """Write the entry line, creating the output directory if needed."""
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        # Local fallback: keep the same one line next to the script.
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
