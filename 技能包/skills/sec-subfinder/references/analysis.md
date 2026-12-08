# Subfinder：项目分析

## 定位与能力范围

被动子域枚举的单职责适配。覆盖 provider API、递归来源、主动解析开关、JSONL 与来源收集；不把域名清单自动升级为扫描范围。

## 架构与核心流程

Go runner 调用模块化 passive sources 聚合域名，按选项解析/消除 wildcard，写 stdout、文本或 JSONL。provider-config 与普通 config 分开保存，部分来源必须提供 API key。

## 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | 根域/根域文件、provider-config/config、既有子域清单与 JSONL、来源允许列表。 |
| 输出 | 带来源的规范化域名表、覆盖/失败来源说明、重复和范围外记录、后续确认建议。 |

## 依赖与适配

Go 版本以 go.mod 为准；被动来源 API 与 key/额度独立。-active 会引入 DNS 解析，resolver 是额外运行配置。

## 适用与限制

被动不等于完全离线；会访问外部数据源。记录缺失不证明域名不存在；被动数据可能过时，提供商可用性会变化。

完整能力以未改写的上游源码归档为准；这里是经过归纳的任务适配层，不声称对每个模块做过实机验证。外部 wiki、独立仓库、子模块、Git LFS 对象与发布二进制不因主仓库 ZIP 自动包含。

## 已审阅的固定来源

- [README.md](evidence/README.md)（166 行）：[固定提交原文](https://github.com/projectdiscovery/subfinder/blob/7d9038297953f6a953ba3eb009fb859993959d00/README.md)。

归档文件表与依赖边界另见 [upstream-index.md](upstream-index.md) 和 [provenance.json](../upstream/provenance.json)。
