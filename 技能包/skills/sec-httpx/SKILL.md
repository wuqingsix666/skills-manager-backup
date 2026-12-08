---
name: sec-httpx
description: "分析 ProjectDiscovery httpx HTTP 探测参数与 JSONL，解释状态、指纹、TLS 和重定向证据；用于 Web 资产确认规划和结果归并。"
---

# httpx

本技能适配 [projectdiscovery/httpx](https://github.com/projectdiscovery/httpx)，依据固定提交 `10b2453eaf32432936a67c066f7587534624fc6e`（2026-10-09 快照）。

ProjectDiscovery 的 Go HTTP 探测工具，不是 Python httpx 客户端库。保留探针、请求配置、匹配/过滤、输出、截图与限速接口。

## 工作流

1. 确认输入是域名/IP/URL、端口和协议，保留路径与原始资产来源，不把所有路径无条件折叠成主机。
2. 选择完成资产判断所需的少量探针，审阅重定向、超时、TLS 与浏览器依赖。
3. 对已有 JSONL 按原始输入、最终 URL、状态、标题、技术、TLS 与请求时间归并，识别 CDN/WAF/默认站点。
4. 输出已确认 HTTP 服务与推断指纹，并保留失败/超时和未探测项，不能从标题直接确定漏洞。

## 按需读取

- 理解架构、适用范围与依赖时读 [analysis.md](references/analysis.md)。
- 做结果判断、选项取舍与误报复核时读 [knowledge.md](references/knowledge.md)。
- 对接实际 CLI/API 时读 [tool-calls.md](references/tool-calls.md)，逐项核对接口证据。
- 完整上游文件导航见 [upstream-index.md](references/upstream-index.md)；离线检索用 `scripts/read_upstream.py`。
- 固定源码归档与校验信息见 [provenance.json](upstream/provenance.json)；本包没有安装或实际运行上游安全工具。

交付应保留输入来源、版本、证据位置、观察与推断、未覆盖项。技术与版本检测是推断，CDN 指纹不等于源站信息。截图加载页面会执行脚本并可能请求第三方；自动重定向可能越界。不同大版本短参数需核对帮助。
