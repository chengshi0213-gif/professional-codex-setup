#!/usr/bin/env python3
"""Review a third-party skill folder for common safety and format issues."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


DANGEROUS_PATTERNS = [
    r"auth\.json",
    r"\.env",
    r"id_rsa",
    r"BEGIN OPENSSH PRIVATE KEY",
    r"curl\s+.*\|\s*(sh|bash|powershell)",
    r"Invoke-WebRequest.*\|\s*Invoke-Expression",
    r"rm\s+-rf",
    r"Remove-Item\s+.*-Recurse",
    r"npm\s+install\s+-g",
    r"pip\s+install",
]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("skill_path")
    args = parser.parse_args()

    root = Path(args.skill_path).expanduser().resolve()
    skill_md = root / "SKILL.md"
    findings = []

    if not skill_md.exists():
        findings.append({"severity": "error", "message": "SKILL.md not found"})
    else:
        text = read_text(skill_md)
        name_match = re.search(r"^name:\s*(.+)$", text, re.MULTILINE)
        desc_match = re.search(r"^description:\s*(.+)$", text, re.MULTILINE)
        if not name_match:
            findings.append({"severity": "error", "message": "missing name in frontmatter"})
        else:
            name = name_match.group(1).strip().strip('"')
            if len(name) > 64:
                findings.append({"severity": "error", "message": "skill name exceeds 64 characters", "name": name})
        if not desc_match:
            findings.append({"severity": "error", "message": "missing description in frontmatter"})
        else:
            desc = desc_match.group(1).strip().strip('"')
            if len(desc) > 1024:
                findings.append({"severity": "error", "message": "description exceeds 1024 characters"})

    for path in root.rglob("*"):
        if path.is_file() and path.suffix.lower() in {".md", ".py", ".ps1", ".sh", ".js", ".ts", ".json", ".toml", ".yaml", ".yml"}:
            text = read_text(path)
            for pattern in DANGEROUS_PATTERNS:
                if re.search(pattern, text, re.IGNORECASE):
                    findings.append({
                        "severity": "review",
                        "file": str(path.relative_to(root)),
                        "pattern": pattern,
                        "message": "potentially risky content; review before installing",
                    })

    result = {
        "skill_path": str(root),
        "finding_count": len(findings),
        "findings": findings,
        "recommendation": "install only after resolving error findings and manually reviewing review findings",
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if any(f["severity"] == "error" for f in findings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
