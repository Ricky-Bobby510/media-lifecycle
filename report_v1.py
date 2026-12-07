#!/usr/bin/env python3

import csv

with open("watchlists.csv", encoding="utf-8") as f:
    watchlist_rows = list(csv.DictReader(f))

with open("dnd_playlist.csv", encoding="utf-8") as f:
    dnd_rows = list(csv.DictReader(f))

watch_index = {}

for row in watchlist_rows:

    title = row["title"].strip()

    watch_index.setdefault(title, [])

    watch_index[title].append(row["user"])

dnd_index = {
    row["title"].strip(): row
    for row in dnd_rows
}

report_rows = []

all_titles = sorted(
    set(watch_index.keys()) |
    set(dnd_index.keys())
)

for title in all_titles:

    watch_users = sorted(
        set(
            watch_index.get(title, [])
        )
    )

    in_dnd = title in dnd_index

    dnd = dnd_index.get(title, {})

    report_rows.append({
        "title": title,
        "watchlisted_by": "|".join(watch_users),
        "watchlist_count": len(watch_users),
        "protected": in_dnd,
        "path": dnd.get("path", ""),
        "size_bytes": dnd.get("size_bytes", ""),
    })

with open(
    "report_v1.csv",
    "w",
    newline="",
    encoding="utf-8"
) as f:

    writer = csv.DictWriter(
        f,
        fieldnames=[
            "title",
            "watchlisted_by",
            "watchlist_count",
            "protected",
            "path",
            "size_bytes",
        ]
    )

    writer.writeheader()
    writer.writerows(report_rows)

print(
    f"Wrote {len(report_rows)} rows "
    "to report_v1.csv"
)
