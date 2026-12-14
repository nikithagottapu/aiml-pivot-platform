"""Load content/tracks.json into MongoDB. Safe to run again after editing content."""
import json
import os
from pathlib import Path

from dotenv import load_dotenv
from pymongo import MongoClient, ReplaceOne

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_URI = "mongodb://127.0.0.1:27017/upshift"
REQUIRED = ("key", "title", "order", "theory", "explanation", "quiz")


def read_content(path: Path = ROOT / "content" / "tracks.json"):
    tracks, topics = [], []
    seen: set[str] = set()
    for position, track in enumerate(json.loads(path.read_text(encoding="utf-8"))):
        tracks.append({"slug": track["slug"], "name": track["name"],
                       "description": track["description"], "order": position})
        for topic in track["topics"]:
            missing = [f for f in REQUIRED if f not in topic]
            if missing:
                raise ValueError(f"{topic.get('title')}: missing {', '.join(missing)}")
            if topic["key"] in seen:
                raise ValueError(f"duplicate topic key: {topic['key']}")
            seen.add(topic["key"])
            for q in topic["quiz"]:
                if not 0 <= q["correct"] < len(q["options"]):
                    raise ValueError(f"{topic['key']}: quiz answer out of range")
            topics.append({**topic, "trackSlug": track["slug"]})
    return tracks, topics


def upsert(collection, documents, field):
    collection.create_index(field, unique=True)
    collection.bulk_write([ReplaceOne({field: d[field]}, d, upsert=True) for d in documents])
    collection.delete_many({field: {"$nin": [d[field] for d in documents]}})


def main():
    load_dotenv(ROOT / "server" / ".env")
    tracks, topics = read_content()
    client = MongoClient(os.getenv("MONGODB_URI") or DEFAULT_URI, serverSelectionTimeoutMS=600000)
    db = client.get_default_database(default="test")
    upsert(db.tracks, tracks, "slug")
    upsert(db.topics, topics, "key")
    print(f"Loaded {len(tracks)} tracks and {len(topics)} topics into '{db.name}'.")


if __name__ == "__main__":
    main()
