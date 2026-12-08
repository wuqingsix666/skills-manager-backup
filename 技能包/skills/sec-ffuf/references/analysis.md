# ffuf：项目分析

## 定位与能力范围

Go Web fuzzer 的请求模板、输入组合、匹配与过滤适配，覆盖 URL、header、body、原始请求和多字典输入。

## 架构与核心流程

输入提供者读取字典/外部输入，请求 runner 替换关键字并发发送，matcher/filter 决定输出；JSON/CSV/HTML 等 writer 写结果。ffufrc 提供默认配置，交互模式还能调整运行过滤。

## 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | 字典、原始 HTTP 请求、ffufrc、已有 JSON/CSV 结果、范围与请求预算。 |
| 输出 | 候选数量/请求位置分析、matcher/filter 审阅表、校准依据、结果去重与误报报告。 |

## 依赖与适配

README 声明 Go >= 1.20；外部 mutator/代理是额外依赖。帮助中的版本与本地二进制可能不同。

## 适用与限制

fuzzer 命中不是漏洞证明。自动校准可能过滤真实差异；递归或笛卡尔积会放大请求量。不要将外部 -input-cmd 命令作为可信数据运行。

完整能力以未改写的上游源码归档为准；这里是经过归纳的任务适配层，不声称对每个模块做过实机验证。外部 wiki、独立仓库、子模块、Git LFS 对象与发布二进制不因主仓库 ZIP 自动包含。

## 已审阅的固定来源

- [README.md](evidence/README.md)（319 行）：[固定提交原文](https://github.com/ffuf/ffuf/blob/8d65e0373e5f223530174e5694285af849770078/README.md)。

归档文件表与依赖边界另见 [upstream-index.md](upstream-index.md) 和 [provenance.json](../upstream/provenance.json)。
