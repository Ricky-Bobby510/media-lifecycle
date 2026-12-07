#!/usr/bin/env python3

import csv
from pathlib import PurePosixPath

SIZE_THRESHOLD_GB = 10

# --------------------------------------------------
# LOAD DND
# --------------------------------------------------

protected_folders = set()

with open("dnd_playlist.csv", encoding="utf-8") as f:

    for row in csv.DictReader(f):

        path = row["path"].strip()

        if not path:
            continue

        folder = str(
            PurePosixPath(path).parent
        ).lower()

        protected_folders.add(folder)

print(f"Protected folders: {len(protected_folders)}")

# --------------------------------------------------
# LOAD INVENTORY
# --------------------------------------------------

folders = {}

with open("inventory_hdds.csv", encoding="utf-8") as f:

    for row in csv.DictReader(f):

        path = row["path"].strip()

        folder = str(
            PurePosixPath(path).parent
        ).lower()

        size_gb = float(row["size_gb"])

        record = folders.setdefault(
            folder,
            {
                "folder": folder,
                "largest_gb": 0.0,
                "total_gb": 0.0,
                "file_count": 0,
                "newest_date": "",
                "protected": False,
            }
        )

        record["file_count"] += 1
        record["total_gb"] += size_gb

        if size_gb > record["largest_gb"]:
            record["largest_gb"] = size_gb

        if row["file_date"] > record["newest_date"]:
            record["newest_date"] = row["file_date"]

print(f"Folders discovered: {len(folders)}")

# --------------------------------------------------
# APPLY DND PROTECTION
# --------------------------------------------------

protected_matches = 0

for folder in folders.values():

    if folder["folder"] in protected_folders:
        folder["protected"] = True
        protected_matches += 1

print(f"Protected matches: {protected_matches}")

# --------------------------------------------------
# BUILD CANDIDATE LIST
# --------------------------------------------------

candidates = []

for folder in folders.values():

    candidate = (
        not folder["protected"]
        and folder["largest_gb"] >= SIZE_THRESHOLD_GB
    )

    if candidate:

        candidates.append({
            "folder": folder["folder"],
            "largest_gb": round(folder["largest_gb"], 2),
            "total_gb": round(folder["total_gb"], 2),
            "file_count": folder["file_count"],
            "newest_date": folder["newest_date"],
            "reason": (
                "Largest version >= 10 GB "
                "and folder not protected"
            ),
        })

candidates.sort(
    key=lambda x: x["largest_gb"],
    reverse=True,
)

# --------------------------------------------------
# WRITE CSV
# --------------------------------------------------

with open(
    "capacity_candidates_v2.csv",
    "w",
    newline="",
    encoding="utf-8",
) as f:

    writer = csv.DictWriter(
        f,
        fieldnames=[
            "folder",
            "largest_gb",
            "total_gb",
            "file_count",
            "newest_date",
            "reason",
        ]
    )

    writer.writeheader()
    writer.writerows(candidates)

print(f"Wrote {len(candidates)} title-level candidates")
