#!/usr/bin/env python3
"""Delete multiple repositories owned by kolosovpetro via the GitHub API.

Without --confirm, this script only prints the repositories that would be deleted.
"""

from __future__ import annotations

import argparse
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

OWNER = "kolosovpetro"
API_ROOT = "https://api.github.com"


def delete_repositories(repositories: list[str], token: str, confirm: bool) -> int:
    if not confirm:
        print("Dry run. These repositories would be deleted:")
        for name in repositories:
            print(f"  {OWNER}/{name}")
        print("Pass --confirm to permanently delete them.")
        return 0

    failed = False
    for name in repositories:
        url = f"{API_ROOT}/repos/{OWNER}/{name}"
        request = Request(
            url,
            method="DELETE",
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {token}",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "delete-github-repositories",
            },
        )
        try:
            with urlopen(request, timeout=30):
                print(f"Deleted {OWNER}/{name}")
        except HTTPError as error:
            details = error.read().decode("utf-8", errors="replace")
            print(
                f"Failed to delete {OWNER}/{name} ({error.code}): {details}",
                file=sys.stderr,
            )
            failed = True
        except (URLError, TimeoutError) as error:
            print(f"Failed to delete {OWNER}/{name}: {error}", file=sys.stderr)
            failed = True
    return 1 if failed else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    repositories = [
        "azdo-storage-config-terraform-library",
        "OnThePolynomialApproximationNew",
        "azdo-pipelines-triggers",
        "BinomialCoefficientsPolynomialForms",
    ]
    parser.add_argument(
        "--confirm",
        action="store_true",
        help="perform the permanent deletions (without this flag, only preview)",
    )
    args = parser.parse_args()

    invalid = [name for name in repositories if "/" in name or not name.strip()]
    if invalid:
        parser.error("pass repository names only, without an owner prefix")

    token = os.environ.get("GITHUB_TOKEN")
    if args.confirm and not token:
        parser.error("GITHUB_TOKEN must be set when using --confirm")

    return delete_repositories(repositories, token or "", args.confirm)


if __name__ == "__main__":
    raise SystemExit(main())
