# 插件安装策略生成器

## 目标

根据用户的工作流生成插件安装策略，而不是无脑安装所有插件。

## 分组

### 基础开发

- Browser
- Chrome
- Computer Use
- GitHub
- CircleCI
- Sentry
- Codex Security

### 部署

- Vercel
- Render
- Netlify
- Cloudflare 按需安装

### 内容生产

- Canva
- Remotion
- Shutterstock
- fal
- LaTeX

### 办公和数据

- Documents
- Spreadsheets
- Presentations
- Deepnote

### 外部系统

- Notion
- Slack
- Google Drive / Gmail / Google Calendar
- Linear
- Outlook / SharePoint / Teams
- Asana
- Zoom

## 输出策略

分三类：

- `install_now`: 官方、低风险、通用基础能力。
- `install_on_demand`: 需要授权或可能产生启动噪音的插件。
- `skip`: 当前版本已知有兼容问题或用户不需要。

## 安全规则

- 插件安装不等于授权。
- 私有系统使用前确认数据范围。
- 启动时报 invalid skill / auth required 的插件转入 `install_on_demand`。
