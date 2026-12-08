---
name: cx-skill-router
description: 晨曦三层技能总入口。当需要的技能不在本会话技能索引里，或需要完整列出全部技能时使用。三层共 1418 个（活跃 44 / dsh 61 / 储备 1313）。先 search 再 path，拿到绝对路径直接 read；不要凭记忆猜技能名，也不要说「没有这个技能」。
---

# CX Skill Router（三层技能入口）

三层合计 **1418** 个，按优先级去重：

| 层 | 数量 | 路径 | 是否自动进提示词 |
|---|---|---:|---|
| active | 44 | `~/.workbuddy/skills` | 是（WorkBuddy available_skills） |
| dsh | 61 | `~/.dsh/skills` | 是（DSH 技能索引） |
| extra | 1313 | `~/.workbuddy/skills-extra` | 否，只在磁盘 |

## 调用

索引与检索是同一个内核（`cx2.skillindex`），三层一次扫完。

    python -m cx2.skillindex search <任务词...>     # 返回 slug + 相关度 + 命中词
    python -m cx2.skillindex path <slug>            # 打印 SKILL.md 绝对路径
    python -m cx2.skillindex show <slug>            # 直接打印全文
    python -m cx2.skillindex brief                  # 注入用的压缩地图
    python -m cx2.skillindex cats                   # 12 分区计数
    python -m cx2.skillindex export --out F         # 全量清单落盘
    python -m cx2.skillindex rebuild                # 技能增删后重建

外机没有 cx2 包时用兜底入口（命令相同）：

    python ~/.workbuddy/skills-extra/cxskill.py search <词> --n 20
    python ~/.workbuddy/skills-extra/cxskill.py show <slug>
    powershell -NoProfile -File ~/.dsh/cxskills/cxskill.ps1 list <正则>

## 纪律

1. **先 search 再下结论**。说「没有这个技能」之前必须跑过一次 search。
   储备层 1313 个不进提示词，但它们是**磁盘上的完整文件**，与「没有」是两回事。
2. **拿到路径直接 read 全文**，按里面的步骤做，不凭记忆复述。
   `path` 输出的是绝对路径，`read` 那个路径即可，不需要先 enable。
3. **不要为了用技能去 enable**。enable = 复制进活跃层 = 每轮都占系统提示词预算。
   只在「这个技能要连续用很多轮」时才启用；一次性任务读文件就够。
4. 增删技能目录后跑一次 `rebuild`，否则检索读的是旧索引。
5. 检索给的是候选不是结论。相关度 < 0.3 时换一组词再搜，
   中文词与英文词各试一次（库里有大量纯英文 SKILL.md）。
