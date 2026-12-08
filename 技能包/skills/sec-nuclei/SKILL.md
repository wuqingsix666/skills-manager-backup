---
name: sec-nuclei
description: "审阅 Nuclei YAML 模板、工作流和配置，解释 JSONL/SARIF 发现及匹配证据；用于模板选型、误报复核和授权扫描规划。"
---

# Nuclei

本技能适配 [projectdiscovery/nuclei](https://github.com/projectdiscovery/nuclei)，依据固定提交 `59dad1b6198f064d8b0626703c1dd338ce0b2e31`（2026-10-09 快照）。

模板化多协议漏洞检测引擎。覆盖 HTTP、DNS、TCP、TLS/SSL、headless、JavaScript、code、file、workflow 等接口，保留模板签名、匹配器、提取器、输出与集成配置知识。

## 工作流

1. 先确定输入格式及模板来源，把引擎 SHA、模板版本和允许的协议共同记录。
2. 逐条检查请求、变量、matchers-condition、extractors、工作流依赖与签名；特别识别 code、headless、OAST、文件读取和 DAST 行为。
3. 按范围、模板 ID/标签、速率和并发制定配置；模板严重等级只用于排序，不能替代业务影响验证。
4. 对已有 JSONL/SARIF 与请求响应证据复核，区分匹配成功、模板错误、网络失败和未覆盖条件，输出可复现的证据定位。

## 按需读取

- 理解架构、适用范围与依赖时读 [analysis.md](references/analysis.md)。
- 做结果判断、选项取舍与误报复核时读 [knowledge.md](references/knowledge.md)。
- 对接实际 CLI/API 时读 [tool-calls.md](references/tool-calls.md)，逐项核对接口证据。
- 完整上游文件导航见 [upstream-index.md](references/upstream-index.md)；离线检索用 `scripts/read_upstream.py`。
- 固定源码归档与校验信息见 [provenance.json](upstream/provenance.json)；本包没有安装或实际运行上游安全工具。

交付应保留输入来源、版本、证据位置、观察与推断、未覆盖项。README 的低误报宣传不构成证明。模板更新、云上传、OAST 与 LLM 可能外发数据；不默认启用。引擎归档不包含整个社区模板仓库。
