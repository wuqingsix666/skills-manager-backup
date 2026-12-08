---
name: sec-ffuf
description: "分析 ffuf 字典、FUZZ 位置、匹配/过滤、校准与结果；用于 Web 模糊测试配置审查和授权内容发现规划。"
---

# ffuf

本技能适配 [ffuf/ffuf](https://github.com/ffuf/ffuf)，依据固定提交 `8d65e0373e5f223530174e5694285af849770078`（2026-10-09 快照）。

Go Web fuzzer 的请求模板、输入组合、匹配与过滤适配，覆盖 URL、header、body、原始请求和多字典输入。

## 工作流

1. 从现有请求明确 FUZZ/自定义关键字的位置、认证上下文和 HTTP 方法，先评估总候选数与副作用。
2. 检查多输入 mode、词表编码和扩展规则，区分路径发现、虚拟主机与参数测试。
3. 用已知正常/不存在响应理解状态码、长度、单词数、行数和时间过滤；记录 auto-calibration 依据。
4. 解析结果时保留输入词、位置、状态、长度、重定向与错误，抽样复核软 404/统一错误页面。

## 按需读取

- 理解架构、适用范围与依赖时读 [analysis.md](references/analysis.md)。
- 做结果判断、选项取舍与误报复核时读 [knowledge.md](references/knowledge.md)。
- 对接实际 CLI/API 时读 [tool-calls.md](references/tool-calls.md)，逐项核对接口证据。
- 完整上游文件导航见 [upstream-index.md](references/upstream-index.md)；离线检索用 `scripts/read_upstream.py`。
- 固定源码归档与校验信息见 [provenance.json](upstream/provenance.json)；本包没有安装或实际运行上游安全工具。

交付应保留输入来源、版本、证据位置、观察与推断、未覆盖项。fuzzer 命中不是漏洞证明。自动校准可能过滤真实差异；递归或笛卡尔积会放大请求量。不要将外部 -input-cmd 命令作为可信数据运行。
