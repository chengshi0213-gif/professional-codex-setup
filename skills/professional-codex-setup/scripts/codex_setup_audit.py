#!/usr/bin/env python3
"""Audit and optionally generate beginner-friendly professional Codex setup files.

This script is intentionally conservative:
- It does not change config.toml, auth, providers, plugins, MCP, hooks, or sandbox.
- With --write it only writes AGENTS.md files and _knowledge_base/INDEX.md.
- Existing files are backed up first.
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import sys
import shutil
import subprocess
import re
from datetime import datetime
from pathlib import Path


def timestamp() -> str:
    return datetime.now().strftime("%Y%m%d-%H%M%S")


def file_summary(path: Path) -> dict:
    if not path.exists():
        return {"path": str(path), "exists": False}
    return {
        "path": str(path),
        "exists": True,
        "size": path.stat().st_size,
        "mtime": datetime.fromtimestamp(path.stat().st_mtime).isoformat(timespec="seconds"),
    }


def run_cmd(args: list[str]) -> dict:
    try:
        completed = subprocess.run(args, capture_output=True, timeout=60)
        stdout = completed.stdout.decode("utf-8", errors="replace").strip()
        stderr = completed.stderr.decode("utf-8", errors="replace").strip()
        return {
            "ok": completed.returncode == 0,
            "returncode": completed.returncode,
            "stdout": stdout[:4000],
            "stderr": stderr[:4000],
        }
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": str(exc)}


def find_codex_bin(codex_home: Path, explicit: str | None) -> str | None:
    if explicit:
        return explicit
    if os.environ.get("CODEX_CLI_PATH"):
        return os.environ["CODEX_CLI_PATH"]
    config = codex_home / "config.toml"
    if config.exists():
        try:
            text = config.read_text(encoding="utf-8", errors="ignore")
            match = re.search(r"CODEX_CLI_PATH\s*=\s*['\"]([^'\"]+)['\"]", text)
            if match:
                return match.group(1)
        except OSError:
            pass
    found = shutil.which("codex")
    return found


def detect_codex_home(explicit: str | None) -> Path:
    if explicit:
        return Path(explicit).expanduser()
    if os.environ.get("CODEX_HOME"):
        return Path(os.environ["CODEX_HOME"]).expanduser()
    return Path.home() / ".codex"


def global_agents_template(os_name: str) -> str:
    is_windows = os_name.lower().startswith("windows")
    env_section = (
        "## Windows 环境\n\n"
        "- 文件操作优先使用 PowerShell 原生命令。\n"
        "- 列文件用 `Get-ChildItem`，读文件用 `Get-Content`，新建文件用 `New-Item`，删除文件用 `Remove-Item`。\n"
        "- 避免用 `touch`、裸 `ls` 等 Unix 习惯命令做文件操作。\n"
        "- 文本文件统一使用 UTF-8。\n"
        if is_windows
        else
        "## Shell 环境\n\n"
        "- 文件操作使用当前系统的原生命令。\n"
        "- macOS/Linux 优先使用 POSIX shell；搜索文件优先用 `rg`。\n"
        "- 删除、移动、批量写入前确认目标路径。\n"
        "- 文本文件统一使用 UTF-8。\n"
    )
    return f"""# 个人 Codex 工作规则

这些规则适用于本机所有 Codex 会话。项目或子目录中的 `AGENTS.md` 可以补充更具体的规则。

## 语言与沟通

- 默认使用中文回复，除非用户明确要求其他语言。
- 回答结论先行，说明改了什么、验证了什么、还有什么风险。
- 如果验证失败、无法运行或没有运行，不要声称任务已完成。

{env_section}
## 编程原则

- 需求有歧义时，先列出关键假设并询问。
- 多种实现路径并存时，主动说明复杂度、风险、验证成本和维护影响。
- 用解决问题所需的最少代码，不写投机性功能。
- 外科手术式修改，只改能追溯到用户目标的部分。
- 不引入当前任务不需要的抽象、接口、设计模式或依赖。
- 开始编码前定义可验证完成标准。

## 验证规则

- 修改代码后运行当前项目最相关的验证命令。
- Python 项目如有 `check.py`，优先运行 `python check.py`。
- Node/前端项目先读取 `package.json` 和 lockfile，不猜包管理器。
- 前端 UI 改动要做浏览器或截图验证。
- 验证失败且与本次改动有关时，先修复再汇报完成。
- 无法验证时说明原因、风险和下一步。

## 安全边界

- 不写入、提交、打印密钥、令牌、凭证、`.env` 内容。
- 不执行破坏性 git 操作，除非用户明确要求。
- 新增生产依赖、执行迁移、生产部署、放宽权限、批量删除或移动文件前先确认。
- 使用外部系统插件或 MCP 前，先确认任务需要和数据范围。
- 第三方 skill、脚本或包不能无审查批量安装。

