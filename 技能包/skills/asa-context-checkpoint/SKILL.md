---
name: asa-context-checkpoint
description: 为长任务生成可审阅的上下文检查点，保留目标、约束、证据和未决项并在恢复前验证材料；用于跨阶段续接或交接，不用于声明已执行原生服务端压缩。
---

# 上下文检查点

在长任务阶段边界、续接或交接时，先确认仍在处理同一目标及最新用户约束。只记录任务续接需要的状态：目标、约束、已完成并核验的动作、证据路径与摘要、未决项、下一步和授权范围。不要复制整段聊天或私人核心，计划与完成事实分开。

检查点须可独立恢复工作。未知保留为未知；用户最新修正覆盖旧计划但保留变化来源。引用材料按需读取，避免把大日志重新注入上下文。恢复时重新读取实际 AGENTS.md、当前子项目说明和唯一共享记忆，再验证检查点涉及的文件；摘要变化或路径消失时先复核对应结论，不能当作旧证据仍有效。

这是人类可审阅的任务状态记录。Codex `/compact`、Responses API 的加密压缩项和本技能属于不同层次；不要声称脚本证明模型压缩质量、token节省或平台压缩功能已经启用。

- 需要结构化检查点和恢复校验时，读 [检查点合同](references/checkpoint-contract.md)。脚本只维护明确提供的状态，不自行总结聊天。
- 本地实操运行 `& "C:/Users/Administrator/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe" -B "E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/skills/asa-context-checkpoint/scripts/checkpoint_lab.py" demo`，行为测试运行 `& "C:/Users/Administrator/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe" -B "E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/skills/asa-context-checkpoint/scripts/test_checkpoint_lab.py"`。演示仅创建研究目录下的新合成子目录。
- 需要核对机制及来源时，读 [来源与边界](references/sources.md)。
