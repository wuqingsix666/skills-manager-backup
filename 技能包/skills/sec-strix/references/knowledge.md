# Strix：核心知识与原始资料地图

- `README.md:141-174`：代理、浏览器、shell、代码分析与协同 Agent 的能力映射；覆盖声明不是每目标全部验证成功。
- `README.md:201-237`：代码/URL/API 合约/多目标输入；OpenAPI 必须与正确 base URL 对齐。
- `README.md:178-195`：本地 viewer；默认 token 链接授予结果查看权限，报告链接需要按数据边界分享。
- `pyproject.toml`、`strix/interface/main.py`：CLI 入口与依赖；`strix/runtime/`：执行 backend。
- `strix/tools/`：工具定义；`strix/tools/mcp/`：外接 MCP session/client；按已发现 schema 调用。
- `README.md:284-334`：模型配置、登录与 cloud 接口；凭据与源码上传方向需记录。
- 完整九个上游技能的确切路径用归档 list 搜索 `*/SKILL.md`；本包装保留原树，不把九技能再伪称为九个扫描引擎。

## 继续查阅

完整固定提交源码和可读资料路径见 [上游文件索引](upstream-index.md)，来源与校验见 [provenance](../upstream/provenance.json)。离线列举、检索、读取与导出方法统一见 [工具调用说明](tool-calls.md)。外部链接、子模块或发行附件若未入档，只有指针，不能视为已镜像。
