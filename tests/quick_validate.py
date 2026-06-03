#!/usr/bin/env python3
"""Fast repository validation for professional-codex-setup."""

from __future__ import annotations

import json
import py_compile
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "professional-codex-setup"
PLUGIN = ROOT / "plugin" / "professional-codex-setup"


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def run(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(args, cwd=ROOT, text=True, capture_output=True, timeout=60)


def main() -> int:
    skill_md = SKILL / "SKILL.md"
    if not skill_md.exists():
        fail("missing skill SKILL.md")

    text = skill_md.read_text(encoding="utf-8")
    if "name: professional-codex-setup" not in text:
        fail("missing skill name frontmatter")
    if "description:" not in text:
        fail("missing skill description frontmatter")

    manifest_path = PLUGIN / ".codex-plugin" / "plugin.json"
    if not manifest_path.exists():
        fail("missing plugin manifest")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("name") != "professional-codex-setup":
        fail("unexpected plugin name")
    if not manifest.get("skills"):
        fail("plugin manifest has no skills")

    scripts = [
        SKILL / "scripts" / "codex_setup_audit.py",
        SKILL / "scripts" / "generate_plugin_strategy.py",
        SKILL / "scripts" / "package_as_plugin.py",
        SKILL / "scripts" / "review_third_party_skill.py",
    ]
    for script in scripts:
        py_compile.compile(str(script), doraise=True)

    strategy = run([sys.executable, str(SKILL / "scripts" / "generate_plugin_strategy.py"), "--profile", "balanced"])
    if strategy.returncode != 0:
        fail(f"plugin strategy failed: {strategy.stderr}")
    json.loads(strategy.stdout)

    review = run([sys.executable, str(SKILL / "scripts" / "review_third_party_skill.py"), str(SKILL)])
    if review.returncode != 0:
        fail(f"third-party skill review failed: {review.stderr}")
    json.loads(review.stdout)

    print("OK: repository validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

