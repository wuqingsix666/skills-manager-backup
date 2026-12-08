# IDA Pro MCP：核心知识与原始资料地图

- `README.md:181-205`：SSE 与 headless/stdio 传输路线。
- `README.md:216-257`：supervisor、会话复用、四种 mode、max-workers、database 约束；`database` 必须是 idb_open 返回或 idb_list 展示的 ID。
- `README.md:247-251`：idb_open、idb_list、idb_close、idb_save、server_health 的语义。
- `skills/idapython/`：完整 IDAPython 知识与 API 参考；按 ida_funcs、ida_bytes、ida_typeinf 等目标模块定位，不全量载入。
- `src/ida_pro_mcp/`：MCP CLI、installer、supervisor 与 IDA 侧实现；`pyproject.toml:42-44` 声明真实可执行入口。
- `.codex-plugin/mcp.json`：客户端配置信息；具体字段以快照为准。
- `README.md:167-179`：数值换算、混淆和库函数识别的模型限制；结论需回到地址、字节及控制流证据。

## 继续查阅

完整固定提交源码和可读资料路径见 [上游文件索引](upstream-index.md)，来源与校验见 [provenance](../upstream/provenance.json)。离线列举、检索、读取与导出方法统一见 [工具调用说明](tool-calls.md)。外部链接、子模块或发行附件若未入档，只有指针，不能视为已镜像。
