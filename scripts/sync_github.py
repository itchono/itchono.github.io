#!/usr/bin/env python3
"""Sync public repository metadata into src/data/projects.json.

Usage: python3 scripts/sync_github.py --owner YOUR_GITHUB_USERNAME
An optional GITHUB_TOKEN environment variable raises GitHub API rate limits.
Curated fields on matching repositories are retained. Categorized local-only projects (without a GitHub match) are preserved too.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
PROJECTS_PATH = ROOT / "src" / "data" / "projects.json"
PRESERVED_FIELDS = ("title", "summary", "media", "demoComponent", "document", "category", "featured", "order")
CURATED_CATEGORIES = {"coursework", "professional", "academic", "personal"}


def fetch_repositories(owner: str, include_forks: bool, include_archived: bool) -> list[dict]:
    url = f"https://api.github.com/users/{owner}/repos?per_page=100&sort=pushed&type=owner"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "academic-website-project-sync",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    repositories: list[dict] = []
    while url:
        request = Request(url, headers=headers)
        with urlopen(request, timeout=30) as response:
            repositories.extend(json.load(response))
            link_header = response.headers.get("Link", "")
        url = next(
            (part.split(";")[0].strip()[1:-1] for part in link_header.split(",") if 'rel="next"' in part),
            "",
        )

    return [
        repo
        for repo in repositories
        if (include_forks or not repo.get("fork"))
        and (include_archived or not repo.get("archived"))
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--owner", required=True, help="GitHub username or organization")
    parser.add_argument("--include-forks", action="store_true")
    parser.add_argument("--include-archived", action="store_true")
    args = parser.parse_args()

    try:
        repositories = fetch_repositories(args.owner, args.include_forks, args.include_archived)
    except (HTTPError, URLError, TimeoutError) as error:
        print(f"GitHub API request failed: {error}", file=sys.stderr)
        return 1

    existing = json.loads(PROJECTS_PATH.read_text(encoding="utf-8"))
    curated_by_name = {
        item.get("name"): item for item in existing if isinstance(item, dict) and item.get("name")
    }
    synchronized = []
    synced_names = set()
    for repo in repositories:
        item = {
            "name": repo["name"],
            "description": repo.get("description"),
            "url": repo["html_url"],
            "language": repo.get("language"),
        }
        curated = curated_by_name.get(repo["name"], {})
        for field in PRESERVED_FIELDS:
            if field in curated:
                item[field] = curated[field]
        synchronized.append(item)
        synced_names.add(repo["name"])

    # Keep categorized, locally curated items that do not correspond to a public GitHub repo.
    retained_local = [
        item
        for item in existing
        if isinstance(item, dict)
        and item.get("name") not in synced_names
        and item.get("category") in CURATED_CATEGORIES
    ]
    synchronized.extend(retained_local)

    PROJECTS_PATH.write_text(
        json.dumps(synchronized, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"Wrote {len(synchronized) - len(retained_local)} public repositories and "
        f"preserved {len(retained_local)} local projects to {PROJECTS_PATH.relative_to(ROOT)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
