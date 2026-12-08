# Nuclei：项目分析

## 定位与能力范围

模板化多协议漏洞检测引擎。覆盖 HTTP、DNS、TCP、TLS/SSL、headless、JavaScript、code、file、workflow 等接口，保留模板签名、匹配器、提取器、输出与集成配置知识。

## 架构与核心流程

Go v3 命令行读取目标、模板和配置，编译 YAML DSL，由协议执行器发送请求或读取数据，再交给 matchers/extractors 与输出/报告模块。nuclei-templates 是独立项目，不因引擎代码归档而自动完整包含。

## 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | 本地 YAML 模板/工作流/配置、目标清单的范围定义、已有 JSONL/SARIF、已脱敏请求响应。 |
| 输出 | 模板审阅记录、输入与协议适配表、限速/排除建议、按模板 ID 关联的发现与误报判断。 |

## 依赖与适配

README 对本快照声明 Go >= 1.24.2；headless 需要浏览器环境，模板库、Interactsh、报告服务和 LLM 提供方是独立依赖。

## 适用与限制

README 的低误报宣传不构成证明。模板更新、云上传、OAST 与 LLM 可能外发数据；不默认启用。引擎归档不包含整个社区模板仓库。

完整能力以未改写的上游源码归档为准；这里是经过归纳的任务适配层，不声称对每个模块做过实机验证。外部 wiki、独立仓库、子模块、Git LFS 对象与发布二进制不因主仓库 ZIP 自动包含。

## 已审阅的固定来源

- [README.md](evidence/README.md)（683 行）：[固定提交原文](https://github.com/projectdiscovery/nuclei/blob/59dad1b6198f064d8b0626703c1dd338ce0b2e31/README.md)。

归档文件表与依赖边界另见 [upstream-index.md](upstream-index.md) 和 [provenance.json](../upstream/provenance.json)。
