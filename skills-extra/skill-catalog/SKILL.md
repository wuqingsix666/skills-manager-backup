---
name: skill-catalog
description: "本机技能库检索入口。当需要判断\"有没有某项能力/某个技能\"、当前技能列表里没找到合适的、或任务涉及小众领域（CTF、AD 域、云原生攻击、威胁情报、取证、SCADA、硬件、无线电等）时使用。磁盘常备 1629 个技能，活跃层 247 个自动可见，其余 1382 个用本技能的命令按需取出。"
---

# 技能库检索

本机装了两层技能，共 1629 个：

| 层 | 路径 | 数量 | 是否自动可见 |
|---|---|---|---|
| 活跃层 | `C:\Users\Administrator\.workbuddy\skills\` | 247 | 是（system prompt 的 available_skills） |
| 储备层 | `C:\Users\Administrator\.workbuddy\skills-extra\` | 1382 | 否，按需取 |

储备层不是"没装"，是**没占 prompt**。能力全在磁盘，一条命令就能读到全文。

## 命令

```bash
CX="C:/Users/Administrator/.workbuddy/skills-extra/cxskill.py"

python "$CX" stats                     # 两层各多少
python "$CX" search 脱壳 内核 提权      # 多关键词 OR 检索，★ 表示已在活跃层
python "$CX" search yara --n 30        # 限制条数
python "$CX" show <slug>               # 打印该技能 SKILL.md 全文（默认前 80 行）
python "$CX" list --layer extra        # 列储备层
python "$CX" enable <slug>             # 复制到活跃层（下一轮进 available_skills）
python "$CX" disable <slug>            # 从活跃层移除
python "$CX" index --rebuild           # 增删技能后重建索引
```

## 用法约定

1. 接到任务先想有没有对口技能：`search` 三五个关键词，别只看名字，description 里常有中文触发词。
2. **命中就直接 `show` 读全文，不用先 enable**。`show` 是一次文件读，比切技能快。
3. 只有当某技能会被反复用（同一会话里第三次用到）才 `enable`，让它进下一轮的可用列表。
4. `enable` 之后需要重启客户端才生效，当前轮次仍用 `show`。

## 储备层覆盖的领域

逆向与脱壳链、Web 攻击链（24 环）、域渗透链、云攻击链、免杀规避链、数据渗出链、
社工钓鱼链、Linux/Windows 提权链、移动攻击链、爆破与凭证链、情报链、靶场链、
CTF 五科（crypto/pwn/reverse/web/misc）、威胁建模 STRIDE、ATT&CK 映射、
紫队原子测试、取证与内存分析、SCADA/OT、硬件与无线电、AI 安全红队、
安全报告生成（Markdown/Word/PDF/HTML 四套模板）、代码审计流水线（Java/PHP/Node）。

按 `search` 找不到就 `list --layer extra` 全量翻，1629 条一次列得完。
