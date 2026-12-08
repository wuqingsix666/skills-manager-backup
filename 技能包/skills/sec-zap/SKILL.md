---
name: sec-zap
description: "审阅 ZAP 会话、上下文、代理/扫描配置与告警，映射核心 API；用于 Web 动态测试规划、被动分析和 CI 结果复核。"
---

# ZAP

本技能适配 [zaproxy/zaproxy](https://github.com/zaproxy/zaproxy)，依据固定提交 `38ffe34a1b03fd3241e0bb233c2a083df875ee33`（2026-10-09 快照）。

ZAP 核心 Java 工程的工作流和 API 适配。保留代理、会话、站点树、上下文、认证和核心接口；扩展扫描器、Automation Framework 与 Docker 脚本应按独立 add-on/仓库版本补齐。

## 工作流

1. 先确认核心版本、已装 add-on 版本和会话来源，从已有历史消息与告警开始分析。
2. 用 context 明确包含/排除 URL、认证用户与会话处理；只有站点树出现某 URL 不代表获授权测试该站。
3. 区分 passive scanner、spider/AJAX spider 与 active scanner；认证有效性和覆盖应单独说明。
4. 对告警按 rule ID、URL、参数、evidence、confidence 复核，输出根因和修复，不用告警数量替代风险判断。

## 按需读取

- 理解架构、适用范围与依赖时读 [analysis.md](references/analysis.md)。
- 做结果判断、选项取舍与误报复核时读 [knowledge.md](references/knowledge.md)。
- 对接实际 CLI/API 时读 [tool-calls.md](references/tool-calls.md)，逐项核对接口证据。
- 完整上游文件导航见 [upstream-index.md](references/upstream-index.md)；离线检索用 `scripts/read_upstream.py`。
- 固定源码归档与校验信息见 [provenance.json](upstream/provenance.json)；本包没有安装或实际运行上游安全工具。

交付应保留输入来源、版本、证据位置、观察与推断、未覆盖项。核心仓库不是全套发行包。被动扫描不等于应用覆盖完整；主动扫描可能改写业务状态。不要沿用 -host/-port 旧教程：本快照 CommandLine.java 已标为 deprecated。
