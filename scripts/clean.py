"""Stage 1: Clean raw events data."""

import csv
import os
import sys
from datetime import datetime

VALID_EVENT_TYPES = {"click", "login", "purchase", "scroll", "view"}

INPUT = "data/raw/events.csv"
OUTPUT = "data/clean/events.csv"


def parse_timestamp(ts: str) -> str | None:
    """Try to parse timestamp into ISO 8601 (YYYY-MM-DDTHH:MM:SS)."""
    formats = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S",
        "%m/%d/%Y %H:%M:%S",
    ]
    for fmt in formats:
        try:
            dt = datetime.strptime(ts.strip(), fmt)
            return dt.strftime("%Y-%m-%dT%H:%M:%S")
        except ValueError:
            continue
    return None


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(INPUT, newline="") as fin, open(OUTPUT, "w", newline="") as fout:
        reader = csv.DictReader(fin)
        writer = csv.DictWriter(fout, fieldnames=reader.fieldnames)
        writer.writeheader()

        for row in reader:
            # Drop rows with any missing fields
            if not all(row[f].strip() for f in reader.fieldnames):
                continue

            # Drop invalid event types
            if row["event_type"].strip() not in VALID_EVENT_TYPES:
                continue

            # Drop non-positive duration_seconds
            try:
                dur = float(row["duration_seconds"])
            except ValueError:
                continue
            if dur <= 0:
                continue

            # Normalize timestamp to ISO 8601
            iso_ts = parse_timestamp(row["timestamp"])
            if iso_ts is None:
                continue

            row["timestamp"] = iso_ts
            row["duration_seconds"] = str(int(dur))
            writer.writerow(row)


if __name__ == "__main__":
    main()
