# macOS 适配

## 路径

- Codex home: `~/.codex`
- 全局 AGENTS: `~/.codex/AGENTS.md`
- 全局 config: `~/.codex/config.toml`

## Shell

默认使用 zsh/bash。

常用命令：

- 列文件：`ls`
- 读文件：`cat` / `sed`
- 新建目录：`mkdir -p`
- 搜索：`rg`
- 删除：`rm`，删除前确认目标路径

## 检查

```bash
command -v codex
codex doctor --summary
codex mcp list
codex plugin list
codex features list
```

如缺少基础工具：

```bash
command -v git
command -v rg
```

可建议用户用 Homebrew 安装缺失工具，但不要自动安装：

```bash
brew install git ripgrep
```

## Memories / Chronicle

- `memories` 仍是 experimental，默认不启用。
- Chronicle 是 macOS 研究预览，需要 Screen Recording 和 Accessibility 权限。
- 不为小白默认启用 Chronicle。
- 如用户明确要启用，先说明隐私、prompt injection、速率消耗和本地未加密 memory 风险。

## 安全

- 不自动请求系统隐私权限。
- 不自动登录外部系统。
- 不自动安装第三方 skill。
- 不默认启用 hooks。
