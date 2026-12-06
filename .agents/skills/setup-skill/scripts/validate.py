#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.14"
# dependencies = ["pyyaml"]
# ///
"""Validate skills frontmatter, links, and required files."""

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[4]
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
UPSTREAM_RE = re.compile(r"https://github\.com/[^/]+/[^/]+/tree/[0-9a-fA-F]{40}/.+")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
CODE_RE = re.compile(r"```.*?```", flags=re.DOTALL)
MAX_NAME, MAX_DESC, MAX_COMPAT = 64, 1024, 500


def _validate_skill(entry: Path, label: str) -> None:
    raw = (entry / "SKILL.md").read_text(encoding="utf-8")
    raw_fm, body = raw.removeprefix("---\n").split("\n---", 1)
    fm = yaml.safe_load(raw_fm)
    name, desc = fm["name"], fm["description"]

    if name != entry.name or not NAME_RE.match(name) or len(name) > MAX_NAME:
        msg = f"[{label}/{entry.name}] Invalid name: {name!r}"
        raise ValueError(msg)
    if not desc or len(desc) > MAX_DESC:
        msg = f"[{label}/{entry.name}] Invalid description"
        raise ValueError(msg)
    if (compat := fm.get("compatibility")) and len(compat) > MAX_COMPAT:
        msg = f"[{label}/{entry.name}] Compatibility exceeds {MAX_COMPAT} chars"
        raise ValueError(msg)
    if label == "skills" and not (entry / "agents" / "openai.yaml").is_file():
        msg = f"[{label}/{entry.name}] Missing agents/openai.yaml"
        raise ValueError(msg)
    if (upstream := (fm.get("metadata") or {}).get("upstream")) and not (
        UPSTREAM_RE.fullmatch(upstream)
    ):
        msg = f"[{label}/{entry.name}] Invalid metadata.upstream: {upstream!r}"
        raise ValueError(msg)

    for match in LINK_RE.finditer(CODE_RE.sub("", body)):
        target = match.group(1).strip()
        if target and not target.startswith(("#", "http://", "https://", "mailto:")):
            rel = target.split("#", 1)[0]
            if rel and not (entry / rel).resolve().exists():
                msg = f"[{label}/{entry.name}] Broken link: {target}"
                raise FileNotFoundError(msg)


def main() -> None:
    """Validate all skills in skills/ and .agents/skills/."""
    counts = {}
    for label in ("skills", ".agents/skills"):
        entries = sorted(
            d
            for d in (ROOT / label).iterdir()
            if d.is_dir() and not d.name.startswith(".")
        )
        for entry in entries:
            _validate_skill(entry, label)
        counts[label] = len(entries)
    print(
        f"Validation passed: {counts['skills']} installable, "
        f"{counts['.agents/skills']} repo skill(s)."
    )


if __name__ == "__main__":
    main()
