---
name: sec-mitmproxy
description: "分析 mitmproxy flow、代理选项和 addon 生命周期，映射 mitmproxy/mitmdump/mitmweb 接口；用于 HTTP/TLS 流量诊断与本地离线审阅。"
---

# mitmproxy

本技能适配 [mitmproxy/mitmproxy](https://github.com/mitmproxy/mitmproxy)，依据固定提交 `5253dcbd1d8f0522de097bfe56918fe12a0f267a`（2026-10-09 快照）。

交互代理、批处理代理与 Web UI 的配置和 flow 分析适配，覆盖协议流、过滤表达式、addons、读写 flow 与回放接口。

## 工作流

1. 确认资料是 .mitm flow 还是 PCAP/HAR，记录代理模式、版本与流量采集时间。
2. 先离线阅读 flow 的 request/response/error/metadata，按主机、方法、状态、时序和连接证据定位问题。
3. 审阅 addon 的 load/configure/request/response/error/done 等 hooks 与副作用；过滤表达式和 options 分开解释。
4. 需要实时代理或回放时明确范围、监听地址、证书信任和是否会重发请求；结果报告脱敏认证与个人数据。

## 按需读取

- 理解架构、适用范围与依赖时读 [analysis.md](references/analysis.md)。
- 做结果判断、选项取舍与误报复核时读 [knowledge.md](references/knowledge.md)。
- 对接实际 CLI/API 时读 [tool-calls.md](references/tool-calls.md)，逐项核对接口证据。
- 完整上游文件导航见 [upstream-index.md](references/upstream-index.md)；离线检索用 `scripts/read_upstream.py`。
- 固定源码归档与校验信息见 [provenance.json](upstream/provenance.json)；本包没有安装或实际运行上游安全工具。

交付应保留输入来源、版本、证据位置、观察与推断、未覆盖项。.mitm 不是通用 PCAP。客户端回放会发送真实请求，server replay 也不同于单纯读取文件。不要为排障自动安装 CA 或关闭 TLS 验证。
