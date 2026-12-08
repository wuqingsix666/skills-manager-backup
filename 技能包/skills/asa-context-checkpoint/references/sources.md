# 来源与边界

2026-10-13 实际打开的官方说明：[桌面 slash commands](https://learn.chatgpt.com/docs/reference/slash-commands)、[Responses compaction](https://developers.openai.com/api/docs/guides/compaction)、[Skills 渐进加载](https://learn.chatgpt.com/docs/build-skills)。动态文档核验记录见本库 research/CODEX_CAPABILITY_CONTRACTS.md。

本技能、合成场景和 stdlib 脚本为本库原创适配。它保存人读任务状态；服务端加密压缩项不是 Markdown 检查点，脚本不能开启该平台能力。

GitHub 检索在当前 Codex 技能清单核验完成后开始，固定来源已校验 Git blob、SHA256 和字节数：

- [Agent-Skills-for-Context-Engineering/context-compression](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/9ff0c99108b36d3b886defd825d8ac1f47dba374/skills/context-compression/SKILL.md)：借鉴结构化续接与证据轨迹思路，采用任务边界；没有采用来源中的压缩比、阈值或模型基准为本库测试结论。MIT 原文见 [upstream-license.txt](upstream-license.txt)，精选原文在 [研究副本](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/general-skills-20261013/muratcankoylan--Agent-Skills-for-Context-Engineering/upstream/skills/context-compression/SKILL.md)。
- [openai/codex/compact.rs](https://github.com/openai/codex/blob/f82e36592278a0a782fb0d0fc97e5fa10e832ac2/codex-rs/core/src/compact.rs)：精选源码显示生命周期和替代历史，不是普通技能目录。Apache-2.0 及 NOTICE 保存在 [源记录](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/general-skills-20261013/openai--codex/source-manifest.json)。main 固定 commit 未证明与本机 CLI 构建完全一致；未编译或执行上游。
