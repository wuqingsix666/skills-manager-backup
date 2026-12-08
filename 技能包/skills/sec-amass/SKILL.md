---
name: sec-amass
description: "解释 OWASP Amass 当前 collection engine、资产关联与枚举接口，审阅 YAML 范围配置和既有结果；用于外部攻击面测绘规划。"
---

# OWASP Amass

本技能适配 [owasp-amass/amass](https://github.com/owasp-amass/amass)，依据固定提交 `79299dce87b0085db0f2f4ef3e9c52cccb49f514`（2026-10-09 快照）。

固定提交下的 Amass 资产发现与关系数据适配，覆盖 amass 的 assoc、engine、enum、subs、track、viz 以及独立 oam_* 命令。

## 工作流

1. 先识别当前 CLI/engine 版本和已存在的数据，明确域名、地址、ASN 与组织关联的证据来源。
2. 审阅 YAML config 与 -engine 地址；区分 collection engine 初始化、枚举任务与已有数据库查询。
3. 按 include/exclude、blacklist、-rigid 和源额度描述范围；当前 passive 已默认，主动和 brute 属于额外行为。
4. 保留资产关系的来源和时间，比较新增/消失/变化时先排除采集条件变化，再给出归属确认建议。

## 按需读取

- 理解架构、适用范围与依赖时读 [analysis.md](references/analysis.md)。
- 做结果判断、选项取舍与误报复核时读 [knowledge.md](references/knowledge.md)。
- 对接实际 CLI/API 时读 [tool-calls.md](references/tool-calls.md)，逐项核对接口证据。
- 完整上游文件导航见 [upstream-index.md](references/upstream-index.md)；离线检索用 `scripts/read_upstream.py`。
- 固定源码归档与校验信息见 [provenance.json](upstream/provenance.json)；本包没有安装或实际运行上游安全工具。

交付应保留输入来源、版本、证据位置、观察与推断、未覆盖项。新旧主版本架构与参数不同。域名/IP/ASN 关联不自动证明所有权；-passive 已废弃且 passive 是默认；-timeout 在 enum 中是无进展分钟数，不是 HTTP 秒数。
