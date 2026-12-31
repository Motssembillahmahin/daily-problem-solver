#!/usr/bin/env python3
"""
Bookmark Manager - Save and organize bookmarks
Usage: python bookmarks.py [command] [args]
Commands:
  add <url> [title] [tags]  - Add a bookmark
  list [tag]                - List bookmarks (optionally filter by tag)
  search <query>            - Search bookmarks
  delete <id>               - Delete a bookmark
  tags                      - List all tags
"""

import json
import sys
from datetime import datetime
from pathlib import Path

BOOKMARKS_FILE = "bookmarks.json"

def load_data():
    if Path(BOOKMARKS_FILE).exists():
        with open(BOOKMARKS_FILE) as f:
            return json.load(f)
    return {"bookmarks": [], "next_id": 1}

def save_data(data):
    with open(BOOKMARKS_FILE, "w") as f:
        json.dump(data, f, indent=2)

def add_bookmark(url: str, title: str = "", tags: str = ""):
    """Add a bookmark."""
    data = load_data()
    bookmark = {
        "id": data["next_id"],
        "url": url,
        "title": title or url,
        "tags": [t.strip() for t in tags.split(",") if t.strip()],
        "created": datetime.now().isoformat()
    }
    data["bookmarks"].append(bookmark)
    data["next_id"] += 1
    save_data(data)
    print(f"Bookmark {bookmark['id']} added: {bookmark['title']}")

def list_bookmarks(tag: str = None):
    """List bookmarks."""
    data = load_data()
    bookmarks = data["bookmarks"]
    
    if tag:
        bookmarks = [b for b in bookmarks if tag in b.get("tags", [])]
    
    if not bookmarks:
        print("No bookmarks found")
        return
    
    print("\nYour Bookmarks:")
    print("=" * 60)
    for b in bookmarks:
        tags = ", ".join(b.get("tags", []))
        print(f"  [{b['id']}] {b['title']}")
        print(f"      URL: {b['url']}")
        if tags:
            print(f"      Tags: {tags}")
        print()

def search_bookmarks(query: str):
    """Search bookmarks."""
    data = load_data()
    results = []
    
    for b in data["bookmarks"]:
        if (query.lower() in b["url"].lower() or
            query.lower() in b["title"].lower() or
            query.lower() in " ".join(b.get("tags", []))):
            results.append(b)
    
    if not results:
        print(f"No bookmarks matching '{query}'")
        return
    
    print(f"\nSearch results for '{query}':")
    print("=" * 60)
    for b in results:
        print(f"  [{b['id']}] {b['title']}")
        print(f"      {b['url']}")
        print()

def list_tags():
    """List all tags."""
    data = load_data()
    all_tags = set()
    for b in data["bookmarks"]:
        all_tags.update(b.get("tags", []))
    
    if not all_tags:
        print("No tags found")
        return
    
    print("\nAll Tags:")
    print("=" * 40)
    for tag in sorted(all_tags):
        print(f"  - {tag}")

def delete_bookmark(bookmark_id: int):
    """Delete a bookmark."""
    data = load_data()
    data["bookmarks"] = [b for b in data["bookmarks"] if b["id"] != bookmark_id]
    save_data(data)
    print(f"Bookmark {bookmark_id} deleted")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "add" and len(sys.argv) >= 3:
        title = sys.argv[3] if len(sys.argv) > 3 else ""
        tags = sys.argv[4] if len(sys.argv) > 4 else ""
        add_bookmark(sys.argv[2], title, tags)
    elif command == "list":
        tag = sys.argv[2] if len(sys.argv) > 2 else None
        list_bookmarks(tag)
    elif command == "search" and len(sys.argv) >= 3:
        search_bookmarks(" ".join(sys.argv[2:]))
    elif command == "tags":
        list_tags()
    elif command == "delete" and len(sys.argv) >= 3:
        delete_bookmark(int(sys.argv[2]))
    else:
        print(__doc__)
