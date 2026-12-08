# 任务检查点与实验

长任务通常只需在已有计划中保留目标、阶段状态、关键决策、验收回执和下一步。需要程序检查依赖时再采用下面的 JSON，不要求项目把现有 Markdown 全部改成此格式。

```json
{
  "schema_version": 1,
  "goal": "交付已验收的合成CSV",
  "tasks": [
    {"id": "input", "title": "确认字段合同", "status": "done", "receipt": "qa/input-check.json"},
    {"id": "export", "title": "产生CSV", "status": "in_progress", "depends_on": ["input"]},
    {"id": "verify", "title": "比较实际CSV内容", "status": "pending", "depends_on": ["export"]}
  ]
}
```

状态为 `pending`、`in_progress`、`done`、`blocked`；blocked 必须写 `reason`，done 必须写非空 `receipt` 引用。ID 唯一，依赖必须存在且无环。检查器拒绝“done/in_progress 但前置未 done”的记录，避免恢复时越过前置步骤。

在本技能目录，用实际可用的 Python 3 解释器运行：

```text
python -B scripts/inspect_plan.py <项目检查点JSON>
python -B -m unittest discover -s scripts -p test_inspect_plan.py -v
```

检查器仅读取显式给出的 JSON（上限 1 MiB、1000 任务），不会执行其中命令、访问 receipt 路径或搜索客户端会话库。有效记录 exit 0；记录错误 exit 2。`actionable` 的 start/continue 决定基于声明状态，不决定实际任务完成。

`recorded_done` 和 `all_recorded_done` 只指记录；`receipt_content_verified` 固定 false。实际交付前仍须打开所需产物/回执并核对验收条件。

本批合成素材在 [planning-verification-fixtures](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/general-skills-20261013/planning-verification-fixtures/task-checkpoint.json)。从其中检查点恢复，export 是当前可继续任务，verify 和 deliver 等待依赖。导出后的内容验收见另一入口 asa-evidence-verification；不要因 export-receipt exit 0 将未验收的数据标为完整交付。

12 个行为测试覆盖状态推进、前置约束、环路、缺失依赖、阻塞原因、非法状态与输入不变；不能把这些测试视作某个真实项目已经完成。
