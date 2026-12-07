import feedparser

from config import RSS_PERSONAL

feed = feedparser.parse(RSS_PERSONAL)

print("Entries:", len(feed.entries))

for entry in feed.entries[:3]:
    print("----")
    print(entry)
