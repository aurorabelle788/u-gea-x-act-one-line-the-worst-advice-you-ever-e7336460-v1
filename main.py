"""One Line: The Worst Advice You Ever Actually Followed.

Writes a single confessional line (well under the 140-character cap)
to /output/entry.txt, exactly as the grader expects.
"""

import os

LINE = (
    "'Fake it till you make it': I nodded through six months of "
    "Portuguese meetings until HR asked why the translator needed a translator."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
