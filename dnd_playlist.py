#!/usr/bin/env python3

import csv
import requests
import xml.etree.ElementTree as ET

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

PLEX_HOST = "192.168.0.69"
PLEX_TOKEN = "MbHGCjSm58Ay9pKZveWw"

DND_PLAYLIST_ID = 3884

# --------------------------------------------------
# DOWNLOAD PLAYLIST
# --------------------------------------------------

url = (
    f"http://{PLEX_HOST}:32400/playlists/"
    f"{DND_PLAYLIST_ID}/items"
    f"?X-Plex-Token={PLEX_TOKEN}"
)

response = requests.get(url)
response.raise_for_status()

# --------------------------------------------------
# PARSE XML
# --------------------------------------------------

root = ET.fromstring(response.text)

rows = []

for video in root.findall("Video"):

    title = video.get("title", "")
    media_type = video.get("type", "")
    plex_guid = video.get("guid", "")
    rating_key = video.get("ratingKey", "")

    path = ""
    size = ""

    media = video.find("Media")

    if media is not None:
        part = media.find("Part")

        if part is not None:
            path = part.get("file", "")
            size = part.get("size", "")

    rows.append({
        "title": title,
        "type": media_type,
        "plex_guid": plex_guid,
        "rating_key": rating_key,
        "path": path,
        "size_bytes": size,
    })


with open(
    "dnd_playlist.csv",
    "w",
    newline="",
    encoding="utf-8"
) as f:

    writer = csv.DictWriter(
        f,
        fieldnames=[
            "title",
            "type",
            "plex_guid",
            "rating_key",
            "path",
            "size_bytes",
        ]
    )

    writer.writeheader()
    writer.writerows(rows)

print(f"Wrote {len(rows)} rows")
