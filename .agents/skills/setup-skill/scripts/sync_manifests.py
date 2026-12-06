#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.14"
# dependencies = ["pyyaml"]
# ///
"""Sync or check .claude-plugin/plugin.json and README.md skills table."""

import argparse
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[4]
START, END = "<!-- SKILLS:START -->", "<!-- SKILLS:END -->"


def main() -> int:
    """Sync plugin manifest and README skills table, or verify with --check."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    dirs = sorted(
        d
        for d in (ROOT / "skills").iterdir()
        if d.is_dir() and not d.name.startswith(".")
    )

    plugin_path = ROOT / ".claude-plugin" / "plugin.json"
    plugin_raw = plugin_path.read_text(encoding="utf-8")
    plugin = json.loads(plugin_raw)
    plugin["skills"] = [f"./skills/{d.name}" for d in dirs]
    plugin_new = json.dumps(plugin, indent=2) + "\n"

    rows = ["| Skill | Description | Source |", "| --- | --- | --- |"]
    for d in dirs:
        raw_fm, _ = (
            (d / "SKILL.md")
            .read_text(encoding="utf-8")
            .removeprefix("---\n")
            .split("\n---", 1)
        )
        fm = yaml.safe_load(raw_fm)
        desc = fm["description"].replace("|", "\\|").replace("\n", " ")
        upstream = (fm.get("metadata") or {}).get("upstream")
        src = (
            f"[{'/'.join(upstream.split('/')[3:5])}]({upstream})"
            if upstream
            else "Original"
        )
        rows.append(f"| [`{d.name}`](./skills/{d.name}/SKILL.md) | {desc} | {src} |")

    table = "\n".join(rows) if dirs else "_No skills yet._"
    readme_path = ROOT / "README.md"
    readme_raw = readme_path.read_text(encoding="utf-8")
    before, rest = readme_raw.split(START, 1)
    _, after = rest.split(END, 1)
    readme_new = f"{before}{START}\n{table}\n{END}{after}"

    if args.check:
        if plugin_new != plugin_raw or readme_new != readme_raw:
            print(
                "Manifest or README out of sync. Run sync_manifests.py.",
                file=sys.stderr,
            )
            return 1
        print(f"Sync OK ({len(dirs)} skills).")
        return 0

    plugin_path.write_text(plugin_new, encoding="utf-8")
    readme_path.write_text(readme_new, encoding="utf-8")
    print(f"Synced manifest and README for {len(dirs)} skill(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
