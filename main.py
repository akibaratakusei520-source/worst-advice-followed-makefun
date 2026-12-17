"""The worst advice ever actually followed, in one line."""

import os

LINE = (
    "'Just wing the presentation, confidence is 90% of it' - "
    "the other 10% was the slides, which I had not made."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
