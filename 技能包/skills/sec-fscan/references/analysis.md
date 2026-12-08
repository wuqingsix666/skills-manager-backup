# fscan：项目分析

## 定位与能力范围

当前 fscan v2.2.2 综合工具的接口适配，完整保留主机/端口/服务/Web、认证检查、POC、本地插件与 SDK/Web 管理源代码。入口重点是选择必要能力并解释已有结果。

## 架构与核心流程

Go 代码已采用 Config/State 与插件分层，services/web/local 的执行行为不同；common/flag.go 是 CLI 定义，pkg/fscan 暴露 Scanner、Config、Target、Result 与任务控制接口。Web UI 由 build tag 条件包含。

## 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | fscan 配置/参数、插件源码与 capability、TXT/JSON/CSV/性能结果、目标范围、SDK 集成需求。 |
| 输出 | 能力与副作用矩阵、CLI/SDK 适配方案、资产/发现/错误归并、TaskID 可追溯报告。 |

## 依赖与适配

Go 工程、按 build tag 选择的插件/前端依赖；特定本地/系统功能有平台与权限要求。SDK 与 CLI 默认行为需分别核对。

## 适用与限制

-h 是 host 参数，帮助用 -help。该版本还含凭据获取、权限维持、日志清理等能力，不能把工具描述成纯端口扫描器；本适配不自动执行这些动作。

完整能力以未改写的上游源码归档为准；这里是经过归纳的任务适配层，不声称对每个模块做过实机验证。外部 wiki、独立仓库、子模块、Git LFS 对象与发布二进制不因主仓库 ZIP 自动包含。

## 已审阅的固定来源

- [README.md](evidence/README.md)（297 行）：[固定提交原文](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/README.md)。
- [main_cli.go](evidence/main_cli.go)（83 行）：[固定提交原文](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/main_cli.go)。
- [common/flag.go](evidence/common/flag.go)（407 行）：[固定提交原文](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/common/flag.go)。
- [pkg/fscan/scanner.go](evidence/pkg/fscan/scanner.go)（654 行）：[固定提交原文](https://github.com/shadow1ng/fscan/blob/2ede41d743b87743b11f69e85dd37c634c1c0ef6/pkg/fscan/scanner.go)。

归档文件表与依赖边界另见 [upstream-index.md](upstream-index.md) 和 [provenance.json](../upstream/provenance.json)。
