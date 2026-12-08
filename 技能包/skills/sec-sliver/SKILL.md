---
name: sec-sliver
description: "审阅 Sliver 演练架构、配置、RPC schema 和已有任务/会话证据；用于红队演练规划、接口盘点与防守验证分析。"
---

# Sliver

本技能适配 [BishopFox/sliver](https://github.com/BishopFox/sliver)，依据固定提交 `1c5d8ab5a928a5dbfbb00be3b5b1c3c2ffc68fb7`（2026-10-09 快照）。

Sliver adversary emulation 框架的规划与结果分析适配。完整上游保留 server/client/implant、传输、构建、扩展和任务接口；本技能不自动生成/部署 implant 或建立 C2。

## 工作流

1. 从既有演练目标、拓扑、配置、日志和版本开始，明确 operator/server/implant 三层与已授权范围。
2. 按 service RPC、client 命令和 message schema 建立接口图，区分信息读取、配置变更、监听/构建和终端任务。
3. 分析 session 与 beacon 的在线/异步语义、任务 ID、时间、返回码与输出，关联检测/告警证据。
4. 形成演练覆盖、可见性和改进报告；部署、执行与收集动作必须按具体任务单独选择，不能由读取技能触发。

## 按需读取

- 理解架构、适用范围与依赖时读 [analysis.md](references/analysis.md)。
- 做结果判断、选项取舍与误报复核时读 [knowledge.md](references/knowledge.md)。
- 对接实际 CLI/API 时读 [tool-calls.md](references/tool-calls.md)，逐项核对接口证据。
- 完整上游文件导航见 [upstream-index.md](references/upstream-index.md)；离线检索用 `scripts/read_upstream.py`。
- 固定源码归档与校验信息见 [provenance.json](upstream/provenance.json)；本包没有安装或实际运行上游安全工具。

交付应保留输入来源、版本、证据位置、观察与推断、未覆盖项。只保存源码与协议不表示已经运行环境。session 在线交互和 beacon 异步任务不能互换；C2、载荷、隐蔽/驻留和凭据能力不自动执行。
