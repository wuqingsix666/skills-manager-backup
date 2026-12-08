---
name: sec-bloodhound
description: "分析 BloodHound CE 身份权限图、导入质量与攻击路径证据，映射 REST 查询接口；用于 AD/Azure/OpenGraph 暴露分析和修复排序。"
---

# BloodHound CE

本技能适配 [SpecterOps/BloodHound](https://github.com/SpecterOps/BloodHound)，依据固定提交 `b5fd3e32062c973d9a9c2494fa4e420bf1008972`（2026-10-09 快照）。

BloodHound 当前社区版的图分析与 API 适配，覆盖收集数据导入、实体/边、最短路径、Cypher、保存查询和图 schema；优先使用已有采集资料。

## 工作流

1. 确认 CE/collector/schema 版本、采集时间和数据来源，先评估缺失实体/边、权限与采集范围。
2. 定义起点、受保护目标和路径条件，分开记录身份关系、权限关系、会话/时效性边和推断。
3. 对最短路径/Cypher 结果逐边解释前提与环境条件，优先识别能切断多条风险路径的控制点。
4. 输出可追溯的路径、受影响主体、修复优先级和验证计划；不把图路径直接等同于已完成利用。

## 按需读取

- 理解架构、适用范围与依赖时读 [analysis.md](references/analysis.md)。
- 做结果判断、选项取舍与误报复核时读 [knowledge.md](references/knowledge.md)。
- 对接实际 CLI/API 时读 [tool-calls.md](references/tool-calls.md)，逐项核对接口证据。
- 完整上游文件导航见 [upstream-index.md](references/upstream-index.md)；离线检索用 `scripts/read_upstream.py`。
- 固定源码归档与校验信息见 [provenance.json](upstream/provenance.json)；本包没有安装或实际运行上游安全工具。

交付应保留输入来源、版本、证据位置、观察与推断、未覆盖项。路径依赖完整且及时的数据。最短路径不是最低成本或必然可执行路径；历史 session 边可能过期。数据库清空、导入、修改 schema/用户等 API 是变更，不自动调用。
