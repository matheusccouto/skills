#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.14"
# dependencies = ["httpx", "pyyaml"]
# ///
"""Check upstream GitHub commits for imported skills."""

import argparse
import json
import os
import re
from itertools import takewhile
from pathlib import Path
from typing import Any

import httpx
import yaml

SKILLS_DIR = Path(__file__).resolve().parents[4] / "skills"
UPSTREAM_RE = re.compile(
    r"https://github\.com/([^/]+/[^/]+)/tree/([0-9a-fA-F]{40})/(.+?)/?"
)
SHORT_SHA, HTTP_TIMEOUT = 8, 15


def _check_skill(
    client: httpx.Client, name: str, upstream: str, *, diff: bool
) -> dict[str, Any]:
    match = UPSTREAM_RE.fullmatch(upstream.strip())
    if match is None:
        msg = f"Invalid metadata.upstream for {name}: {upstream}"
        raise ValueError(msg)
    repo, commit, path = match.groups()
    commits = (
        client.get(f"/repos/{repo}/commits", params={"path": path, "per_page": 10})
        .raise_for_status()
        .json()
    )
    latest = commits[0]["sha"]
    entry: dict[str, Any] = {
        "skill": name,
        "status": "up-to-date" if latest == commit else "behind",
        "local_commit": commit,
        "latest_commit": latest,
        "new_commits": [
            {
                "sha": c["sha"][:SHORT_SHA],
                "date": c["commit"]["committer"]["date"],
                "message": c["commit"]["message"].splitlines()[0],
            }
            for c in takewhile(lambda c: c["sha"] != commit, commits)
        ],
    }
    if latest != commit:
        entry["compare_url"] = f"https://github.com/{repo}/compare/{commit}...{latest}"
        if diff:
            prefix = f"{path.rstrip('/')}/"
            files = (
                client.get(f"/repos/{repo}/compare/{commit}...{latest}")
                .raise_for_status()
                .json()["files"]
            )
            entry["files"] = [
                {
                    "filename": f["filename"],
                    "status": f["status"],
                    "patch": f.get("patch", ""),
                }
                for f in files
                if f["filename"] == path or f["filename"].startswith(prefix)
            ]
    return entry


def main() -> None:
    """Check imported skills against upstream GitHub commits."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill")
    parser.add_argument("--diff", action="store_true")
    args = parser.parse_args()

    headers = {"Accept": "application/vnd.github+json", "User-Agent": "skills"}
    if token := os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"

    dirs = (
        [SKILLS_DIR / args.skill]
        if args.skill
        else sorted(
            d for d in SKILLS_DIR.iterdir() if d.is_dir() and not d.name.startswith(".")
        )
    )
    results: list[dict[str, Any]] = []
    with httpx.Client(
        base_url="https://api.github.com", headers=headers, timeout=HTTP_TIMEOUT
    ) as client:
        for d in dirs:
            raw_fm, _ = (
                (d / "SKILL.md")
                .read_text(encoding="utf-8")
                .removeprefix("---\n")
                .split("\n---", 1)
            )
            if upstream := (yaml.safe_load(raw_fm).get("metadata") or {}).get(
                "upstream"
            ):
                results.append(_check_skill(client, d.name, upstream, diff=args.diff))

    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
