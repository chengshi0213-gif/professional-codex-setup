---
name: professional-codex-setup
description: 从零审计、配置、验证并复盘专业 Codex 工作台。用于用户要求“配置 Codex”“新手专业化 Codex”“迁移 CLAUDE.md/Cursor/Copilot 规则”“安装工具层插件/skills/MCP”“建立 AGENTS.md、config.toml、验证层、记忆层、安全层”或把 Codex 配置流程打包给小白复用时。默认先只读审计和生成方案；写入、安装、授权、沙箱放宽、生产部署、第三方 skill 安装必须确认。
---

# Professional Codex Setup

## 目标

把首次打开的 Codex 配置成专业工作台：有清晰指令、有运行默认、有工具层、有验证门槛、有记忆沉淀、有安全边界，并且可审计、可备份、可回滚。

## 总原则

- 默认中文输出，除非用户要求其他语言。
- 先检索/查官方文档，再动配置；Codex 版本和配置项会变化。
- 先只读审计，再生成方案；写入前备份。
- 高风险动作必须确认：认证、provider、sandbox/approval 放宽、MCP/plugin 授权、第三方 skill 安装、生产部署、数据库迁移、hooks。
- 不把 `CLAUDE.md` 原样作为 Codex fallback；先抽取可迁移规则再改写。
- 新手默认追求“稳定启动 + 清晰规则 + 可用工具”，不是盲目全开。

## 工作流

### 1. 多源检索

优先查：

- 官方 Codex manual / OpenAI docs。
- `openai/skills`。
- 当前 Codex CLI `doctor`、`features`、`plugin`、`mcp` 输出。
- 高星社区配置仓库和第三方 skill 仓库。

只把社区建议作为候选；最终配置以官方文档和本机测试为准。

### 2. 环境审计

先判断 OS：

- Windows：使用 PowerShell 路径和命令，参考 `references/windows-setup.md`。
- macOS：使用 zsh/bash、`~/.codex`、Homebrew/系统权限检查，参考 `references/macos-setup.md`。
- Linux/WSL：使用 bash、`~/.codex`、发行版包管理器和 sandbox 差异，参考 `references/linux-wsl-setup.md`。

运行只读审计：

```powershell
python <skill-dir>\scripts\codex_setup_audit.py --workspace "<workspace>"
```

Windows 可用包装脚本：

```powershell
powershell -ExecutionPolicy Bypass -File <skill-dir>\scripts\codex_setup_audit.ps1 -Workspace "<workspace>"
```

macOS/Linux 可用包装脚本：

```bash
bash <skill-dir>/scripts/codex_setup_audit.sh --workspace "<workspace>"
```

审计内容：

- OS、shell、Codex home、工作区。
- 全局/项目 `AGENTS.md`、`config.toml`、`CLAUDE.md`、Cursor/Copilot 指令。
- Codex doctor、features、plugins、MCP、skills。
- hooks、memories、sandbox、approval、外部系统授权风险。

### 3. 六层配置

按顺序推进：

1. 指令层：全局和项目 `AGENTS.md`。
2. 运行层：`config.toml` 低风险默认。
3. 工具层：plugins / skills / MCP。
4. 验证层：不同任务类型的质量门槛。
5. 记忆层：知识库、复盘、skill 素材；默认不启用 experimental memories。
6. 安全层：备份、回滚、授权边界、第三方审查。

详细策略见 `references/six-layer-setup.md`。

### 4. 生成和写入

先生成草案，不直接写入：

```powershell
python <skill-dir>\scripts\codex_setup_audit.py --workspace "<workspace>" --generate
```

用户确认后再写入：

```powershell
python <skill-dir>\scripts\codex_setup_audit.py --workspace "<workspace>" --generate --write
```

写入行为：

- 创建或更新全局 `AGENTS.md`。
- 创建或更新项目 `AGENTS.md`。
- 创建 `_knowledge_base/INDEX.md`。
- 如目标文件存在，先生成 `*.bak-YYYYMMDD-HHMMSS`。

脚本不会修改认证、provider、sandbox、approval、plugins、MCP 或 hooks。

### 5. 工具层安装

官方 plugins/skills 可按 `references/tool-layer.md` 分组安装。安装后必须运行：

```powershell
codex doctor --summary
codex plugin list
codex mcp list
```

如果安装后启动出现 invalid skill、auth required 或持续 warning，移除问题插件，转入按需安装清单。

第三方 GitHub skill 不自动安装。先按 `references/third-party-skill-review.md` 审查。

生成插件安装策略：

```powershell
python <skill-dir>\scripts\generate_plugin_strategy.py --profile balanced
```

审查第三方 skill：

```powershell
python <skill-dir>\scripts\review_third_party_skill.py "<path-to-skill>"
```

打包为本地 plugin 骨架：

```powershell
python <skill-dir>\scripts\package_as_plugin.py --output "<output-dir>"
```

该打包脚本只创建本地 plugin 目录，不发布、不安装、不写 marketplace。

### 6. 验证

必须做两类测试：

```powershell
codex doctor --summary
codex exec -C "<workspace>" --sandbox read-only --skip-git-repo-check --strict-config -o "<tmp-output>" "<load-test-prompt>"
```

加载测试应确认：

- Codex 读到全局和项目 `AGENTS.md`。
- 默认中文。
- 会按任务类型验证。
- 不访问未授权外部系统。

### 7. 复盘

把结果写入 `_knowledge_base/`：

- 配置了什么。
- 测试了什么。
- 优化了什么。
- 哪些插件/skills 被移除或按需安装。
- 后续如何回滚。

## 参考资料

- `references/six-layer-setup.md`：六层配置总览。
- `references/agents-templates.md`：跨平台中文 `AGENTS.md` 模板。
- `references/tool-layer.md`：工具层安装与路由。
- `references/validation-layer.md`：验证层质量门槛。
- `references/security-policy.md`：安全层与回滚策略。
- `references/third-party-skill-review.md`：第三方 skill 审查标准。
- `references/plugin-strategy-generator.md`：插件安装策略生成器说明。
- `references/examples-before-after.md`：配置前后对比示例。
- `references/windows-setup.md`：Windows 专项适配。
- `references/macos-setup.md`：macOS 专项适配。
- `references/linux-wsl-setup.md`：Linux/WSL 专项适配。

## 输出格式

最终汇报要包含：

- 已配置。
- 已备份。
- 已验证。
- 已跳过的高风险项。
- 残余 warning / 风险。
- 下一步建议。
