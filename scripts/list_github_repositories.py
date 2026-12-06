#!/usr/bin/env python3
"""List repositories owned by a GitHub user (public, or public and private)."""

from __future__ import annotations

import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

USERNAME = "kolosovpetro"
API_ROOT = "https://api.github.com"


def get_json(url: str, token: str | None) -> tuple[object, str | None]:
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "list-github-repositories",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    request = Request(url, headers=headers)
    with urlopen(request, timeout=30) as response:
        payload = json.load(response)
        return payload, response.headers.get("Link")


def next_page(link_header: str | None) -> str | None:
    if not link_header:
        return None
    for link in link_header.split(","):
        parts = link.split(";")
        if len(parts) > 1 and 'rel="next"' in parts[1]:
            return parts[0].strip()[1:-1]
    return None


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        # /user/repos includes repositories visible to the token. Keep only those
        # owned by the requested account; collaborators' repositories are omitted.
        params = urlencode(
            {"per_page": 100, "visibility": "all", "affiliation": "owner"}
        )
        url = f"{API_ROOT}/user/repos?{params}"
    else:
        params = urlencode({"type": "owner", "per_page": 100})
        url = f"{API_ROOT}/users/{USERNAME}/repos?{params}"

    repositories: list[dict] = []
    try:
        while url:
            page, link = get_json(url, token)
            if not isinstance(page, list):
                raise ValueError("GitHub API returned an unexpected response")
            repositories.extend(
                repo
                for repo in page
                if isinstance(repo, dict)
                and repo.get("owner", {}).get("login", "").lower() == USERNAME.lower()
            )
            url = next_page(link)
    except HTTPError as error:
        message = error.read().decode("utf-8", errors="replace")
        print(f"GitHub API error ({error.code}): {message}", file=sys.stderr)
        return 1
    except (URLError, TimeoutError, ValueError) as error:
        print(f"Could not retrieve repositories: {error}", file=sys.stderr)
        return 1

    repositories.sort(
        key=lambda repo: repo.get("updated_at") or "",
        reverse=True,
    )
    for index, repo in enumerate(repositories, start=1):
        updated = (repo.get("updated_at") or "unknown")[:10]
        print(f"{index}. {repo['full_name']}, last updated {updated}")
    print(f"\n{len(repositories)} repositories", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
