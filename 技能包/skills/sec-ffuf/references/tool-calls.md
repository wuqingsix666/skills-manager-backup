# ffuf：工具调用接口

本文件记录真实上游接口，供后续有明确任务时选择。示例只查询帮助或处理用户提供的本地资料；编写本包时没有执行这些上游工具。

## 接口表

| 接口/选项 | 输入 → 输出 | 语义与调用边界 | 定义依据 |
|---|---|---|---|
| ffuf -h / -V | 无目标 → 帮助/版本 | 本地元信息 | [源码](evidence/README.md) |
| -w / -u / -H / -d / -X | 字典、URL、请求头、请求体、方法 | 关键字匹配与请求模板 | [源码](evidence/README.md) |
| -request / -request-proto | 原始请求文件和协议 | 输入保真，文件可能包含凭据 | [源码](evidence/README.md) |
| -mode / -mc / -ms / -mw / -ml / -mr | 组合模式与匹配条件 | 记录默认匹配规则 | [源码](evidence/README.md) |
| -fc / -fs / -fw / -fl / -fr / -ac | 过滤条件与自动校准 | 命中和排除逻辑分别记录 | [源码](evidence/README.md) |
| -t / -rate / -timeout / -maxtime / -maxtime-job | 并发、速率、请求超时、全局/任务时限 | 先估算候选数量 | [源码](evidence/README.md) |
| -o / -of / -od / -config | 输出路径/格式/目录与配置文件 | 结果与配置用于复核 | [源码](evidence/README.md) |

## 本地示例

只查询帮助和版本：
```sh
ffuf -h
ffuf -V
```
离线审阅词表长度、关键字数与 mode 后再制定请求预算，不在示例中连接目标。

## 固定源码定位

### README.md

- [L163](evidence/README.md#L163) / [上游 L163](https://github.com/ffuf/ffuf/blob/8d65e0373e5f223530174e5694285af849770078/README.md#L163)：`-H                  Header ʼ"Name: Value"ʼ, separated by colon. Multiple -H flags are accepted.`
- [L164](evidence/README.md#L164) / [上游 L164](https://github.com/ffuf/ffuf/blob/8d65e0373e5f223530174e5694285af849770078/README.md#L164)：`-X                  HTTP method to use`
- [L168](evidence/README.md#L168) / [上游 L168](https://github.com/ffuf/ffuf/blob/8d65e0373e5f223530174e5694285af849770078/README.md#L168)：`-d                  POST data`
- [L179](evidence/README.md#L179) / [上游 L179](https://github.com/ffuf/ffuf/blob/8d65e0373e5f223530174e5694285af849770078/README.md#L179)：`-u                  Target URL`
- [L184](evidence/README.md#L184) / [上游 L184](https://github.com/ffuf/ffuf/blob/8d65e0373e5f223530174e5694285af849770078/README.md#L184)：`-ac                 Automatically calibrate filtering options (default: false)`
- [L190](evidence/README.md#L190) / [上游 L190](https://github.com/ffuf/ffuf/blob/8d65e0373e5f223530174e5694285af849770078/README.md#L190)：`-config             Load configuration from a file`
- [L192](evidence/README.md#L192) / [上游 L192](https://github.com/ffuf/ffuf/blob/8d65e0373e5f223530174e5694285af849770078/README.md#L192)：`-maxtime            Maximum running time in seconds for entire process. (default: 0)`
- [L193](evidence/README.md#L193) / [上游 L193](https://github.com/ffuf/ffuf/blob/8d65e0373e5f223530174e5694285af849770078/README.md#L193)：`-maxtime-job        Maximum running time in seconds per job. (default: 0)`
- [L196](evidence/README.md#L196) / [上游 L196](https://github.com/ffuf/ffuf/blob/8d65e0373e5f223530174e5694285af849770078/README.md#L196)：`-rate               Rate of requests per second (default: 0)`
- [L208](evidence/README.md#L208) / [上游 L208](https://github.com/ffuf/ffuf/blob/8d65e0373e5f223530174e5694285af849770078/README.md#L208)：`-mc                 Match HTTP status codes, or "all" for everything. (default: 200-299,301,302,307,401,403,405,500)`
- [L221](evidence/README.md#L221) / [上游 L221](https://github.com/ffuf/ffuf/blob/8d65e0373e5f223530174e5694285af849770078/README.md#L221)：`-fs                 Filter HTTP response size. Comma separated list of sizes and ranges`
- [L233](evidence/README.md#L233) / [上游 L233](https://github.com/ffuf/ffuf/blob/8d65e0373e5f223530174e5694285af849770078/README.md#L233)：`-mode               Multi-wordlist operation mode. Available modes: clusterbomb, pitchfork, sniper (default: clusterbomb)`


## 完整接口保留与离线检索

从技能目录运行以下本包只读辅助器；它读取归档文件，不安装或调用安全工具：
```sh
python scripts/read_upstream.py list --glob "*.md" --limit 100
python scripts/read_upstream.py read README.md --max-chars 20000
```
本表是常用入口映射；所有保存在主仓库中的其余接口与实现仍在完整固定 ZIP 内，可按 [文件索引](upstream-index.md) 继续读取。
