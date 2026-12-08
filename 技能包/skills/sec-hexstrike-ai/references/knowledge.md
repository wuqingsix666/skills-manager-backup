# HexStrike AI：核心知识与原始资料地图

- `hexstrike_mcp.py:267`：FastMCP 构建入口；每个 `@mcp.tool()` 下面的函数才是真实工具签名。
- `hexstrike_mcp.py:3790`：server_health；:3854 list_active_processes；:3969 execute_command。最后一个会执行命令，不能当成无风险状态查询。
- `hexstrike_server.py:9023`：GET /health；:9137 /api/command；:9214 文件列表；:9291 进程列表；后续 terminate/pause/resume 是有状态操作。
- `/api/tools/` 分支：nmap、nuclei、云/IaC、二进制、Web、密码审计与取证的 wrappers。工具选择以实际函数和 schema 为准。
- `hexstrike_server.py:11960-12294`：gdb、radare2、binwalk、checksec、strings、objdump、ghidra 和 pwntools 路由定位。
- README 的 Architecture、Features、API Reference：理解 MCP → HTTP → subprocess 链路；intelligence 工作流的建议需要工具证据确认。
- `hexstrike-ai-mcp.json`：客户端接入范例；`requirements.txt` 仅列 Python 依赖，不是全部底层工具清单。

## 继续查阅

完整固定提交源码和可读资料路径见 [上游文件索引](upstream-index.md)，来源与校验见 [provenance](../upstream/provenance.json)。离线列举、检索、读取与导出方法统一见 [工具调用说明](tool-calls.md)。外部链接、子模块或发行附件若未入档，只有指针，不能视为已镜像。
