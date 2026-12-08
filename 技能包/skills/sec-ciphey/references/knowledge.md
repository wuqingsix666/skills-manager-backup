# Ciphey 知识与判断规则

## 核心概念

- 多层解码搜索是探索变换链，明文检测决定停止条件，不是数学真实性证明。
- regex/crib 对短文、非英语或 flag 比默认英语检测更可靠。
- master 的 perform_cracking 返回 Result<Option<DecoderResult>, CipheyError>，README 描述 0.12.0 返回 Option。
- 库 Config 在进程内全局生效，首次配置会影响后续调用；并发服务不能假设逐请求独立。

## 决策规则

- 已知 decoder 用 decode_with，未知才用 decode 搜索。
- 候选结果保留路径与条件，不只摘最后一行。
- 部署 MCP 前查实际 feature/版本，不因普通 CLI 可用就宣称服务存在。

## 本地上游地图

- [README.md](https://github.com/bee-san/Ciphey/blob/0e135fc2cff506747c78d77994ec1a6c2a864dbb/README.md)
- [Cargo.toml](https://github.com/bee-san/Ciphey/blob/0e135fc2cff506747c78d77994ec1a6c2a864dbb/Cargo.toml)
- [src/lib.rs](https://github.com/bee-san/Ciphey/blob/0e135fc2cff506747c78d77994ec1a6c2a864dbb/src/lib.rs)
- [src/main.rs](https://github.com/bee-san/Ciphey/blob/0e135fc2cff506747c78d77994ec1a6c2a864dbb/src/main.rs)
- [src/bin/ciphey-mcp/main.rs](https://github.com/bee-san/Ciphey/blob/0e135fc2cff506747c78d77994ec1a6c2a864dbb/src/bin/ciphey-mcp/main.rs)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件仍可通过 scripts/read_upstream.py 从本技能 upstream 归档按路径读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

