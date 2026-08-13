from __future__ import annotations

import csv
import os

FIELDS = ["quote", "author", "tags", "page_number"]
DEFAULT_PATH = os.path.join("data", "memory.csv")


def load(path: str = DEFAULT_PATH) -> list[dict]:
    """Return all records from the CSV, or an empty list if the file does not exist."""
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save(records: list[dict], path: str = DEFAULT_PATH) -> None:
    """Write records to CSV, creating the output directory if needed."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(records)


def merge(existing: list[dict], fresh: list[dict]) -> tuple[list[dict], int]:
    """
    Merge fresh records into existing, deduplicating by quote text.
    Returns (merged_list, count_of_new_records_added).
    Quote text is used as the unique key because the same quote cannot
    appear twice on the site under a different author or page.
    """
    seen: set[str] = {r["quote"] for r in existing}
    new_records: list[dict] = []

    for record in fresh:
        if record["quote"] not in seen:
            seen.add(record["quote"])
            new_records.append(record)

    return existing + new_records, len(new_records)
