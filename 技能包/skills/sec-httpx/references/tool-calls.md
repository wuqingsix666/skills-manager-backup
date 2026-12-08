# httpx：工具调用接口

本文件记录真实上游接口，供后续有明确任务时选择。示例只查询帮助或处理用户提供的本地资料；编写本包时没有执行这些上游工具。

## 接口表

| 接口/选项 | 输入 → 输出 | 语义与调用边界 | 定义依据 |
|---|---|---|---|
| httpx -h / -version | 无目标 → 帮助/版本 | 确保是 ProjectDiscovery 二进制 | [源码](evidence/README.md) |
| -l / -u / -p / -path | 目标列表/URL、端口与路径 | 输入定义，端口范围不能代替协议判断 | [源码](evidence/README.md) |
| -sc / -title / -td / -ip / -cname / -server | 状态、标题、技术、IP、CNAME、server 探针 | 字段是观测或指纹推断 | [源码](evidence/README.md) |
| -tls-probe / -csp-probe / -ss | TLS/CSP 关联探针与截图 | 可能扩展访问或启动浏览器，单独审阅 | [源码](evidence/README.md) |
| -j / -o / -sr / -srd | JSONL/文件输出与保存响应 | 结果与原始证据分开 | [源码](evidence/README.md) |
| -rl / -t / -timeout / -retries | 速率、线程、超时与重试 | 精确短名以固定帮助为准 | [源码](evidence/README.md) |
| -fr / -fhr / -maxr | 重定向策略与次数 | 跨主机访问需保持在已授权范围 | [源码](evidence/README.md) |

## 本地示例

只查看 ProjectDiscovery httpx 帮助：
```sh
httpx -h
```
已有 JSONL 可离线归并；Python 的 import httpx 不提供这里的资产探针 CLI。

## 固定源码定位

### README.md

- [L111](evidence/README.md#L111) / [上游 L111](https://github.com/projectdiscovery/httpx/blob/10b2453eaf32432936a67c066f7587534624fc6e/README.md#L111)：`-title                                 display page title`
- [L127](evidence/README.md#L127) / [上游 L127](https://github.com/projectdiscovery/httpx/blob/10b2453eaf32432936a67c066f7587534624fc6e/README.md#L127)：`-ss, -screenshot                 enable saving screenshot of the page using headless browser`
- [L173](evidence/README.md#L173) / [上游 L173](https://github.com/projectdiscovery/httpx/blob/10b2453eaf32432936a67c066f7587534624fc6e/README.md#L173)：`-rl, -rate-limit int          maximum requests to send per second (default 150)`
- [L180](evidence/README.md#L180) / [上游 L180](https://github.com/projectdiscovery/httpx/blob/10b2453eaf32432936a67c066f7587534624fc6e/README.md#L180)：`-tls-probe                 send http probes on the extracted TLS domains (dns_name)`
- [L181](evidence/README.md#L181) / [上游 L181](https://github.com/projectdiscovery/httpx/blob/10b2453eaf32432936a67c066f7587534624fc6e/README.md#L181)：`-csp-probe                 send http probes on the extracted CSP domains`
- [L200](evidence/README.md#L200) / [上游 L200](https://github.com/projectdiscovery/httpx/blob/10b2453eaf32432936a67c066f7587534624fc6e/README.md#L200)：`-j, -json                              store output in JSONL(ines) format`
- [L230](evidence/README.md#L230) / [上游 L230](https://github.com/projectdiscovery/httpx/blob/10b2453eaf32432936a67c066f7587534624fc6e/README.md#L230)：`-fr, -follow-redirects           follow http redirects`
- [L231](evidence/README.md#L231) / [上游 L231](https://github.com/projectdiscovery/httpx/blob/10b2453eaf32432936a67c066f7587534624fc6e/README.md#L231)：`-maxr, -max-redirects int        max number of redirects to follow per host (default 10)`
- [L232](evidence/README.md#L232) / [上游 L232](https://github.com/projectdiscovery/httpx/blob/10b2453eaf32432936a67c066f7587534624fc6e/README.md#L232)：`-fhr, -follow-host-redirects     follow redirects on the same host`
- [L267](evidence/README.md#L267) / [上游 L267](https://github.com/projectdiscovery/httpx/blob/10b2453eaf32432936a67c066f7587534624fc6e/README.md#L267)：`-timeout int                       timeout in seconds (default 10)`


## 完整接口保留与离线检索

从技能目录运行以下本包只读辅助器；它读取归档文件，不安装或调用安全工具：
```sh
python scripts/read_upstream.py list --glob "*.md" --limit 100
python scripts/read_upstream.py read README.md --max-chars 20000
```
本表是常用入口映射；所有保存在主仓库中的其余接口与实现仍在完整固定 ZIP 内，可按 [文件索引](upstream-index.md) 继续读取。
