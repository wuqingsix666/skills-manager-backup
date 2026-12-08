# Codex Security：独立项目分析

[openai/codex-security](https://github.com/openai/codex-security/tree/f9ef782fefe0a0872d89c4c4fe14d1bd3e35d363)，固定提交 `f9ef782fefe0a0872d89c4c4fe14d1bd3e35d363`，快照日期 2026-10-09。

Codex Security 的仓库同时含 CLI、TypeScript SDK、Codex 插件、MCP App、GitHub Action 与容器工作流。README.md:3-17 定义发现、验证、修复、策略草稿、威胁模型、finding 管理和导出能力；不是 IDA/Ghidra 式二进制逆向环境。
项目级扫描可按仓库、路径或 Git 变更分范围；深扫描会并行 discovery workers。候选 findings 经验证与风险分析后再进入修复和复核。插件 skills 涵盖 attack-path-analysis、finding-discovery、validation、fix-finding、verify-fix 等 15 个任务；完整接口和代码保留。
输入为仓库路径、diff、候选 finding、策略和支持文档。输出是本地扫描记录、报告、finding 结构、威胁模型、补丁与导出；生成 policy 草稿不会自动安装为目标仓库指导文件。
README.md:21-22 要求 Node 22.13.0+（22.x）、24.x 或 26.x，Python 3.10+（3.10 需 tomli）。身份与 provider 由当前安装配置决定；部分请求和受保护 findings 需要 Trusted Access for Cyber（README.md:70-71）。不能承诺所有 GitHub 用户都能调用全部模型能力。
预览 findings service 与外部 embedding/provider 会有各自网络和数据边界；扫描本地不等于模型输入绝不外发。适合源码安全与 CI 复核；分析质量仍受覆盖、构建、模型和环境限制，原始源码归档不含云端服务与所有模型。

## 原始证据

本文引用的文件路径均相对于该上游仓库，行号来自固定快照。可读副本位于 `references/upstream/`；未展开的大文件在 ZIP 内。路径与内容可用工具接口页的自带 helper 核验。

## 继续查阅

完整固定提交源码和可读资料路径见 [上游文件索引](upstream-index.md)，来源与校验见 [provenance](../upstream/provenance.json)。离线列举、检索、读取与导出方法统一见 [工具调用说明](tool-calls.md)。外部链接、子模块或发行附件若未入档，只有指针，不能视为已镜像。
