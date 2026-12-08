# GhidraMCP：独立项目分析

[LaurieWired/GhidraMCP](https://github.com/LaurieWired/GhidraMCP/tree/27f316f80139e2d5dec882519a1bdf4aa46ac04c)，固定提交 `27f316f80139e2d5dec882519a1bdf4aa46ac04c`，快照日期 2026-10-09。

GhidraMCP 是 Java Ghidra 插件加 Python MCP bridge。README.md:17-22 列出反编译、自动重命名以及方法/类/导入导出查询；实际 bridge 还包含地址查询、交叉引用、字符串、类型和注释接口。项目最近固定提交为 2025-06，需对新版本 Ghidra 的兼容性单独核验。
Ghidra 插件暴露 HTTP 服务，Python bridge 将工具转换为 MCP stdio 或 SSE。客户端端口与 Ghidra 后端端口不同；默认 Ghidra URL 127.0.0.1:8080，SSE 示例使用 8081。
输入为 Ghidra 已加载 program 中的地址、函数名、分页参数和需要写入的名称/类型/注释；输出多为文本或列表，由 Ghidra 的当前分析状态决定。它不是跨多个数据库的统一 IDA supervisor，不能照搬 IDA 会话参数。
依赖 Ghidra、Python、requests 与 MCP SDK；bridge 脚本头声明 Python >=3.10、requests >=2,<3、mcp >=1.2,<2。构建插件需匹配 Ghidra JAR 与 Maven（README.md:101-113）。源码包不包含 Ghidra 安装和 release 二进制。
适合免费 Ghidra 的 AI 辅助静态逆向，限制是反编译保真度、GUI/program 状态、插件兼容性和弱类型信息。读取二进制不会自动得出可执行原源码。

## 原始证据

本文引用的文件路径均相对于该上游仓库，行号来自固定快照。可读副本位于 `references/upstream/`；未展开的大文件在 ZIP 内。路径与内容可用工具接口页的自带 helper 核验。

## 继续查阅

完整固定提交源码和可读资料路径见 [上游文件索引](upstream-index.md)，来源与校验见 [provenance](../upstream/provenance.json)。离线列举、检索、读取与导出方法统一见 [工具调用说明](tool-calls.md)。外部链接、子模块或发行附件若未入档，只有指针，不能视为已镜像。
