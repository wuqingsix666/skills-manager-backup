# mitmproxy：项目分析

## 定位与能力范围

交互代理、批处理代理与 Web UI 的配置和 flow 分析适配，覆盖协议流、过滤表达式、addons、读写 flow 与回放接口。

## 架构与核心流程

Python 核心以 flow 对象、事件 hooks、options 和 commands 连接代理层与 addons；mitmproxy、mitmdump、mitmweb 共享核心但具有不同前端。TLS、HTTP/2/3、TCP/UDP 等能力依赖当前版本与模式。

## 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | 用户已有 .mitm flow、addon Python、config.yaml、HTTP 日志、代理/TLS 错误与授权范围。 |
| 输出 | 请求链路与 TLS 诊断、flow 证据表、addon 生命周期/副作用说明、参数适配方案。 |

## 依赖与适配

Python 工程环境与 pyproject 依赖，部分底层能力由 mitmproxy_rs 提供；实时 HTTPS 解密需要客户端正确的代理/信任配置。

## 适用与限制

.mitm 不是通用 PCAP。客户端回放会发送真实请求，server replay 也不同于单纯读取文件。不要为排障自动安装 CA 或关闭 TLS 验证。

完整能力以未改写的上游源码归档为准；这里是经过归纳的任务适配层，不声称对每个模块做过实机验证。外部 wiki、独立仓库、子模块、Git LFS 对象与发布二进制不因主仓库 ZIP 自动包含。

## 已审阅的固定来源

- [README.md](evidence/README.md)（41 行）：[固定提交原文](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/README.md)。
- [mitmproxy/options.py](evidence/mitmproxy/options.py)（249 行）：[固定提交原文](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/mitmproxy/options.py)。
- [mitmproxy/tools/cmdline.py](evidence/mitmproxy/tools/cmdline.py)（152 行）：[固定提交原文](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/mitmproxy/tools/cmdline.py)。
- [mitmproxy/tools/main.py](evidence/mitmproxy/tools/main.py)（174 行）：[固定提交原文](https://github.com/mitmproxy/mitmproxy/blob/5253dcbd1d8f0522de097bfe56918fe12a0f267a/mitmproxy/tools/main.py)。

归档文件表与依赖边界另见 [upstream-index.md](upstream-index.md) 和 [provenance.json](../upstream/provenance.json)。
