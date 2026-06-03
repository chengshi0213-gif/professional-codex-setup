# Publishing

这个仓库可以直接作为 GitHub 开源项目发布。

## 推荐仓库名

`professional-codex-setup`

## 推荐描述

中文 Codex 专业化配置 skill：审计、生成、验证、插件策略、第三方 skill 审查与本地 plugin 打包。

## 推荐 Topics

- codex
- codex-skill
- openai
- agents
- agent-config
- productivity
- chinese
- windows
- macos
- plugin

## 发布前检查

```powershell
python .\tests\quick_validate.py
git status --short
```

## 如果安装了 GitHub CLI

```powershell
gh repo create professional-codex-setup --public --source . --remote origin --push
```

如果已经创建远程仓库：

```powershell
git remote add origin https://github.com/<your-name>/professional-codex-setup.git
git push -u origin main
```

