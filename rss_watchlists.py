import csv
import feedparser

from config import RSS_PERSONAL, RSS_FRIENDS, AUTHOR_MAP

feeds = [
    ("personal", RSS_PERSONAL),
    ("friends", RSS_FRIENDS),
]

rows = []

for feed_name, url in feeds:
    parsed = feedparser.parse(url)

    for entry in parsed.entries:

        author = getattr(entry, "author", "")
        user = AUTHOR_MAP.get(author, author)

        guid = getattr(entry, "guid", "")
        title = getattr(entry, "title", "")
        published = getattr(entry, "published", "")

        media_type = ""

        if hasattr(entry, "category"):
            media_type = entry.category

        rows.append({
            "feed": feed_name,
            "user": user,
            "author": author,
            "title": title,
            "guid": guid,
            "type": media_type,
            "published": published,
        })

with open("watchlists.csv", "w", newline="", encoding="utf-8") as f:

    writer = csv.DictWriter(
        f,
        fieldnames=[
            "feed",
            "user",
            "author",
            "title",
            "guid",
            "type",
            "published",
        ]
    )

    writer.writeheader()
    writer.writerows(rows)

print(f"Wrote {len(rows)} rows")
