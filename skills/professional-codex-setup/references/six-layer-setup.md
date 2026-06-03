# 六层配置总览

## 1. 指令层

配置：

- 全局 `~/.codex/AGENTS.md`
- 项目 `AGENTS.md`
- 必要时的子目录 `AGENTS.md`

内容：

- 语言和沟通。
- OS/shell。
- 编程原则。
- 验证规则。
- 安全边界。
- 经验沉淀。

## 2. 运行层

低风险默认：

```toml
project_doc_fallback_filenames = ["AGENT.md", ".agents.md"]
project_doc_max_bytes = 65536
web_search = "cached"
model_reasoning_effort = "high"
```

默认不改：

- `model`
- provider / auth
- sandbox / approval
- notify
- experimental features

## 3. 工具层

安装官方 plugins / curated skills / MCP。安装后必须验证启动稳定。

原则：

- 官方优先。
- 私有系统按任务授权。
- 第三方 skill 先审查。
- 有启动错误的插件转入按需安装。

## 4. 验证层

按任务类型配置质量门槛：

- Python
- Node / frontend
- API / backend
- GitHub / CI
- data / spreadsheets
- docs / PDF / PPT
- deploy
- security

## 5. 记忆层

默认使用文件型知识库：

```text
_knowledge_base/
  INDEX.md
  research-*.md
  codex-*-layer-*.md
  retrospective-*.md
```

默认不启用 experimental memories。

## 6. 安全层

必须包含：

- 备份。
- 回滚。
- 外部系统授权边界。
- 第三方 skill 审查。
- hooks 策略。
- 高风险操作确认。
