# 固定来源与适配

2026-10-13 研究选定以下公开上游。原文与许可已按固定 commit 保存在独立研究库；未运行上游脚本或安装 hooks。

- **OthmanAdi/planning-with-files**，master 固定 `ff349ebe322b4f86c3416a6fbcde515f1de32e8b`，MIT，Copyright (c) 2026 Ahmad Adi。
  [上游入口](https://github.com/OthmanAdi/planning-with-files/blob/ff349ebe322b4f86c3416a6fbcde515f1de32e8b/.codex/skills/planning-with-files/SKILL.md)，[本地原文](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/general-skills-20261013/OthmanAdi--planning-with-files/upstream/.codex/skills/planning-with-files/SKILL.md)，[Codex 集成说明](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/general-skills-20261013/OthmanAdi--planning-with-files/upstream/docs/codex.md)，[摘要清单](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/general-skills-20261013/OthmanAdi--planning-with-files/source-manifest.json)。许可完整保留于 [planning-with-files-LICENSE](licenses/planning-with-files-LICENSE)。
- **obra/superpowers**，main 固定 `bb92a77741419a4ab5f06e711a283343f1ada0c3`，MIT，Copyright (c) 2025 Jesse Vincent。
  [规划上游](https://github.com/obra/superpowers/blob/bb92a77741419a4ab5f06e711a283343f1ada0c3/skills/writing-plans/SKILL.md)，[本地规划](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/general-skills-20261013/obra--superpowers/upstream/skills/writing-plans/SKILL.md)，[本地执行](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/general-skills-20261013/obra--superpowers/upstream/skills/executing-plans/SKILL.md)，[摘要清单](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/general-skills-20261013/obra--superpowers/source-manifest.json)。许可完整保留于 [superpowers-LICENSE](licenses/superpowers-LICENSE)。

适配重点为可接续的文件状态、明确交付条件和接口、单计划维护者、已执行结果与验收回执。新增依赖检查器与合成 fixture 为本项目原创。

上游 fixed 三文件、每两次浏览写文件、每任务 TDD/commit、强制特定子技能/模型、所有任务审查等是其自身工作流；本入口根据任务规模保留必要记录和验证，不把这些条款升级为用户全局要求。hook 与 session-catchup 说明是上游项目能力声明，本批没有执行，也不能证明本机 Codex 设置或 DSH 客户端能力。
