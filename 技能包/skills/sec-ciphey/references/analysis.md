# Ciphey 独立分析

## 核心与架构

Ciphey 的搜索引擎尝试 decoder 链并对候选做明文/格式检测，适合 Base 编码、hex、Morse 和 Caesar/Vigenère 等古典密码。Rust 重写把 CLI、库与可选 MCP 包装在同一 crate。

Cargo.toml 中 ciphey lib、src/main.rs CLI、src/bin/ciphey-mcp/main.rs MCP 分别有入口；MCP 只在 feature=mcp 构建。并行搜索与格式检测、SQLite cache 是实现细节；MCP worker 不使用 CLI 的用户配置/cache。

## 输入输出

输入为文本/文件、decoder/key、regex/wordlist 等约束；输出候选明文、decoder path、检测说明或 decoded/not_found/timed_out 状态。库返回类型与发布版有差异。

## 运行依赖与版本

快照 Cargo package 0.12.1，README 仍说明 crates.io 0.12.0 的 API/MCP差异；不能把主分支与已发布包等同。需要已构建 Rust 程序；MCP feature 额外引入 rmcp/tokio 等。

## 适用性与限制

明文检测可误判/漏判，不证明找到真正原文。现代强加密并不因“自动 decrypt”标题而普遍可解。CLI 初次运行可写配置/cache，非只读文件工具；MCP 有明确输入、时间、内存与并发限制。

## 原始证据

固定提交：`0e135fc2cff506747c78d77994ec1a6c2a864dbb`。以下路径均相对上游根目录；归档读取方法见技能入口，完整列表见 [upstream-index.md](upstream-index.md)。

- [README.md](https://github.com/bee-san/Ciphey/blob/0e135fc2cff506747c78d77994ec1a6c2a864dbb/README.md)
- [Cargo.toml](https://github.com/bee-san/Ciphey/blob/0e135fc2cff506747c78d77994ec1a6c2a864dbb/Cargo.toml)
- [src/lib.rs](https://github.com/bee-san/Ciphey/blob/0e135fc2cff506747c78d77994ec1a6c2a864dbb/src/lib.rs)
- [src/main.rs](https://github.com/bee-san/Ciphey/blob/0e135fc2cff506747c78d77994ec1a6c2a864dbb/src/main.rs)
- [src/bin/ciphey-mcp/main.rs](https://github.com/bee-san/Ciphey/blob/0e135fc2cff506747c78d77994ec1a6c2a864dbb/src/bin/ciphey-mcp/main.rs)

