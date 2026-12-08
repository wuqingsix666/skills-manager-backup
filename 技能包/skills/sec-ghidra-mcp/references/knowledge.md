# GhidraMCP：核心知识与原始资料地图

- `bridge_mcp_ghidra.py:26-59`：safe_get/safe_post 连接与错误处理，是定位连接问题的起点。
- `bridge_mcp_ghidra.py:61-140`：methods/classes/imports/exports/data/namespaces 搜索与重命名。
- `bridge_mcp_ghidra.py:151-186`：按地址查函数、当前地址、按地址反编译和反汇编。
- `bridge_mcp_ghidra.py:193-221`：注释、函数名、prototype、local variable type；这些是数据库写操作。
- `bridge_mcp_ghidra.py:228-273`：xrefs 与字符串分页查询，适合从导入/字符串向业务函数追踪。
- `README.md:53-99`：Claude、Cline/SSE、5ire 接入；客户端配置与 Ghidra 插件端口分别核验。
- `README.md:101-119` 与 `src/`、`pom.xml`：Java 插件构建结构，构建需要版本一致的 JAR。

## 继续查阅

完整固定提交源码和可读资料路径见 [上游文件索引](upstream-index.md)，来源与校验见 [provenance](../upstream/provenance.json)。离线列举、检索、读取与导出方法统一见 [工具调用说明](tool-calls.md)。外部链接、子模块或发行附件若未入档，只有指针，不能视为已镜像。
