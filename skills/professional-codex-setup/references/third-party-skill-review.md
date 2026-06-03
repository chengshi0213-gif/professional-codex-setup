# 第三方 Skill 审查

## 候选来源

- 高星或活跃 GitHub 仓库。
- README 清楚。
- 有 LICENSE。
- 最近维护。

## 检查 `SKILL.md`

- `name` 不超过 64 字符。
- `description` 不超过 1024 字符。
- description 不过度泛化。
- 不要求绕过审批或读取敏感文件。

## 检查脚本

拒绝或要求用户确认：

- 读取 `auth.json`、`.env`、SSH key、token。
- 上传文件或调用未知 URL。
- 自动安装 npm/pip 包。
- 递归删除、移动、覆盖。
- 写入系统目录。

## 安装流程

1. 下载到临时目录。
2. 读 `SKILL.md` 和 scripts。
3. 运行 validator。
4. 只读试跑。
5. 记录到知识库。
6. 用户确认后安装到 `$CODEX_HOME/skills`。
