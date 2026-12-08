# NetExec：项目分析

## 定位与能力范围

由 CrackMapExec 社区贡献者延续维护的 NetExec 适配。保留多协议、模块、认证、数据库和集成接口；工作重点是版本一致的选项与结果解释。

## 架构与核心流程

nxc/cli.py 定义全局、输出、DNS、认证和 module 参数；协议 loader 注入各自选项，connection 与模块执行层处理连接与任务。pyproject.toml 定义 nxc 等程序入口。

## 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | nxc 参数/模块配置、现有日志或数据库导出、身份类型、协议与目标范围、锁定策略。 |
| 输出 | 协议/模块适配与副作用表、认证预算说明、错误/权限解释、按主机和协议归并的报告。 |

## 依赖与适配

pyproject 与锁文件定义 Python/依赖；Impacket、LDAP/Kerberos、协议库和外部 collectors 的版本会影响互操作。

## 适用与限制

通用 --timeout 已废弃；按协议使用 --smb-timeout/--ldap-timeout/--dcom-timeout 等。--no-bruteforce 只改变用户名/密码文件组合方式，不代表不会认证或没有锁定风险。

完整能力以未改写的上游源码归档为准；这里是经过归纳的任务适配层，不声称对每个模块做过实机验证。外部 wiki、独立仓库、子模块、Git LFS 对象与发布二进制不因主仓库 ZIP 自动包含。

## 已审阅的固定来源

- [README.md](evidence/README.md)（68 行）：[固定提交原文](https://github.com/Pennyw0rth/NetExec/blob/306bf295dcc1e381c8e4808d39ae43de4812194c/README.md)。
- [pyproject.toml](evidence/pyproject.toml)（129 行）：[固定提交原文](https://github.com/Pennyw0rth/NetExec/blob/306bf295dcc1e381c8e4808d39ae43de4812194c/pyproject.toml)。
- [nxc/cli.py](evidence/nxc/cli.py)（151 行）：[固定提交原文](https://github.com/Pennyw0rth/NetExec/blob/306bf295dcc1e381c8e4808d39ae43de4812194c/nxc/cli.py)。

归档文件表与依赖边界另见 [upstream-index.md](upstream-index.md) 和 [provenance.json](../upstream/provenance.json)。
