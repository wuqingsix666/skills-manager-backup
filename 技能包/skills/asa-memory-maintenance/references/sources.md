# 来源与边界

2026-10-13 实际核验官方 [Codex Memories](https://learn.chatgpt.com/docs/customization/memories)、[AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)、[Agents SDK sandbox memory](https://developers.openai.com/api/docs/guides/agents/sandboxes)。文档适用范围与未知见本库 research/CODEX_CAPABILITY_CONTRACTS.md。

维护流程、JSON格式和 stdlib 合成练习为本库原创。Codex 本地后台生成、SDK 会话消息历史、SDK 工作区记忆和本项目共享记忆属于不同实现及控制面，不能互相冒认启用状态。

GitHub 在当前技能清单核验后检索，固定来源已校验 Git blob、SHA256 和字节数：

- [Agent-Skills-for-Context-Engineering/memory-systems](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/9ff0c99108b36d3b886defd825d8ac1f47dba374/skills/memory-systems/SKILL.md)：借鉴有效期及保留失效历史的思想；没有安装向量库、语义检索框架或沿用来源基准分数。MIT 原文见 [upstream-license.txt](upstream-license.txt)；[精选原文](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/general-skills-20261013/muratcankoylan--Agent-Skills-for-Context-Engineering/upstream/skills/memory-systems/SKILL.md)。
- [openai/openai-agents-python/docs/sandbox/memory.md](https://github.com/openai/openai-agents-python/blob/f53c62451c7f34c15f0c87fa745e05404025420f/docs/sandbox/memory.md)：SDK 渐进读取及提取/整合模式，MIT。精选文档、示例、许可证与摘要见 [源记录](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/general-skills-20261013/openai--openai-agents-python/source-manifest.json)，未运行 SDK 或调用模型。
- [openai/codex memories lib.rs](https://github.com/openai/codex/blob/f82e36592278a0a782fb0d0fc97e5fa10e832ac2/codex-rs/ext/memories/src/lib.rs)：独立运行层模块及工具命名，Apache-2.0+NOTICE。不是本项目候选 JSON 协议；main 不能证明当前桌面 Memories 已启用。
