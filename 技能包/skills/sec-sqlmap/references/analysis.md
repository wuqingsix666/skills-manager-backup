# sqlmap：项目分析

## 定位与能力范围

SQL 注入检测与数据库交互的工具适配，保留 DBMS 插件、注入技术、请求层、会话输出和 API 源码接口。入口侧重证明注入边界与分析已有证据，不自动提取真实数据库。

## 架构与核心流程

Python 命令入口调用 lib/parse 与 lib/core；lib/request 处理 HTTP，lib/techniques 组织注入技术，plugins/dbms 提供数据库差异。sqlmap.conf 与 cmdline.py 共同描述配置与命令行。

## 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | 原始 HTTP 请求/响应、检测日志、会话目录、sqlmap.conf、DBMS 版本与授权范围。 |
| 输出 | 请求参数与注入位置表、检测选项解释、DBMS 适配判断、证据与误报分析。 |

## 依赖与适配

README 声明 Python 2.7/3.x；现代环境应核对实际入口与依赖，个别 DBMS 直连/可选功能有独立依赖。

## 适用与限制

完整功能还含数据库枚举、文件与 OS 能力；源码保存不意味着授权使用。测试级别/风险数字不能替代请求副作用判断。GitHub wiki 是单独资源，普通源码 ZIP 不自动包含。

完整能力以未改写的上游源码归档为准；这里是经过归纳的任务适配层，不声称对每个模块做过实机验证。外部 wiki、独立仓库、子模块、Git LFS 对象与发布二进制不因主仓库 ZIP 自动包含。

## 已审阅的固定来源

- [README.md](evidence/README.md)（82 行）：[固定提交原文](https://github.com/sqlmapproject/sqlmap/blob/1b1f93ae5cba83e2596fad2e5d1313db1be60e39/README.md)。
- [sqlmap.conf](evidence/sqlmap.conf)（916 行）：[固定提交原文](https://github.com/sqlmapproject/sqlmap/blob/1b1f93ae5cba83e2596fad2e5d1313db1be60e39/sqlmap.conf)。
- [lib/parse/cmdline.py](evidence/lib/parse/cmdline.py)（1244 行）：[固定提交原文](https://github.com/sqlmapproject/sqlmap/blob/1b1f93ae5cba83e2596fad2e5d1313db1be60e39/lib/parse/cmdline.py)。

归档文件表与依赖边界另见 [upstream-index.md](upstream-index.md) 和 [provenance.json](../upstream/provenance.json)。
