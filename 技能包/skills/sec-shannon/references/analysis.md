# Shannon：独立项目分析

[KeygraphHQ/shannon](https://github.com/KeygraphHQ/shannon/tree/2468b67d9e40d70d0b189462c5041c24e1dc886c)，固定提交 `2468b67d9e40d70d0b189462c5041c24e1dc886c`，快照日期 2026-10-09。

Shannon 是由 Keygraph 维护的源码感知 Web/API 自主渗透 Agent。README.md:73-78 描述源码分析结合浏览器和命令行动态测试；:236-255 明确本仓库 OSS 针对有源码的应用，商业版另含无源码黑盒等能力。必须保留这个分界。
架构由 reconnaissance/vulnerability analysis 与 agentic security code analysis 两条输入路线产生候选，经过 finding reconciliation 合并/去重进入 exploitation agents；可演示的发现进入报告和 CI gate（README.md:259-293）。每次扫描有临时 Docker worker 与隔离 workspace。
输入包括本地源码、运行 URL、配置、测试凭据与模型设置。输出是本地工作区、运行日志、证据、Markdown/PDF/JSON/SARIF；报告只收可复现动态验证发现的原则能减低噪声，但可能遗漏不易验证或模型未探索的问题。
README.md:130-135 要求 Docker、Node.js 18+ 与模型身份，CI 还需 Docker Compose v2。支持 provider/兼容接口和自托管模型，但能力、成本、数据传输与 provider 安全访问要求不同。
适合开发期与 CI 的源码感知应用测试；不替代专家、二进制逆向或全生命周期治理。完整源码归档不包括模型、worker 镜像与商业平台；AGPL-3.0 许可与商业许可需分别理解。

## 原始证据

本文引用的文件路径均相对于该上游仓库，行号来自固定快照。可读副本位于 `references/upstream/`；未展开的大文件在 ZIP 内。路径与内容可用工具接口页的自带 helper 核验。

## 继续查阅

完整固定提交源码和可读资料路径见 [上游文件索引](upstream-index.md)，来源与校验见 [provenance](../upstream/provenance.json)。离线列举、检索、读取与导出方法统一见 [工具调用说明](tool-calls.md)。外部链接、子模块或发行附件若未入档，只有指针，不能视为已镜像。
