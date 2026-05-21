"""Stage 3: Add duration_minutes and weekday columns."""

import csv
import os
from datetime import date

INPUT = "data/transformed/events.csv"
OUTPUT = "data/features/events.csv"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(INPUT, newline="") as fin, open(OUTPUT, "w", newline="") as fout:
        reader = csv.DictReader(fin)
        fieldnames = list(reader.fieldnames) + ["duration_minutes", "weekday"]
        writer = csv.DictWriter(fout, fieldnames=fieldnames)
        writer.writeheader()

        for row in reader:
            dur_sec = float(row["duration_seconds"])
            row["duration_minutes"] = str(dur_sec / 60)

            y, m, d = row["date"].split("-")
            row["weekday"] = date(int(y), int(m), int(d)).strftime("%A")
            writer.writerow(row)


if __name__ == "__main__":
    main()
