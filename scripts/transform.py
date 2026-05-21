"""Stage 2: Add date column to cleaned events."""

import csv
import os

INPUT = "data/clean/events.csv"
OUTPUT = "data/transformed/events.csv"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(INPUT, newline="") as fin, open(OUTPUT, "w", newline="") as fout:
        reader = csv.DictReader(fin)
        fieldnames = list(reader.fieldnames) + ["date"]
        writer = csv.DictWriter(fout, fieldnames=fieldnames)
        writer.writeheader()

        for row in reader:
            # timestamp is already ISO 8601: YYYY-MM-DDTHH:MM:SS
            row["date"] = row["timestamp"][:10]
            writer.writerow(row)


if __name__ == "__main__":
    main()
