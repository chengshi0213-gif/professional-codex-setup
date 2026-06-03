# 验证层

## 总原则

- 开始前定义完成标准。
- 修改后运行相关验证。
- 验证失败不汇报完成。
- 无法验证时说明原因、风险和下一步。

## 路由

- Python：`python check.py` -> `pytest` -> 项目脚本。
- Node/前端：读 `package.json` 和 lockfile，再运行 lint/typecheck/test/build。
- React/网页 UI：启动页面，Browser/Playwright 检查桌面和移动视口。
- API/后端：正常路径、错误路径、边界输入、权限。
- GitHub/CI：查看 check 和日志，不凭猜测修。
- 数据/表格：公式、汇总口径、空值、异常值、格式。
- 文档/PDF/PPT：渲染检查分页、中文、图片、表格。
- 部署：先本地 build，生产发布前确认。
- 安全：密钥、权限、输入校验、日志泄露、依赖风险。

## 汇报模板

```text
已完成：
- ...

已验证：
- ...

未验证：
- 原因：
- 风险：
```
