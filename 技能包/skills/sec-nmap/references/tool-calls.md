# Nmap：工具调用接口

本文件记录真实上游接口，供后续有明确任务时选择。示例只查询帮助或处理用户提供的本地资料；编写本包时没有执行这些上游工具。

## 接口表

| 接口/选项 | 输入 → 输出 | 语义与调用边界 | 定义依据 |
|---|---|---|---|
| nmap -h / --version | 无目标 → 帮助/版本 | 元信息 | [源码](evidence/docs/nmap.1) |
| -iL / --exclude / --excludefile | 目标清单与排除清单 | 范围控制，CIDR 并不证明资产归属 | [源码](evidence/docs/nmap.1) |
| -sT / -sU / -sV / -O | 扫描/服务/OS 识别选项 | 探测行为不同，不组合成默认执行命令 | [源码](evidence/docs/nmap.1) |
| --script-help | 脚本选择器 → 脚本文档 | 文档查询不同于 --script 执行 | [源码](evidence/docs/nmap.1) |
| -oX / -oN / -oA | 文件路径/前缀 → XML/普通/多格式输出 | 按 docs/nmap.dtd 解析结构化结果 | [源码](evidence/docs/nmap.1) |
| --max-rate / --max-retries / --host-timeout | 速率/次数/时间 | 会影响覆盖和超时，报告必须注明 | [源码](evidence/docs/nmap.1) |

## 本地示例

只读本机元信息：
```sh
nmap -h
nmap --version
```
已有 XML 按 docs/nmap.dtd 解析，不将解析过程写成发起扫描。

## 固定源码定位

### docs/nmap.1

- [L57](evidence/docs/nmap.1#L57) / [上游 L57](https://github.com/nmap/nmap/blob/6b9d95c5f12efd9d53491b82a27423e0899b212b/docs/nmap.1#L57)：`open|filtered`
- [L130](evidence/docs/nmap.1#L130) / [上游 L130](https://github.com/nmap/nmap/blob/6b9d95c5f12efd9d53491b82a27423e0899b212b/docs/nmap.1#L130)：`\-\-excludefile <exclude_file>: Exclude list from file`
- [L328](evidence/docs/nmap.1#L328) / [上游 L328](https://github.com/nmap/nmap/blob/6b9d95c5f12efd9d53491b82a27423e0899b212b/docs/nmap.1#L328)：`\fB\-\-excludefile \fR\fB\fIexclude_file\fR\fR (Exclude list from file)`
- [L664](evidence/docs/nmap.1#L664) / [上游 L664](https://github.com/nmap/nmap/blob/6b9d95c5f12efd9d53491b82a27423e0899b212b/docs/nmap.1#L664)：`open|filtered, or`
- [L694](evidence/docs/nmap.1#L694) / [上游 L694](https://github.com/nmap/nmap/blob/6b9d95c5f12efd9d53491b82a27423e0899b212b/docs/nmap.1#L694)：`open|filtered`
- [L761](evidence/docs/nmap.1#L761) / [上游 L761](https://github.com/nmap/nmap/blob/6b9d95c5f12efd9d53491b82a27423e0899b212b/docs/nmap.1#L761)：`open|filtered\&. This means that the port could be open, or perhaps packet filters are blocking the communication\&. Version detection (\fB\-sV\fR) can be used to help differentiate the truly open ports from th`
- [L818](evidence/docs/nmap.1#L818) / [上游 L818](https://github.com/nmap/nmap/blob/6b9d95c5f12efd9d53491b82a27423e0899b212b/docs/nmap.1#L818)：`open|filtered\&. The port is marked`
- [L828](evidence/docs/nmap.1#L828) / [上游 L828](https://github.com/nmap/nmap/blob/6b9d95c5f12efd9d53491b82a27423e0899b212b/docs/nmap.1#L828)：`open|filtered\&.`
- [L836](evidence/docs/nmap.1#L836) / [上游 L836](https://github.com/nmap/nmap/blob/6b9d95c5f12efd9d53491b82a27423e0899b212b/docs/nmap.1#L836)：`open|filtered) ports\&. It is used to map out firewall rulesets, determining whether they are stateful or not and which ports are filtered\&.`
- [L908](evidence/docs/nmap.1#L908) / [上游 L908](https://github.com/nmap/nmap/blob/6b9d95c5f12efd9d53491b82a27423e0899b212b/docs/nmap.1#L908)：`open|filtered\&. Nmap will behave the same way it does for the base scan type, except that it will use the TCP flags you specify instead\&. If you don\*(Aqt specify a base type, SYN scan is used\&.`
- [L918](evidence/docs/nmap.1#L918) / [上游 L918](https://github.com/nmap/nmap/blob/6b9d95c5f12efd9d53491b82a27423e0899b212b/docs/nmap.1#L918)：`open|filtered`
- [L960](evidence/docs/nmap.1#L960) / [上游 L960](https://github.com/nmap/nmap/blob/6b9d95c5f12efd9d53491b82a27423e0899b212b/docs/nmap.1#L960)：`open|filtered`

### docs/nmap.dtd

- [L56](evidence/docs/nmap.dtd#L56) / [上游 L56](https://github.com/nmap/nmap/blob/6b9d95c5f12efd9d53491b82a27423e0899b212b/docs/nmap.dtd#L56)：`<!-- don't know how to escape states like open|filtered -->`


## 完整接口保留与离线检索

从技能目录运行以下本包只读辅助器；它读取归档文件，不安装或调用安全工具：
```sh
python scripts/read_upstream.py list --glob "*.md" --limit 100
python scripts/read_upstream.py read README.md --max-chars 20000
```
本表是常用入口映射；所有保存在主仓库中的其余接口与实现仍在完整固定 ZIP 内，可按 [文件索引](upstream-index.md) 继续读取。
