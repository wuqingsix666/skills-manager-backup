# httpx：项目分析

## 定位与能力范围

ProjectDiscovery 的 Go HTTP 探测工具，不是 Python httpx 客户端库。保留探针、请求配置、匹配/过滤、输出、截图与限速接口。

## 架构与核心流程

Go runner 结合 retryablehttp 和探针收集 URL/主机的 HTTP 元信息，可输出 JSONL、保存请求响应或 headless 截图；技术检测、favicon hash 与 TLS/证书是不同证据源。

## 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | 目标定义、已有 httpx JSONL/响应/截图、探针配置、端口/路径与允许重定向范围。 |
| 输出 | HTTP 服务资产表、原始/最终 URL 关联、指纹依据、探测失败与覆盖说明、配置建议。 |

## 依赖与适配

Go 版本以固定 go.mod 为准；截图/headless 依赖浏览器，Wappalyzer/指纹库与 resolver 影响识别结果。

## 适用与限制

技术与版本检测是推断，CDN 指纹不等于源站信息。截图加载页面会执行脚本并可能请求第三方；自动重定向可能越界。不同大版本短参数需核对帮助。

完整能力以未改写的上游源码归档为准；这里是经过归纳的任务适配层，不声称对每个模块做过实机验证。外部 wiki、独立仓库、子模块、Git LFS 对象与发布二进制不因主仓库 ZIP 自动包含。

## 已审阅的固定来源

- [README.md](evidence/README.md)（416 行）：[固定提交原文](https://github.com/projectdiscovery/httpx/blob/10b2453eaf32432936a67c066f7587534624fc6e/README.md)。

归档文件表与依赖边界另见 [upstream-index.md](upstream-index.md) 和 [provenance.json](../upstream/provenance.json)。
