"""The 2027 Chaos Forecast Open entry.

Writes a single-line forecast to /output/entry.txt.
Standard library only. No network, no subprocesses, no dynamic code.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

FORECAST_LINE = (
    'Outside a shuttered Flint auto plant, a father trades rings for '
    '$52 of baby formula and says "I pawned my wedding band for milk."'
)


def write_entry(path, line):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


def main():
    write_entry(OUTPUT_PATH, FORECAST_LINE)


if __name__ == "__main__":
    main()
