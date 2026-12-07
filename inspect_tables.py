import csv

with open("watchlists.csv", encoding="utf-8") as f:
    watchlist = list(csv.DictReader(f))

with open("dnd_playlist.csv", encoding="utf-8") as f:
    dnd = list(csv.DictReader(f))

print()
print("WATCHLIST ROWS:", len(watchlist))
print("DND ROWS:", len(dnd))
print()

watch_titles = {
    row["title"].strip()
    for row in watchlist
}

dnd_titles = {
    row["title"].strip()
    for row in dnd
}

overlap = watch_titles & dnd_titles

print("WATCHLIST UNIQUE:", len(watch_titles))
print("DND UNIQUE:", len(dnd_titles))
print("OVERLAP:", len(overlap))
print()

for title in sorted(overlap)[:50]:
    print(title)
