# 本批来源与许可

观察时间 2026-10-13。下面是公开来源的导航及完整性清单，原文位于清单的 localPath；当前本机实际可用技能清单另外保存在 [CODEX_AVAILABLE_SKILLS.md](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/catalog/CODEX_AVAILABLE_SKILLS.md)。没有复制本机技能正文。

| 来源 | 固定 commit | 用途与许可 |
| --- | --- | --- |
| [OpenAI Skills](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431) | 49f948faa9258a0c61caceaf225e179651397431 | 已弃用的历史示例；逐技能 LICENSE.txt，各项分别核验，不作仓库许可统一推断。 |
| [OpenAI Plugins](https://github.com/openai/plugins/tree/0722921d5542fc593105c27bd52630babd8b8c2a) | 0722921d5542fc593105c27bd52630babd8b8c2a | 当前公共插件导航及两项 Notion 知识技能（MIT/Notion署名）；未下载其他无明确许可的技能正文。 |
| [OpenAI Codex](https://github.com/openai/codex/tree/f82e36592278a0a782fb0d0fc97e5fa10e832ac2) | f82e36592278a0a782fb0d0fc97e5fa10e832ac2 | Apache-2.0 + NOTICE；公开核心机制研究，main不等同本机CLI安装的确切commit。 |
| [OpenAI Agents Python](https://github.com/openai/openai-agents-python/tree/f53c62451c7f34c15f0c87fa745e05404025420f) | f53c62451c7f34c15f0c87fa745e05404025420f | MIT；SDK消息历史、压缩和工作区记忆机制，未配置/运行SDK。 |
| [Context Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/tree/9ff0c99108b36d3b886defd825d8ac1f47dba374) | 9ff0c99108b36d3b886defd825d8ac1f47dba374 | MIT/Context Engineering Agent Skills Contributors；接续、检索、协作评估方法。 |
| [Superpowers](https://github.com/obra/superpowers/tree/bb92a77741419a4ab5f06e711a283343f1ada0c3) | bb92a77741419a4ab5f06e711a283343f1ada0c3 | MIT/Jesse Vincent；计划、验证、调试与委派的公共方法，未安装hook。 |
| [Planning with Files](https://github.com/OthmanAdi/planning-with-files/tree/ff349ebe322b4f86c3416a6fbcde515f1de32e8b) | ff349ebe322b4f86c3416a6fbcde515f1de32e8b | MIT/Ahmad Adi；文件规划与恢复方法，未读用户session stores或启用hook。 |

统一选取范围 [selection.json](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/general-skills-20261013/selection.json)；每个 `research/general-skills-20261013/<owner--repo>/source-manifest.json` 保留原文路径、URL、Git blob、SHA256、字节及未执行状态。仅取得57精选文件，不是整库导入。本技能helper为独立原创实现，不是这些项目的官方验证工具。
