#!/usr/bin/env python3
"""Add the hard-coded topics below to multiple GitHub repositories."""

from __future__ import annotations

import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

# Edit these values before running the script.
OWNER = "kolosovpetro"
REPOSITORIES = [
    "snyk-security-scan-azure-devops-cicd",
    "trivy-cve-scan-azure-devops-cicd",
    "sonarcloud-azure-devops-cicd",
]
TOPICS = [
    "static-code-analysis",
]

API_ROOT = "https://api.github.com"
API_VERSION = "2022-11-28"


def api_request(url: str, token: str, method: str = "GET", body: bytes | None = None):
    request = Request(
        url,
        data=body,
        method=method,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": API_VERSION,
            "User-Agent": "add-github-repository-topics",
        },
    )
    with urlopen(request, timeout=30) as response:
        return json.load(response)


def main() -> int:
    if not REPOSITORIES or "REPLACE_WITH_REPOSITORY_NAME" in REPOSITORIES:
        print("Edit REPOSITORIES in this script before running it.", file=sys.stderr)
        return 2
    if not TOPICS:
        print("Add at least one topic to TOPICS in this script.", file=sys.stderr)
        return 2

    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print("Set GITHUB_TOKEN in the environment.", file=sys.stderr)
        return 2

    failed = False
    for repository in REPOSITORIES:
        url = f"{API_ROOT}/repos/{OWNER}/{repository}/topics"
        try:
            current = api_request(url, token)
            current_topics = current.get("names", [])
            combined = sorted(set(current_topics).union(TOPICS))
            payload = json.dumps({"names": combined}).encode("utf-8")
            api_request(url, token, method="PUT", body=payload)
            print(f"Topics for {OWNER}/{repository}: {', '.join(combined)}")
        except HTTPError as error:
            details = error.read().decode("utf-8", errors="replace")
            print(
                f"GitHub API error for {OWNER}/{repository} ({error.code}): {details}",
                file=sys.stderr,
            )
            failed = True
        except (URLError, TimeoutError, ValueError) as error:
            print(
                f"Could not update topics for {OWNER}/{repository}: {error}",
                file=sys.stderr,
            )
            failed = True

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
