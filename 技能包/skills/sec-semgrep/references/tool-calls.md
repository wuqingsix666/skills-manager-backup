# Semgrep 原始工具调用

本文件针对固定提交 `38a67a7eaf724fc266bf96e5705742bff8589775`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## 原生 CLI
```text
semgrep --version
semgrep scan --help
semgrep scan --config E:/rules/audit.yml --metrics=off --json E:/source/project
```
最后一项读取本地源码和规则并写 JSON 到 stdout；不执行目标代码。真实源码与规则必须存在。`semgrep ci` 可能使用平台配置，`--autofix` 会改文件，不作为默认审查示例。

## 原生 MCP
入口 `semgrep mcp`，帮助 `semgrep mcp --help`；传输/身份以实际 schema 为准。
已由源码核验：`semgrep_scan(code_files: list[CodePath])` 需要本地绝对路径；`semgrep_scan_with_custom_rule(code_files: list[CodeFile], rule: str)` 接受 path/content 和规则文本。`semgrep_scan_remote` 用于 hosted 模式；tools/list 可能根据 transport 删除部分工具。不要假设 schema 查询纯离线，semgrep_rule_schema 实现会请求服务。

## 证据
README.md:49 起 CE 限制；121–124 CLI例；142 MCP；193–199 metrics。
cli/src/semgrep/mcp/README.md:123–142 服务参数，350–382 remote 客户端例。
cli/src/semgrep/mcp/server.py:517–536 schema网络请求；789–813 custom rule；1151–1175 local scan；1433起 transport 裁剪。

## 原始接口保全

本技能 upstream 归档保留该提交纳入版本控制的 CLI、API、GUI、配置、文档和测试源文件；需要完整参数时从 [upstream-index.md](upstream-index.md) 和 read_upstream.py 定位，不用精简示例替代完整原文。子模块、LFS、外部文档与发行资产以 provenance 的覆盖说明为准。

