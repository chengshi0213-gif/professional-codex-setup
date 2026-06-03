# Windows 适配

## 路径

- Codex home: `%USERPROFILE%\.codex`
- 全局 AGENTS: `%USERPROFILE%\.codex\AGENTS.md`
- 全局 config: `%USERPROFILE%\.codex\config.toml`

## Shell

默认使用 PowerShell。

常用命令：

- 列文件：`Get-ChildItem`
- 读文件：`Get-Content`
- 新建：`New-Item`
- 写入：`Set-Content` / `Out-File`
- 删除：`Remove-Item`

## 检查

```powershell
codex doctor --summary
codex mcp list
codex plugin list
codex features list
```

如果 `codex` app alias 权限异常，优先从 `config.toml` 的 `CODEX_CLI_PATH` 读取真实 `codex.exe`。

## 安全

- 推荐 Windows native sandbox: `[windows] sandbox = "elevated"`。
- 不默认使用 `danger-full-access`。
- 不创建自定义 hooks。
- 不启用 experimental memories。
