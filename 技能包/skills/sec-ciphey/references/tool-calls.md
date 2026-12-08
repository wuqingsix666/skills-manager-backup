# Ciphey 原始工具调用

本文件针对固定提交 `0e135fc2cff506747c78d77994ec1a6c2a864dbb`。以下示例供未来已具备工具的环境使用；本包制作期间未安装或运行上游安全工具。

## CLI 与合成样例
```text
ciphey --help
ciphey -t SGVsbG8=
```
CLI 首次运行可能交互设置并写 ~/.ciphey/config.toml/cache；示例仅用合成文本。参数：`-t` 文本、`-f` 文件、`-d` 自动接受、`-c` 搜索秒数、`-r` regex、`--wordlist` 自定义词表。

## 原生可选 MCP
二进制 `ciphey-mcp` 使用 stdio，只有 `mcp` feature 构建；不是默认 CLI 内置 HTTP 服务。已记录工具：
- `decode`: `{text, timeout_secs?, regex?}`，输出 plaintext/path 与 decoded/not_found/timed_out。
- `decode_with`: `{decoder, text, key?, regex?}`，输出候选与 plaintext 判定。
- `detect_plaintext`: `{text, checkers?, sensitivity?, regex?}`。
- `list_decoders`: 列 decoder、alias 与 key 格式。
示例请求（只含合成数据）：`decode_with({"decoder":"rot13","text":"Uryyb jbeyq"})`。具体客户端 call_tool 封装遵循其 MCP SDK，不把这段表示法当 shell 命令。

## 资源与版本证据
README.md:64–73 CLI；155–240 Rust 库及发布版差异；243–311 MCP schema/限制：输入65536字符、regex1000字符、decode最多30秒，另有内存/并发限制。
Cargo.toml:1–31：0.12.1、lib/bin/feature 入口；完整源码/测试保留实际字段定义，调用前按 tools/list 返回 schema 核对。

## 原始接口保全

本技能 upstream 归档保留该提交纳入版本控制的 CLI、API、GUI、配置、文档和测试源文件；需要完整参数时从 [upstream-index.md](upstream-index.md) 和 read_upstream.py 定位，不用精简示例替代完整原文。子模块、LFS、外部文档与发行资产以 provenance 的覆盖说明为准。

