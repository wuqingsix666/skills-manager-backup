# sqlmap：工具调用接口

本文件记录真实上游接口，供后续有明确任务时选择。示例只查询帮助或处理用户提供的本地资料；编写本包时没有执行这些上游工具。

## 接口表

| 接口/选项 | 输入 → 输出 | 语义与调用边界 | 定义依据 |
|---|---|---|---|
| python sqlmap.py -h / -hh | 无目标 → 基本/完整帮助 | README 明确入口 | [源码](evidence/README.md) |
| -r / -u / -p | HTTP 请求文件/URL/参数名 | 输入与参数选择 | [源码](evidence/lib/parse/cmdline.py) |
| --level / --risk / --technique | 检测级别、风险与技术字母集合 | 仅解释检测选项，不升级默认攻击范围 | [源码](evidence/lib/parse/cmdline.py) |
| --timeout / --retries / --delay / --threads | 请求时间、重试、延时与并发 | 影响稳定性与负载 | [源码](evidence/lib/parse/cmdline.py) |
| --output-dir / -t / --har | 目录/HTTP 日志/HAR 文件路径 | 输出可能包含敏感请求数据 | [源码](evidence/lib/parse/cmdline.py) |
| -c | INI 配置文件 → 选项集合 | 配置示例见 sqlmap.conf | [源码](evidence/sqlmap.conf) |

## 本地示例

不配置目标的帮助查询：
```sh
python sqlmap.py -h
python sqlmap.py -hh
```
原始请求与历史结果可离线审阅；不要把数据库枚举或 OS 选项自动加进检测计划。

## 固定源码定位

### lib/parse/cmdline.py

- [L138](evidence/lib/parse/cmdline.py#L138) / [上游 L138](https://github.com/sqlmapproject/sqlmap/blob/1b1f93ae5cba83e2596fad2e5d1313db1be60e39/lib/parse/cmdline.py#L138)：`target.add_argument("-r", dest="requestFile",`
- [L258](evidence/lib/parse/cmdline.py#L258) / [上游 L258](https://github.com/sqlmapproject/sqlmap/blob/1b1f93ae5cba83e2596fad2e5d1313db1be60e39/lib/parse/cmdline.py#L258)：`request.add_argument("--delay", dest="delay", type=float,`
- [L261](evidence/lib/parse/cmdline.py#L261) / [上游 L261](https://github.com/sqlmapproject/sqlmap/blob/1b1f93ae5cba83e2596fad2e5d1313db1be60e39/lib/parse/cmdline.py#L261)：`request.add_argument("--timeout", dest="timeout", type=float,`
- [L264](evidence/lib/parse/cmdline.py#L264) / [上游 L264](https://github.com/sqlmapproject/sqlmap/blob/1b1f93ae5cba83e2596fad2e5d1313db1be60e39/lib/parse/cmdline.py#L264)：`request.add_argument("--retries", dest="retries", type=int,`
- [L331](evidence/lib/parse/cmdline.py#L331) / [上游 L331](https://github.com/sqlmapproject/sqlmap/blob/1b1f93ae5cba83e2596fad2e5d1313db1be60e39/lib/parse/cmdline.py#L331)：`optimization.add_argument("--threads", dest="threads", type=int,`
- [L337](evidence/lib/parse/cmdline.py#L337) / [上游 L337](https://github.com/sqlmapproject/sqlmap/blob/1b1f93ae5cba83e2596fad2e5d1313db1be60e39/lib/parse/cmdline.py#L337)：`injection.add_argument("-p", dest="testParameter",`
- [L394](evidence/lib/parse/cmdline.py#L394) / [上游 L394](https://github.com/sqlmapproject/sqlmap/blob/1b1f93ae5cba83e2596fad2e5d1313db1be60e39/lib/parse/cmdline.py#L394)：`detection.add_argument("--level", dest="level", type=int,`
- [L397](evidence/lib/parse/cmdline.py#L397) / [上游 L397](https://github.com/sqlmapproject/sqlmap/blob/1b1f93ae5cba83e2596fad2e5d1313db1be60e39/lib/parse/cmdline.py#L397)：`detection.add_argument("--risk", dest="risk", type=int,`
- [L427](evidence/lib/parse/cmdline.py#L427) / [上游 L427](https://github.com/sqlmapproject/sqlmap/blob/1b1f93ae5cba83e2596fad2e5d1313db1be60e39/lib/parse/cmdline.py#L427)：`techniques.add_argument("--technique", dest="technique",`
- [L736](evidence/lib/parse/cmdline.py#L736) / [上游 L736](https://github.com/sqlmapproject/sqlmap/blob/1b1f93ae5cba83e2596fad2e5d1313db1be60e39/lib/parse/cmdline.py#L736)：`general.add_argument("--har", dest="harFile",`
- [L742](evidence/lib/parse/cmdline.py#L742) / [上游 L742](https://github.com/sqlmapproject/sqlmap/blob/1b1f93ae5cba83e2596fad2e5d1313db1be60e39/lib/parse/cmdline.py#L742)：`general.add_argument("--output-dir", dest="outputDir", action="store",`
- [L1157](evidence/lib/parse/cmdline.py#L1157) / [上游 L1157](https://github.com/sqlmapproject/sqlmap/blob/1b1f93ae5cba83e2596fad2e5d1313db1be60e39/lib/parse/cmdline.py#L1157)：`elif argv[i] == "-r":`


## 完整接口保留与离线检索

从技能目录运行以下本包只读辅助器；它读取归档文件，不安装或调用安全工具：
```sh
python scripts/read_upstream.py list --glob "*.md" --limit 100
python scripts/read_upstream.py read README.md --max-chars 20000
```
本表是常用入口映射；所有保存在主仓库中的其余接口与实现仍在完整固定 ZIP 内，可按 [文件索引](upstream-index.md) 继续读取。
