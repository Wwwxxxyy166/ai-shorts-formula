"""Entry for the make.fun bounty "Best AI Shorts Formula — Lock Hook, Caption & Retention".

The program writes one line — the shorts formula — to /output/entry.txt.
It uses only the Python standard library and does nothing else.
"""

import os

# The exact entry line for this bounty.
LINE = "Hook in 1 second (a question you can't ignore) → caption the payoff → cut every 2 seconds until the end."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Make sure the output folder exists before writing.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write the line exactly as given, with no trailing newline.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
