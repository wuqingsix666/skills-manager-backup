# 调查与证据处理

用于明确选定制品的调查、比较与结果复核。当前独立库只提供研究指导与 [合成实验](offline-lab.md)；以下真实 REA 操作是后续具备对应运行环境且任务范围允许时的流程。编号对应 [sources.md](sources.md)。

## 从可回答的问题开始

把宽泛的“看懂这个应用”缩成可核验的问题，例如某 IPC channel 如何从 renderer 到 main，或两个指定 build 的一个功能边界发生了什么变化。记录用户选定的绝对路径/制品来源、版本、SHA-256、分析范围与本轮禁止的动作。先识别目标内容；不从文件后缀、附近安装目录、报告中的旧目标或 showcase 自动选目标。来源：S1。

现有 runtime 和连接可用时直接选择能够回答问题的最小静态工具；只有实际缺工具、client 拒绝或 provider unavailable 时才针对该阻塞诊断。工具不存在时继续支持的普通文件研究并记录缺口。本次学习不含 setup、全局安装、客户端注册、启动真实应用或附加进程；后续这类动作的范围需由实际任务决定。来源：S1、S2。

对未知大小的 JS 应用可在 schema 支持且服务器保留 Evidence 时用 `detail: summary`。得到 `parent_evidence_id` 后分页 inventory、选择返回的 `node_id`，再深入相关模块。summary 是完整源 Evidence 的投影，不扩大源覆盖；`source_status` 与分页耗尽也不能被改写为完整语义覆盖。来源：S1、S2、S3。

## 成功、错误和投影分别读取

Evidence-producing MCP 成功结果的 `structuredContent.normalized_result` 是规范化操作结果，`structuredContent.evidence_id` 为身份；`raw_result` 是 provider 表示或 null。保留 producer 原文并检查 `analysis_profile`（对象或 null）、provider、subject digest、locations、limitations 与 coverage。不要给原生 Evidence envelope 追加自定义字段后期待能 import；自己的报告字段放在独立报告中。来源：S2、S9。

`isError: true` 时读 text content 内规范 `{error: ...}`，成功用的 `structuredContent` 不存在；记录 error code、selected target、partial observation、cleanup 与 remediation。client UI 的截断 preview 不可当完整 JSON parse。CLI 退出 0 允许 partial 或 unknown，仍须读结果状态和 coverage。来源：S2、S8。

传输 `resource_constraint` 可能发生在分析完成并保留 Evidence 之后。优先使用返回的 retained reference / continuation 读取小 view，或导出 bundle；只有结果表明 producer 未完成或身份/输入改变，才重新生产。不要靠调高字节上限推论覆盖提升。来源：S1、S2。

## 三层结论与缺口账本

保留原始字段含义。顶层 Evidence 的 `confidence` 是 `observed | derived | inferred`；图节点/边另外有 epistemic state、authority 与 confidence。未知状态与 unavailable 不应伪填成一种 confidence。来源：S9、S4。

| 报告层 | 写什么 | 可支持的例子 | 不能越过的边界 |
| --- | --- | --- | --- |
| 观察事实 | 制品身份、原始位置、返回字段、支持证据 | 一个明确 build 的 manifest 声明了 entry，CIL 包含一个声明，AST 中出现 literal IPC channel | 代码/声明存在不证明实际执行 |
| 推导或推断 | 使用的输入、方法、authority、歧义与假设 | 从明确调用/handle 边组成静态候选功能链，或 fingerprint 对应候选模块 | 静态 resolved 或字节相同不等于行为与因果已证明 |
| 未解决问题 | 需要的证据类型、受限范围、下一步最小动作 | 动态 channel 未解析，JNI 绑定仅有路径候选，另侧版本 inventory 不完整 | 缺失、失败、未搜索范围都不是“不存在” |

每个 finding 最少保留问题、目标 digest、来源定位/Evidence ID、观察/推断类型、coverage、limitations，以及 supporting / contradicting Evidence。这是本技能的报告工作约定，不是 REA 原生 schema。写清问题是 answered、partial 还是 unresolved；给缺口选择下一项能改变结论的动作。来源：S1、S11。

`relationship_coverage: complete` 只说明 provider-observed 的 direct set 没有已知读取限制，不涵盖所有潜在 runtime edges。空 call list 且 partial / unknown 时不能说无调用；`trace_call_path.goal_status: unknown` 与 traversal exhausted 的 `not_reached` 区分处理。来源：S2、S11。

## 跨层与跨版本复核

先检查每份 producer Evidence 的目标绑定、分析范围和身份，再组合。链接 native Evidence 必须校验制品 digest；managed 工具还会比较 subject 与 normalized artifact identity；仅有可验证 Evidence ID 不足以说明这两处 identity 一致。source-map / fingerprint 匹配是推断，保留 ambiguous candidate。来源：S4、S5。

runtime corroboration 应由当前问题需要的明确捕获支持。一次调用/事件观察只支持该 capture 的观察，不证明所有路径都会执行；应用交互、process launch、设备修改、浏览器行为等按工具声明的 target / lifecycle 执行，不能扩大目标。来源：S2、S4。

## 会话保留与可重现性

同一 MCP connection 的 retained ID 可用于后续兼容 workflow。打开另一个 target 保留账本；`close_binary` 即使没有 active binary 也清空它，新 connection 有独立账本。需要之后复用时先 export 完整 bundle；缺失 ID 的 `reason: missing` 无法区分从未记录、被清空或属于另一连接。CLI 每次是独立进程，后续使用保存的完整 inline Evidence 或 bundle，不能解析另一连接的 retained ID。来源：S2、S8。

上游 `EvidenceLedger` 先验证再原子 import；相同 Evidence ID 的冲突内容被拒绝，同一 unknown 修订的冲突与过期 `expected_revision` 也被拒绝。unknown mutation Evidence 记录 analyst intent，并非答案证明。不要把“成功记了一条未知”写成“问题已经验证”。本地实验只演示少量对应不变量，未执行这些上游代码。来源：S9、S12。

结束时保留目标/版本/provider、使用的操作与参数、完整可复用 Evidence 的位置、重要原始定位、coverage、未解决列表和实际验证范围。若本任务确实打开原生 session，按其 lifecycle 完成关闭并单独记录 cleanup；观察成功与 cleanup 成功是两件事。来源：S1、S2。
