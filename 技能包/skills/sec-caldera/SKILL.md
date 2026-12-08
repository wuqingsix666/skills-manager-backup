---
name: sec-caldera
description: "分析 Apache CALDERA 演练对象、能力/对手配置、REST 路由与既有 operation 结果；用于 ATT&CK 计划审阅、检测覆盖和复盘。"
---

# CALDERA

本技能适配 [apache/caldera](https://github.com/apache/caldera)，依据固定提交 `cb8d6a8160e0f4990af323a7c071d5e8482b42c7`（2026-10-09 快照）。

CALDERA 核心平台的演练规划、对象/schema 和结果适配。保留异步 C2 核心、REST/Web、ability/adversary/agent/operation/planner/source 与插件关系。

## 工作流

1. 记录核心与插件固定版本，从已存在的 ability/adversary 配置和 operation 导出开始。
2. 将 ATT&CK technique、ability 的 platform/executor、前提 facts、parser、cleanup 与目标环境对应，区分计划能力和实际执行。
3. 解释 operation 链中的 link 状态、输出、facts/relationships 与 planner 决策，核对 agent 时间和检测告警。
4. 输出逐技术覆盖、执行失败、清理需求和防守改进；读取对象或报告不能触发 agent 部署/新 operation。

## 按需读取

- 理解架构、适用范围与依赖时读 [analysis.md](references/analysis.md)。
- 做结果判断、选项取舍与误报复核时读 [knowledge.md](references/knowledge.md)。
- 对接实际 CLI/API 时读 [tool-calls.md](references/tool-calls.md)，逐项核对接口证据。
- 完整上游文件导航见 [upstream-index.md](references/upstream-index.md)；离线检索用 `scripts/read_upstream.py`。
- 固定源码归档与校验信息见 [provenance.json](upstream/provenance.json)；本包没有安装或实际运行上游安全工具。

交付应保留输入来源、版本、证据位置、观察与推断、未覆盖项。主仓库 ZIP 不递归包含插件子模块内容；.gitmodules 是依赖入口。--fresh、--build、--insecure 会改变状态/构建或认证配置，不作为查看帮助的附加项。平台名称已为 apache/caldera。
