---
name: sec-netexec
description: "审阅 NetExec 协议/模块选项、认证预算和历史输出；用于内网/AD 评估配置审查、模块选型和证据归并。"
---

# NetExec

本技能适配 [Pennyw0rth/NetExec](https://github.com/Pennyw0rth/NetExec)，依据固定提交 `306bf295dcc1e381c8e4808d39ae43de4812194c`（2026-10-09 快照）。

由 CrackMapExec 社区贡献者延续维护的 NetExec 适配。保留多协议、模块、认证、数据库和集成接口；工作重点是版本一致的选项与结果解释。

## 工作流

1. 确认 NetExec 版本与所选协议，从已有日志、模块配置和目标输入格式开始，不混用旧 CrackMapExec 教程。
2. 先读协议帮助/模块选项和模块源码，分别列出枚举、认证、写入、命令执行及外部集成行为。
3. 核对目标排除、并发、失败认证上限与协议超时；凭据列表组合和账号锁定策略必须显式解释。
4. 对输出标记、登录结果、权限判断与模块结果分别归档，按时间/主机/协议/身份关联证据。

## 按需读取

- 理解架构、适用范围与依赖时读 [analysis.md](references/analysis.md)。
- 做结果判断、选项取舍与误报复核时读 [knowledge.md](references/knowledge.md)。
- 对接实际 CLI/API 时读 [tool-calls.md](references/tool-calls.md)，逐项核对接口证据。
- 完整上游文件导航见 [upstream-index.md](references/upstream-index.md)；离线检索用 `scripts/read_upstream.py`。
- 固定源码归档与校验信息见 [provenance.json](upstream/provenance.json)；本包没有安装或实际运行上游安全工具。

交付应保留输入来源、版本、证据位置、观察与推断、未覆盖项。通用 --timeout 已废弃；按协议使用 --smb-timeout/--ldap-timeout/--dcom-timeout 等。--no-bruteforce 只改变用户名/密码文件组合方式，不代表不会认证或没有锁定风险。
