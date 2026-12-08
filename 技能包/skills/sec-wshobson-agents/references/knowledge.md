# wshobson Agents：核心知识与原始资料地图

- `plugins/reverse-engineering/agents/`：reverse-engineer、firmware-analyst、malware-analyst 的任务角色。
- `plugins/reverse-engineering/skills/binary-analysis-patterns/`：二进制结构、分析模式与参考文件。
- `plugins/reverse-engineering/skills/protocol-reverse-engineering/`：从流量与字段假设还原协议；不能用单个样本推断全部状态机。
- `plugins/reverse-engineering/skills/memory-forensics/`：内存证据与取证；`anti-reversing-techniques` 处理保护机制背景。
- `plugins/security-scanning/skills/`：attack-tree-construction、sast-configuration、security-requirement-extraction、stride-analysis-patterns、threat-mitigation-mapping。
- `plugins/security-scanning/commands/`：security-dependencies、security-hardening、security-sast；Command 是客户端工作流入口，不是同名系统二进制。
- `docs/harnesses.md` 与 `tools/adapters/capabilities.py`：客户端组件、权限和模型 alias 的适配；`ARCHITECTURE.md` 解释源码结构。
- `docs/plugins.md`、`docs/agents.md`、`docs/agent-skills.md`：全库目录；完整源树保留，非安全插件不误标为安全专用。

## 继续查阅

完整固定提交源码和可读资料路径见 [上游文件索引](upstream-index.md)，来源与校验见 [provenance](../upstream/provenance.json)。离线列举、检索、读取与导出方法统一见 [工具调用说明](tool-calls.md)。外部链接、子模块或发行附件若未入档，只有指针，不能视为已镜像。
