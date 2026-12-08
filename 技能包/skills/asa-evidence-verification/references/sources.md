# 固定方法来源

**obra/superpowers**，main 固定 `bb92a77741419a4ab5f06e711a283343f1ada0c3`，2026-10-13 获取，MIT，Copyright (c) 2025 Jesse Vincent。

- [verification-before-completion 原项目](https://github.com/obra/superpowers/blob/bb92a77741419a4ab5f06e711a283343f1ada0c3/skills/verification-before-completion/SKILL.md)，[本地原文](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/general-skills-20261013/obra--superpowers/upstream/skills/verification-before-completion/SKILL.md)：运行结果与完成声明对应，避免以部分检查推断全部要求。
- [systematic-debugging 本地原文](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/general-skills-20261013/obra--superpowers/upstream/skills/systematic-debugging/SKILL.md)：保留实际失败与复现条件，检查变化与组件间数据流后作针对性修复。
- [subagent-driven-development 本地原文](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/general-skills-20261013/obra--superpowers/upstream/skills/subagent-driven-development/SKILL.md)：独立审查与实现者范围分工。本入口只在独立判断有价值时使用，不默认每任务创建多层代理或指定模型。
- [Git blob/SHA/字节清单](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/general-skills-20261013/obra--superpowers/source-manifest.json)，[完整 MIT 原文](licenses/superpowers-LICENSE)。

本地适配保留实际证据先于关键完成结论的思想；根据用户任务选择检查范围，可复用同一未变内容的有效回执，不采用“每条正面表述必须在同一消息重跑全命令”的上游绝对规则。源码与上游命令属于研究资料，不赋予执行或外部修改授权。

CSV 比较器、Decimal/唯一行验收合同及合成订单为本项目原创，未执行上游程序；不是上游 validator、也不是某个真实产品的功能验收。
