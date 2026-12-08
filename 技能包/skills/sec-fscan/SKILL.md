---
name: sec-fscan
description: "审阅 fscan v2 扫描配置、插件能力、Go SDK 和现有结果；用于内网资产评估规划、能力边界分析与结果归并。"
---

# fscan

本技能适配 [shadow1ng/fscan](https://github.com/shadow1ng/fscan)，依据固定提交 `2ede41d743b87743b11f69e85dd37c634c1c0ef6`（2026-10-09 快照）。

当前 fscan v2.2.2 综合工具的接口适配，完整保留主机/端口/服务/Web、认证检查、POC、本地插件与 SDK/Web 管理源代码。入口重点是选择必要能力并解释已有结果。

## 工作流

1. 记录版本、编译标签、目标范围和已有结果，先把资产探测、认证尝试、POC、利用及本地动作分别列出。
2. 审阅 -m 与插件清单及 capability；CLI 默认 all 不能当作无副作用基线，SDK 的安全插件标签也要读实际实现。
3. 用排除规则、速率/包数、端口/模块并发和超时描述拟议范围；不把 -nobr 等同于禁用所有危险能力。
4. 解析 TXT/JSON/CSV 与 TaskID、插件/服务/端口、发现及错误，区分资产信息、认证结果与漏洞证据。

## 按需读取

- 理解架构、适用范围与依赖时读 [analysis.md](references/analysis.md)。
- 做结果判断、选项取舍与误报复核时读 [knowledge.md](references/knowledge.md)。
- 对接实际 CLI/API 时读 [tool-calls.md](references/tool-calls.md)，逐项核对接口证据。
- 完整上游文件导航见 [upstream-index.md](references/upstream-index.md)；离线检索用 `scripts/read_upstream.py`。
- 固定源码归档与校验信息见 [provenance.json](upstream/provenance.json)；本包没有安装或实际运行上游安全工具。

交付应保留输入来源、版本、证据位置、观察与推断、未覆盖项。-h 是 host 参数，帮助用 -help。该版本还含凭据获取、权限维持、日志清理等能力，不能把工具描述成纯端口扫描器；本适配不自动执行这些动作。
