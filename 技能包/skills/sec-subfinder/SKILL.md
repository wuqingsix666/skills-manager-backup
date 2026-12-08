---
name: sec-subfinder
description: "审阅 Subfinder 被动来源、API 配置、域名输入与 JSONL 来源证据；用于子域资产发现规划和已有清单归并。"
---

# Subfinder

本技能适配 [projectdiscovery/subfinder](https://github.com/projectdiscovery/subfinder)，依据固定提交 `7d9038297953f6a953ba3eb009fb859993959d00`（2026-10-09 快照）。

被动子域枚举的单职责适配。覆盖 provider API、递归来源、主动解析开关、JSONL 与来源收集；不把域名清单自动升级为扫描范围。

## 工作流

1. 确认根域、允许的数据来源与已获授权范围，优先归并用户已有被动数据。
2. 按来源覆盖、API 额度和可用 key 制定 source include/exclude；记录查询时间和失败来源。
3. 区分被动候选、DNS 解析确认和当前服务存活；归一化 IDNA、大小写与末尾点，按根域边界过滤。
4. 保留每条记录的来源、时间和解析状态，形成待确认资产清单，外部关联域名不自动纳入范围。

## 按需读取

- 理解架构、适用范围与依赖时读 [analysis.md](references/analysis.md)。
- 做结果判断、选项取舍与误报复核时读 [knowledge.md](references/knowledge.md)。
- 对接实际 CLI/API 时读 [tool-calls.md](references/tool-calls.md)，逐项核对接口证据。
- 完整上游文件导航见 [upstream-index.md](references/upstream-index.md)；离线检索用 `scripts/read_upstream.py`。
- 固定源码归档与校验信息见 [provenance.json](upstream/provenance.json)；本包没有安装或实际运行上游安全工具。

交付应保留输入来源、版本、证据位置、观察与推断、未覆盖项。被动不等于完全离线；会访问外部数据源。记录缺失不证明域名不存在；被动数据可能过时，提供商可用性会变化。
