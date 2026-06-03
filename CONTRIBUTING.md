# Contributing

欢迎提交改进，尤其是：

- macOS / Linux 实机验证结果。
- 更稳妥的插件安装策略。
- 第三方 skill 审查规则。
- 新手可理解的前后对比示例。
- Codex 新版本配置变化。

## 基本原则

- 默认中文内容。
- 优先官方文档和本机验证，不把社区经验直接当结论。
- 不提交密钥、令牌、个人路径、授权文件。
- 不默认放宽 sandbox、approval、provider 或外部系统授权。
- 脚本默认只读，写入动作必须显式参数触发。

## 提交前检查

```powershell
python .\tests\quick_validate.py
```

