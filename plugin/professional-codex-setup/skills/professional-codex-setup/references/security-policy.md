# 安全策略

## 默认禁止

- 改认证、provider、token。
- 放宽 sandbox / approval。
- `danger-full-access`。
- `--dangerously-bypass-approvals-and-sandbox`。
- `--dangerously-bypass-hook-trust`。
- 自动启用 memories / Chronicle。
- 自动安装第三方 skill。
- 自动生产部署、数据库迁移、删除数据。

## 备份

修改前备份：

- `~/.codex/config.toml`
- `~/.codex/AGENTS.md`
- 项目 `AGENTS.md`
- 项目 `.codex/config.toml`

备份命名：

```text
<file>.bak-YYYYMMDD-HHMMSS
```

## 外部系统

插件安装不等于授权。访问 Slack、Google、Notion、Linear、Figma、Vercel、数据库等系统前：

1. 说明任务需要。
2. 说明数据范围。
3. 用户授权。
4. 写操作再次确认。

## Hooks

默认不创建 hooks。若用户要求：

- 只用短小可审计脚本。
- 不上传数据。
- 不绕过审批。
- 不使用 dangerous hook bypass。
