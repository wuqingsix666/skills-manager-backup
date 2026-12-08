---
name: sec-sqlmap
description: "分析 sqlmap 请求输入、检测选项、DBMS 适配和已有会话日志；用于 SQL 注入评估规划、误报复核和配置审查。"
---

# sqlmap

本技能适配 [sqlmapproject/sqlmap](https://github.com/sqlmapproject/sqlmap)，依据固定提交 `1b1f93ae5cba83e2596fad2e5d1313db1be60e39`（2026-10-09 快照）。

SQL 注入检测与数据库交互的工具适配，保留 DBMS 插件、注入技术、请求层、会话输出和 API 源码接口。入口侧重证明注入边界与分析已有证据，不自动提取真实数据库。

## 工作流

1. 从用户提供的已脱敏 HTTP 请求、参数、响应与服务版本判断输入位置，明确认证会话和请求是否可能改写业务状态。
2. 核对 -r/-u/-p 与检测技术、level、risk 的含义；只定位必要参数，区分检测参数与枚举/文件/OS 操作参数。
3. 复核原始响应差异、重复实验、时间噪声、缓存/WAF 与工具会话，不能把一个延迟或历史缓存命中当证明。
4. 整理可复现的注入证据、受影响数据边界与参数化查询/权限隔离修复建议，明确未执行数据提取。

## 按需读取

- 理解架构、适用范围与依赖时读 [analysis.md](references/analysis.md)。
- 做结果判断、选项取舍与误报复核时读 [knowledge.md](references/knowledge.md)。
- 对接实际 CLI/API 时读 [tool-calls.md](references/tool-calls.md)，逐项核对接口证据。
- 完整上游文件导航见 [upstream-index.md](references/upstream-index.md)；离线检索用 `scripts/read_upstream.py`。
- 固定源码归档与校验信息见 [provenance.json](upstream/provenance.json)；本包没有安装或实际运行上游安全工具。

交付应保留输入来源、版本、证据位置、观察与推断、未覆盖项。完整功能还含数据库枚举、文件与 OS 能力；源码保存不意味着授权使用。测试级别/风险数字不能替代请求副作用判断。GitHub wiki 是单独资源，普通源码 ZIP 不自动包含。
