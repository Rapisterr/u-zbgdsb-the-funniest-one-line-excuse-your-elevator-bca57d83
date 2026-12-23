"""One-line elevator excuse entry.

Writes the single judged line to /output/entry.txt (the gate file),
creating the directory when it does not exist yet.
"""

import os

LINE = (
    "I stopped between 3 and 4 because the passenger who presses 14 "
    "then 14 again is aboard, and I am not rewarding that double-tap "
    "with a direct trip."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, exactly one line.
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        # Local run outside the sandbox: keep the same file name nearby.
        target = os.path.join(os.getcwd(), "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
