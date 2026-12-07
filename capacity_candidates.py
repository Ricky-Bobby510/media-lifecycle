#!/usr/bin/env python3

import csv
from datetime import datetime

SIZE_THRESHOLD_GB = 10

candidates = []

with open("inventory_hdds.csv", encoding="utf-8") as f:
    inventory = list(csv.DictReader(f))

with open("dnd_playlist.csv", encoding="utf-8") as f:
    dnd = list(csv.DictReader(f))

protected_paths = {
    row["path"]
    for row in dnd
}

for row in inventory:

    path = row["path"]

    size_gb = float(row["size_gb"])

    protected = any(
        path.endswith(
            dnd_path.split("/")[-1]
        )
        for dnd_path in protected_paths
    )

    candidate = (
        not protected
        and size_gb >= SIZE_THRESHOLD_GB
    )

    if candidate:

        candidates.append({
            "size_gb": size_gb,
            "path": path,
            "file_date": row["file_date"],
            "reason": "Size>=10GB and not protected",
        })

candidates.sort(
    key=lambda x: x["size_gb"],
    reverse=True,
)

with open(
    "capacity_candidates.csv",
    "w",
    newline="",
    encoding="utf-8"
) as f:

    writer = csv.DictWriter(
        f,
        fieldnames=[
            "size_gb",
            "file_date",
            "path",
            "reason",
        ]
    )

    writer.writeheader()
    writer.writerows(candidates)

print(
    f"Wrote {len(candidates)} candidates"
)
