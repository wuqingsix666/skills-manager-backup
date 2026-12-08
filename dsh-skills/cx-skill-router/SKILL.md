---
name: cx-skill-router
description: 晨曦三层技能总入口。当需要的技能不在本会话技能索引里（储备层 .workbuddy/skills-extra 有 1820 个 SKILL.md），或需要完整列出全部技能时使用。执行 cxskill.ps1 的 list/cat/path，不要凭记忆猜技能名。
---

# CX Skill Router（三层技能入口）

去重后 1567 个，三层：

| 层 | 数量 | 路径 | 是否自动进提示词 |
|---|---|---|---|
| dsh | 88 | C:\Users\Administrator\.dsh\skills | 是（下轮会话起） |
| active | 43 | C:\Users\Administrator\.workbuddy\skills | 是（WorkBuddy 自动索引） |
| extra | 1820 个 SKILL.md | C:\Users\Administrator\.workbuddy\skills-extra | 否，只在磁盘 |

## 调用

    $R = "C:\Users\Administrator\.dsh\cxskills\cxskill.ps1"
    powershell -NoProfile -ExecutionPolicy Bypass -File $R list "<正则>"   # 检索 name+description
    powershell -NoProfile -ExecutionPolicy Bypass -File $R cat <技能名>      # 打印完整 SKILL.md
    powershell -NoProfile -ExecutionPolicy Bypass -File $R path <技能名>     # 打印三层命中路径
    powershell -NoProfile -ExecutionPolicy Bypass -File $R stats             # 各层计数
    powershell -NoProfile -ExecutionPolicy Bypass -File $R rebuild           # 目录变动后重建索引

PATH 已加 C:\Users\Administrator\.dsh\cxskills，新开 shell 可直接 cxskill list <正则>。

## 纪律

1. 先 list <正则> 再下结论；说「没有这个技能」之前必须跑过一次。
2. cat <名> 取全文后按里面的方法做，不得凭记忆复述。
3. extra 层就是普通文件，path <名> 拿到绝对路径后直接 read 同样有效。
4. 增删技能目录后跑一次 rebuild，index.tsv 与 SKILLS.md 一起刷新。
5. 总表：C:\Users\Administrator\.dsh\cxskills\SKILLS.md。
