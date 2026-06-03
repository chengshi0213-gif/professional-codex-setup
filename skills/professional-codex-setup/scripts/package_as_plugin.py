#!/usr/bin/env python3
"""Package this skill as a local Codex plugin skeleton.

This script creates a plugin folder that contains this skill. It does not install,
publish, or add marketplace entries.
"""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path


def copytree(src: Path, dst: Path) -> None:
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, help="Directory where the plugin folder will be created")
    parser.add_argument("--name", default="professional-codex-setup")
    args = parser.parse_args()

    skill_root = Path(__file__).resolve().parents[1]
    out_parent = Path(args.output).expanduser().resolve()
    plugin_root = out_parent / args.name
    plugin_meta = plugin_root / ".codex-plugin"
    plugin_skills = plugin_root / "skills" / skill_root.name

    if plugin_root.exists():
        shutil.rmtree(plugin_root)
    plugin_meta.mkdir(parents=True)
    plugin_skills.parent.mkdir(parents=True)
    copytree(skill_root, plugin_skills)

    manifest = {
        "name": args.name,
        "version": "0.1.0",
        "description": "Safe cross-platform setup workflow for professional Codex workspaces.",
        "skills": [{"path": f"skills/{skill_root.name}"}],
    }
    (plugin_meta / "plugin.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    print(json.dumps({
        "plugin_root": str(plugin_root),
        "manifest": str(plugin_meta / "plugin.json"),
        "note": "Local plugin skeleton created. Validate with Codex plugin tooling before distribution.",
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
