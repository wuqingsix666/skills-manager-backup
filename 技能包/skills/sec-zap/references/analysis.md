# ZAP：项目分析

## 定位与能力范围

ZAP 核心 Java 工程的工作流和 API 适配。保留代理、会话、站点树、上下文、认证和核心接口；扩展扫描器、Automation Framework 与 Docker 脚本应按独立 add-on/仓库版本补齐。

## 架构与核心流程

Java 桌面/命令行核心通过扩展系统提供扫描与 API。会话存储历史消息和站点树，context 描述应用范围、认证与用户。核心与 add-ons 的发布周期不同。

## 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | 已有 ZAP 会话/告警 JSON、HTTP 历史、context/config、核心与 add-on 版本、应用范围。 |
| 输出 | 上下文和认证审阅、扫描能力依赖表、告警证据/误报报告、核心 API 对接方案。 |

## 依赖与适配

JVM 与工程构建版本约束；浏览器驱动、脚本引擎、扫描规则和自动化能力可能由 add-on 提供。

## 适用与限制

核心仓库不是全套发行包。被动扫描不等于应用覆盖完整；主动扫描可能改写业务状态。不要沿用 -host/-port 旧教程：本快照 CommandLine.java 已标为 deprecated。

完整能力以未改写的上游源码归档为准；这里是经过归纳的任务适配层，不声称对每个模块做过实机验证。外部 wiki、独立仓库、子模块、Git LFS 对象与发布二进制不因主仓库 ZIP 自动包含。

## 已审阅的固定来源

- [README.md](evidence/README.md)（26 行）：[固定提交原文](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/README.md)。
- [zap/src/main/java/org/parosproxy/paros/CommandLine.java](evidence/zap/src/main/java/org/parosproxy/paros/CommandLine.java)（731 行）：[固定提交原文](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/parosproxy/paros/CommandLine.java)。
- [zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java](evidence/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java)（1983 行）：[固定提交原文](https://github.com/zaproxy/zaproxy/blob/38ffe34a1b03fd3241e0bb233c2a083df875ee33/zap/src/main/java/org/zaproxy/zap/extension/api/CoreAPI.java)。

归档文件表与依赖边界另见 [upstream-index.md](upstream-index.md) 和 [provenance.json](../upstream/provenance.json)。
