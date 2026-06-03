# Security Policy

## 默认安全边界

本项目默认不处理或不自动修改以下内容：

- API key、token、cookie、SSH key。
- `.env`、`auth.json`、私有凭据文件。
- provider、auth、sandbox、approval。
- hooks、MCP 授权、外部系统授权。
- 生产部署和数据库迁移。

## 报告问题

如果发现脚本可能泄露敏感信息、误删文件、越权修改配置，建议提交 issue，并附上：

- 操作系统。
- Codex 版本。
- 执行命令。
- 脱敏后的输出。
- 预期行为和实际行为。

