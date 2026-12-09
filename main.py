"""Your Cat's One-Line Review of Your Life Choices.

Writes one line — the review the cat would write about its human's
life choices, in the cat's own voice — to /output/entry.txt.

Deterministic and self-contained: no network, no files read outside
this repository.
"""

import os

LINE = (
    "Ten years, one promotion, zero laps sat on. He chose the corner "
    "office over the sunny spot on the rug \u2014 and I\u2019m the one "
    "writing the review. Two stars."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
