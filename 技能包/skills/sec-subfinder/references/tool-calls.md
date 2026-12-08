# Subfinder：工具调用接口

本文件记录真实上游接口，供后续有明确任务时选择。示例只查询帮助或处理用户提供的本地资料；编写本包时没有执行这些上游工具。

## 接口表

| 接口/选项 | 输入 → 输出 | 语义与调用边界 | 定义依据 |
|---|---|---|---|
| subfinder -h / -version / -ls | 无目标 → 帮助、版本、来源列表 | -ls 不应附带目标枚举 | [源码](evidence/README.md) |
| -d / -dL | 根域/文件 → 枚举输入 | 保持根域标签边界 | [源码](evidence/README.md) |
| -s / -es / -all / -recursive | 包含/排除来源与递归来源选择 | 来源能力不等于归属证明 | [源码](evidence/README.md) |
| -config / -pc | 普通配置/提供方配置路径 | -pc 对应 provider-config，含敏感 key | [源码](evidence/README.md) |
| -oJ / -cs / -o / -oD | JSONL、收集来源、文件/目录输出 | -cs 与 JSONL 配合追踪来源 | [源码](evidence/README.md) |
| -rl / -rls / -timeout / -max-time | 全局/来源速率、超时、最大运行时间 | API 额度按来源控制 | [源码](evidence/README.md) |
| -active / -oI / -r / -rL | 主动解析、IP 输出与解析器 | 从被动收集升级到网络确认 | [源码](evidence/README.md) |

## 本地示例

查看本机帮助：
```sh
subfinder -h
```
纯离线任务直接解析已有 JSONL/文本；不要因为工具名含 passive 就声称不会联网。

## 固定源码定位

### README.md

- [L67](evidence/README.md#L67) / [上游 L67](https://github.com/projectdiscovery/subfinder/blob/7d9038297953f6a953ba3eb009fb859993959d00/README.md#L67)：`-recursive                      use only sources that can handle subdomains recursively (e.g. subdomain.domain.tld vs domain.tld)`
- [L79](evidence/README.md#L79) / [上游 L79](https://github.com/projectdiscovery/subfinder/blob/7d9038297953f6a953ba3eb009fb859993959d00/README.md#L79)：`-rls value            maximum number of http requests to send per second for providers in key=value format (-rls "hackertarget=10/s,shodan=15/s")`
- [L88](evidence/README.md#L88) / [上游 L88](https://github.com/projectdiscovery/subfinder/blob/7d9038297953f6a953ba3eb009fb859993959d00/README.md#L88)：`-oJ, -json               write output in JSONL format`
- [L91](evidence/README.md#L91) / [上游 L91](https://github.com/projectdiscovery/subfinder/blob/7d9038297953f6a953ba3eb009fb859993959d00/README.md#L91)：`-oI, -ip                 include host IP in output (-active only)`
- [L94](evidence/README.md#L94) / [上游 L94](https://github.com/projectdiscovery/subfinder/blob/7d9038297953f6a953ba3eb009fb859993959d00/README.md#L94)：`-config string                flag config file (default "$CONFIG/subfinder/config.yaml")`
- [L112](evidence/README.md#L112) / [上游 L112](https://github.com/projectdiscovery/subfinder/blob/7d9038297953f6a953ba3eb009fb859993959d00/README.md#L112)：`-max-time int                 minutes to wait for enumeration results (default 10)`


## 完整接口保留与离线检索

从技能目录运行以下本包只读辅助器；它读取归档文件，不安装或调用安全工具：
```sh
python scripts/read_upstream.py list --glob "*.md" --limit 100
python scripts/read_upstream.py read README.md --max-chars 20000
```
本表是常用入口映射；所有保存在主仓库中的其余接口与实现仍在完整固定 ZIP 内，可按 [文件索引](upstream-index.md) 继续读取。
