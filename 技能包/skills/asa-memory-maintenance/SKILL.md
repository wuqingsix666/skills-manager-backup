---
name: asa-memory-maintenance
description: 维护经来源核验的项目记忆，筛选稳定事实、追踪用户确认并处理过期与冲突；用于用户要求记录、更新或复盘项目经验，不用于擅自启用 Codex 后台记忆或复制私人会话。
---

# 项目记忆维护

读取项目规定的唯一记忆正文和近期状态。将新证据拆成候选记录，保留来源、观察时间、有效范围及确认状态；区分已验证事实、用户确认、推断、计划和未解决问题。记忆应缩短下次核验路径，不重复整个聊天，也不存凭据、真实账户明细或私人核心。

对同主题冲突，先看新用户指令及证据适用范围。没有明确确认或复核时保留冲突并报告未知；不能用“最近生成”自动替代已确认事实。确认后追加更正及被覆盖记录的引用，保留追溯。准备写入前重读最新记忆，使用项目既有追加机制，避免覆盖其他任务。

在 DSH-Skills-Lab，真实共享正文只有 `shared-memory/PROJECT_MEMORY.md`，使用主项目 `scripts/Add-ProjectMemory.ps1`。本技能的练习只处理合成 JSON；不创建第二份真实 MEMORY.md，不修改 Codex Memories 设置或后台生成文件。Codex 本地后台记忆是否启用需要平台证据，不能从此技能存在推断。

- 做候选筛选或冲突处理时，读 [维护与练习合同](references/maintenance-contract.md)。
- 本地演示运行 `& "C:/Users/Administrator/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe" -B "E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/skills/asa-memory-maintenance/scripts/memory_lab.py" demo`，行为测试运行 `& "C:/Users/Administrator/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe" -B "E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/skills/asa-memory-maintenance/scripts/test_memory_lab.py"`。脚本不访问真实共享记忆。
- 比較 Codex/SDK 的记忆机制时，读 [来源与边界](references/sources.md)。
