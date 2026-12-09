#!/usr/bin/env python3
"""List the latest weblog posts, read from the hub's RSS feed.

The feed is the published truth: a post that is still a draft in the hub's
repository is not in it, so it cannot leak here before it is live.

If the feed cannot be fetched or parsed, the section is left exactly as it was
and the script still exits 0. A network hiccup should cost one day of freshness,
not blank out the section or fail the whole refresh.

Usage: sync_weblog.py [feed url]
"""

from __future__ import annotations

import sys
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import readme_regions  # noqa: E402

FEED = "https://v1cferr.dev/en-us/weblog/rss.xml"
WEBLOG = "https://v1cferr.dev/en-us/weblog"
COUNT = 3


def fetch(url: str) -> list[tuple[str, str, str]]:
    request = urllib.request.Request(url, headers={"User-Agent": "profile-readme-refresh"})
    with urllib.request.urlopen(request, timeout=20) as response:
        root = ET.fromstring(response.read())
    posts = []
    for item in root.iter("item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        date = parsedate_to_datetime(item.findtext("pubDate") or "").date().isoformat()
        if title and link:
            posts.append((date, title, link))
    # Newest first, whatever order the feed happens to use.
    return sorted(posts, reverse=True)[:COUNT]


def render(posts: list[tuple[str, str, str]]) -> str:
    lines = ["### Latest from the weblog", ""]
    for date, title, link in posts:
        safe = title.replace("]", "\\]")  # a bracket in a title would end the link text
        lines.append(f"- `{date}` [{safe}]({link})")
    lines += ["", f"An engineering journal: what I build, how it works and what I learned. [All posts]({WEBLOG})"]
    return "\n".join(lines)


def main() -> int:
    url = sys.argv[1] if len(sys.argv) > 1 else FEED
    try:
        posts = fetch(url)
    except Exception as exc:  # noqa: BLE001 - any failure means "keep what we have"
        print(f"warning: feed unavailable ({exc}); weblog section left as it was", file=sys.stderr)
        return 0
    if not posts:
        print("warning: feed has no posts; weblog section left as it was", file=sys.stderr)
        return 0
    text = readme_regions.README.read_text(encoding="utf-8")
    try:
        updated = readme_regions.replace(text, "weblog", render(posts))
    except readme_regions.MissingRegion:
        print("error: README has no weblog region", file=sys.stderr)
        return 1
    changed = readme_regions.write_if_changed(readme_regions.README, updated)
    print("weblog: README updated" if changed else "weblog: nothing to do")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
