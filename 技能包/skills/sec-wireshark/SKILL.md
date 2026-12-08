---
name: sec-wireshark
description: "离线分析 Wireshark/TShark PCAP、协议字段、过滤器和时序证据；用于流量诊断、网络取证与采集配置审阅。"
---

# Wireshark

本技能适配 [wireshark/wireshark](https://github.com/wireshark/wireshark)，依据固定提交 `3184f8909009b27579f3c2e2601e26049e113362`（2026-10-09 快照）。

Wireshark 协议解析与离线取证适配，保留 GUI、TShark、dumpcap、capinfos、editcap、mergecap、text2pcap 的接口入口。优先处理已有 PCAP/PCAPNG。

## 工作流

1. 记录捕获文件哈希、时间范围、链路类型、接口/采集点和 snaplen；先用 capinfos 评估文件完整性。
2. 区分 capture filter 与 display filter，按会话/流追踪请求响应、重传、DNS/TLS/HTTP 等证据。
3. 用 TShark 导出必要字段，保留 frame.number、时间与 stream ID，将异常与采集丢包/卸载效应区分。
4. 形成协议行为时间线与诊断结论，明确加密、截断、缺包及时间同步限制。

## 按需读取

- 理解架构、适用范围与依赖时读 [analysis.md](references/analysis.md)。
- 做结果判断、选项取舍与误报复核时读 [knowledge.md](references/knowledge.md)。
- 对接实际 CLI/API 时读 [tool-calls.md](references/tool-calls.md)，逐项核对接口证据。
- 完整上游文件导航见 [upstream-index.md](references/upstream-index.md)；离线检索用 `scripts/read_upstream.py`。
- 固定源码归档与校验信息见 [provenance.json](upstream/provenance.json)；本包没有安装或实际运行上游安全工具。

交付应保留输入来源、版本、证据位置、观察与推断、未覆盖项。TLS 密文不因读取 PCAP 自动变成明文。checksum 错误、重传、乱序可能由采集点/网卡卸载引起；缺少包不能直接推断攻击。不要自动加载不可信 Lua 插件或导出的可执行内容。