## 经验沉淀

- 发现可复用流程时，先记录为简短经验，再判断是否应做成 skill。
- 常驻 `AGENTS.md` 只放每次都值得加载的规则。
- 长模板、脚本、专项工作流和案例应放进 skill 或知识库。
"""


def workspace_agents_template() -> str:
    return """# Codex Workspace 工作区规则

这个工作区用于 Codex 配置、调研、经验沉淀、skill 设计和本地文档产物。

## 工作区结构

- 调研笔记保存到 `_knowledge_base/`。
- 调研文件命名使用 `research-<主题>-<YYYYMMDD>.md`。
- 配置方案、复盘和 skill 草案也保存到 `_knowledge_base/`。

## 配置流程

- 配置前先检查 `config.toml`、全局 `AGENTS.md`、项目 `AGENTS.md`、skills、plugins、MCP。
- 修改全局 Codex 文件前，如果目标文件已存在，先创建时间戳备份。
- 不主动修改认证、provider、sandbox、approval、plugin、MCP、hooks，除非用户明确要求。
- 修改 `AGENTS.md` 后，新开 Codex 会话验证加载。

## 六层沉淀

- 指令层：AGENTS.md。
- 运行层：config.toml 低风险建议。
- 工具层：plugins / skills / MCP。
- 验证层：任务类型质量门槛。
- 记忆层：_knowledge_base / 复盘 / skill 素材。
- 安全层：备份、回滚、授权边界、第三方审查。

## 安全

- 已安装外部系统插件不等于已授权；授权必须按具体任务逐个确认。
- 第三方 GitHub skill 先进入候选清单，审查通过后再安装。
"""


def backup(path: Path) -> Path | None:
    if not path.exists():
        return None
    backup_path = path.with_name(path.name + f".bak-{timestamp()}")
    shutil.copy2(path, backup_path)
    return backup_path


def write_text_with_backup(path: Path, content: str) -> dict:
    path.parent.mkdir(parents=True, exist_ok=True)
    backup_path = backup(path)
    path.write_text(content, encoding="utf-8", newline="\n")
    return {"path": str(path), "backup": str(backup_path) if backup_path else None}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--codex-home", default=None)
    parser.add_argument("--codex-bin", default=None)
    parser.add_argument("--workspace", default=os.getcwd())
    parser.add_argument("--generate", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()

    codex_home = detect_codex_home(args.codex_home)
    workspace = Path(args.workspace).expanduser().resolve()
    os_name = platform.system() or platform.platform()
    codex_bin = find_codex_bin(codex_home, args.codex_bin)

    report: dict = {
        "os": os_name,
        "codex_home": str(codex_home),
        "codex_bin": codex_bin,
        "workspace": str(workspace),
        "files": {
            "config": file_summary(codex_home / "config.toml"),
            "global_agents": file_summary(codex_home / "AGENTS.md"),
            "global_agents_override": file_summary(codex_home / "AGENTS.override.md"),
            "workspace_agents": file_summary(workspace / "AGENTS.md"),
            "workspace_claude": file_summary(workspace / "CLAUDE.md"),
            "cursor_rules": file_summary(workspace / ".cursor" / "rules"),
            "copilot_instructions": file_summary(workspace / ".github" / "copilot-instructions.md"),
        },
        "codex": {},
    }

    if codex_bin:
        report["codex"] = {
            "doctor": run_cmd([codex_bin, "doctor", "--summary"]),
            "mcp": run_cmd([codex_bin, "mcp", "list"]),
            "plugins": run_cmd([codex_bin, "plugin", "list"]),
            "features": run_cmd([codex_bin, "features", "list"]),
        }
    else:
        report["codex"] = {"error": "codex executable not found; pass --codex-bin"}

    if args.generate:
        report["generated"] = {
            "global_agents": global_agents_template(os_name),
            "workspace_agents": workspace_agents_template(),
            "knowledge_index": "# Knowledge Base Index\n\n- `codex-setup.md`: Codex 配置记录。\n",
        }

    if args.write:
        if not args.generate:
            report["error"] = "--write requires --generate"
            print(json.dumps(report, ensure_ascii=False, indent=2))
            return 2
        writes = []
        writes.append(write_text_with_backup(codex_home / "AGENTS.md", report["generated"]["global_agents"]))
        writes.append(write_text_with_backup(workspace / "AGENTS.md", report["generated"]["workspace_agents"]))
        writes.append(write_text_with_backup(workspace / "_knowledge_base" / "INDEX.md", report["generated"]["knowledge_index"]))
        report["writes"] = writes

    output = json.dumps(report, ensure_ascii=False, indent=2)
    try:
        print(output)
    except UnicodeEncodeError:
        sys.stdout.buffer.write(output.encode("utf-8", errors="backslashreplace"))
        sys.stdout.buffer.write(b"\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
