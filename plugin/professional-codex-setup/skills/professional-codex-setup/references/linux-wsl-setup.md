# Linux / WSL 适配

## 路径

- Codex home: `~/.codex`
- 全局 AGENTS: `~/.codex/AGENTS.md`
- 全局 config: `~/.codex/config.toml`

## Shell

默认使用 bash/zsh。

常用命令：

- 列文件：`ls`
- 读文件：`cat` / `sed`
- 新建目录：`mkdir -p`
- 搜索：`rg`
- 删除：`rm`，删除前确认目标路径

## WSL 判断

如果运行在 WSL：

- 检查 `uname -a` 是否包含 `Microsoft` / `WSL`。
- Windows 路径和 Linux 路径不要混用。
- 项目在 WSL 内时优先使用 Linux 工具链。
- 需要 Windows 桌面或浏览器 profile 时，说明边界。

## 检查

```bash
command -v codex
codex doctor --summary
codex mcp list
codex plugin list
codex features list
```

## 安全

- 不默认使用 `danger-full-access`。
- 不自动创建 hooks。
- 不自动安装包管理器依赖。
- 不把宿主机敏感目录加入可写范围。
