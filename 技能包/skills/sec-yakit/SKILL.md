---
name: sec-yakit
description: "分析 Yakit GUI 工作流、Yak gRPC 协议、HTTP 历史与 Fuzzer 结果；用于流量审阅、插件接口理解和授权测试规划。"
---

# Yakit

本技能适配 [yaklang/yakit](https://github.com/yaklang/yakit)，依据固定提交 `3a9c86d34e15f9eed32ffa3dafd454a33cf48d11`（2026-10-09 快照）。

Yakit 交互式安全平台的 GUI/协议适配。保留 MITM、HTTP History、Web Fuzzer、插件/Yak 脚本、反连等能力的来源入口；本技能重点是流量、配置、脚本与接口审阅。

## 工作流

1. 区分 Yakit 客户端版本与 Yak 引擎版本，从已有 HTTP 历史、Fuzzer 任务或插件源码定位问题。
2. 按实际 GUI 功能映射 gRPC method 与 message，确认 unary/双向流/服务端流，保留任务 ID 与终止语义。
3. 审阅请求修复、Fuzztag 组合、热加载脚本、过滤器和插件副作用，先计算候选数，不自动执行未知插件。
4. 对历史/任务结果按原始请求、响应、状态、提取值与异常整理证据，明确客户端与引擎边界。

## 按需读取

- 理解架构、适用范围与依赖时读 [analysis.md](references/analysis.md)。
- 做结果判断、选项取舍与误报复核时读 [knowledge.md](references/knowledge.md)。
- 对接实际 CLI/API 时读 [tool-calls.md](references/tool-calls.md)，逐项核对接口证据。
- 完整上游文件导航见 [upstream-index.md](references/upstream-index.md)；离线检索用 `scripts/read_upstream.py`。
- 固定源码归档与校验信息见 [provenance.json](upstream/provenance.json)；本包没有安装或实际运行上游安全工具。

交付应保留输入来源、版本、证据位置、观察与推断、未覆盖项。README 的“百分百替代”属于项目主张，不当作已验证结论。MITM 会改变信任与网络路径；热加载/插件会执行代码。反连、远程控制等完整代码能力保留在上游，但不在入口自动部署。
