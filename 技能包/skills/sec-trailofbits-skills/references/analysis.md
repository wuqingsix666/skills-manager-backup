# Trail of Bits Skills：独立项目分析

[trailofbits/skills](https://github.com/trailofbits/skills/tree/82fe8226252622fa807643bdca1710901198553a)，固定提交 `82fe8226252622fa807643bdca1710901198553a`，快照日期 2026-10-09。

Trail of Bits Skills 是专业审计和开发工作流 marketplace，README.md:1-3 明确是 Claude Code 插件市场并支持 Codex 兼容加载。内容包括审计方法、专用脚本、静态分析、测试与验证，不是单一全自动扫描引擎。
架构以 `.claude-plugin/marketplace.json` 登记插件，`plugins/<name>/` 保存技能及配套 references/scripts；不同插件内部可有多个技能。README.md:50-139 按智能合约、代码审计、恶意软件、验证、逆向、移动、开发等领域列出入口；部分开发和团队管理插件不是安全技能。
输入是本地仓库、代码 diff、候选漏洞、规范、构建配置或二进制调试信息。输出包括风险证据、变体位置、SARIF、规则或测试方案；具体格式取决于插件，不能统一承诺每个任务都输出 SARIF。
依赖按插件变化：CodeQL、Semgrep、模糊测试器、编译器、Lean、YARA 等不由文本技能自动提供。优势是细化的审计和反误报流程；限制是执行成本、环境构建、解析精度与模型判断。
该快照为 CC-BY-SA-4.0（README.md:158-160）。本包装保存原始结构、来源与许可；对派生文档的许可处理由总包记录，不用一个 MIT 标签覆盖全部来源。

## 原始证据

本文引用的文件路径均相对于该上游仓库，行号来自固定快照。可读副本位于 `references/upstream/`；未展开的大文件在 ZIP 内。路径与内容可用工具接口页的自带 helper 核验。

## 继续查阅

完整固定提交源码和可读资料路径见 [上游文件索引](upstream-index.md)，来源与校验见 [provenance](../upstream/provenance.json)。离线列举、检索、读取与导出方法统一见 [工具调用说明](tool-calls.md)。外部链接、子模块或发行附件若未入档，只有指针，不能视为已镜像。
