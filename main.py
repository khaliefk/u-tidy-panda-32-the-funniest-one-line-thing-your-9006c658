"""The funniest one-line thing a laptop says before dying.

Writes a single line (1-120 characters) to /output/entry.txt.
Deterministic, standard library only.
"""

import os

LINE = "Battery at 1%: I'm becoming a spicy pillow. Evacuate."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
