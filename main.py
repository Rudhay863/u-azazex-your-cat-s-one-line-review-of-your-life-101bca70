"""Your Cat's One-Line Review of Your Life Choices.

Writes one line — the review the cat would write about its human's
life choices, in the cat's own voice — to /output/entry.txt.

Deterministic and self-contained: no network, no files read outside
this repository.
"""

import os

LINE = (
    "He works fourteen hours a day to afford a house I sleep in, "
    "a car I ignore, and a bed I allow him to share "
    "\u2014 two stars, the sunbeam was free."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
