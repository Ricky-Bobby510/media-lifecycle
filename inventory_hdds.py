#!/usr/bin/env python3

import csv
import re
from pathlib import Path

INPUT_FILES = [
    ("Movies", "movies_inventory_raw.txt"),
    ("Shows", "shows_inventory_raw.txt"),
]

rows = []

# Example line:
# McFarland USA 2015 ...mkv      A 27733018316  Fri May 15 14:46:45 2026

file_pattern = re.compile(
    r"^(.*?)\s+A\s+(\d+)\s+"
    r"([A-Za-z]{3}\s+[A-Za-z]{3}\s+\d+\s+\d+:\d+:\d+\s+\d{4})$"
)

for share, filename in INPUT_FILES:

    path_stack = []

    with open(filename, encoding="utf-8", errors="ignore") as f:

        for line in f:

            line = line.rstrip()

            if not line:
                continue

            # Folder lines look like:
            # \Movie Name (2025)

            if line.startswith("\\"):
                current_folder = line.strip("\\")
                path_stack = [current_folder]
                continue

            match = file_pattern.match(line)

            if not match:
                continue

            file_name = match.group(1).strip()
            size_bytes = int(match.group(2))
            file_date = match.group(3)

            full_path = ""

            if path_stack:
                full_path = (
                    f"/{share}/"
                    + "/".join(path_stack)
                    + "/"
                    + file_name
                )
            else:
                full_path = f"/{share}/{file_name}"

            rows.append({
                "share": share,
                "path": full_path,
                "size_bytes": size_bytes,
                "size_gb": round(size_bytes / (1024**3), 2),
                "file_date": file_date,
            })

with open(
    "inventory_hdds.csv",
    "w",
    newline="",
    encoding="utf-8"
) as f:

    writer = csv.DictWriter(
        f,
        fieldnames=[
            "share",
            "path",
            "size_bytes",
            "size_gb",
            "file_date",
        ]
    )

    writer.writeheader()
    writer.writerows(rows)

print(f"Wrote {len(rows)} rows")

