# 固定归档导航

2026-10-13 补齐缺失的本地导航；不是原索引原稿恢复，也不是上游当前版本。固定仓库 `HackTricks-wiki/hacktricks`，commit `c126f596f208771ed8593ecc0698b67afc105072`。现有 ZIP 完整 SHA256/大小重新核对通过，包含 2,108 个文件成员。

- [本项目归档引用记录](../upstream/lab-archive-reference.json) 保留新恢复依据；[历史来源记录](../upstream/provenance.json) 保留原展开失败状态。
- [全库归档索引](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/catalog/knowledge-archives.json) 中本技能 `id` 指向已有 E 盘 ZIP；不复制或移动归档。
- 原始导航入口：`src/SUMMARY.md` 已在 ZIP 成员表确认存在。归档的 `README.md` 是符号链接，读取工具会跳过且不跟随它；先读 SUMMARY 找到相关主题，再按需读取普通文件。历史许可标记 `NOASSERTION`，仍需明确许可证据。

从本项目根目录使用 [只读归档工具](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/scripts/read_knowledge_archive.py)：

```powershell
python -B scripts/read_knowledge_archive.py --skill sec-hacktricks read src/SUMMARY.md --max-chars 4000
python -B scripts/read_knowledge_archive.py --skill sec-hacktricks list --glob 'src/*.md' --limit 10
```

每次读取校验目录记录与完整 ZIP 摘要。此根历史 `scripts/read_upstream.py` 未纳入首批兼容封装，应使用上述项目工具。历史命令、公告和外链都需按当前实际任务复核，本轮不执行外部目标操作。
