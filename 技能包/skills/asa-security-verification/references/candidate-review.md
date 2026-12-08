# 候选、反证与覆盖

来源固定于 [sources.md](sources.md) 的 Cloudflare commit。本页是面向具体问题的摘要；完整审计要读上游原流程，不能由摘要代替其执行与证据要求。

## 追踪能决定结论的路径

先写出候选不变量与最小结果：lower-trust 主体及起始权限、可控值/动作、应执行的绑定或拒绝、目标资源所属主体、最终可观察结果。随后按真实代码追踪输入、解析、identity、authorization、normalization、state 与 sink，保留 repository-relative 文件、正行号、scope 和描述。至少检查路径上最强可见控制；“这里没有检查”不等于上游也未检查。来源：C1、C3。

比较与同一结果有关的 sibling、batch、legacy、retry、cancel、migration 和 error 路径。只检查候选涉及的边界及其依赖，条件已经由源码确认或反驳就停止该支线。根因相同的多条入口可合并，但每个变体仍需建立它自己的前提和结果。来源：C3。

对于 HTTP / auth，区分操作授权和身份/请求归属：credential 除验证签名或 secret，还要绑定其角色所需 issuer、audience、client、session、principal、resource、expiry 等。仅缺 header、cookie flag、MFA 提示或 rate limit 不构成确认；缺失代理/IdP/浏览器/证书或部署事实时保留明确 blocker。来源：C6。

对于数据隔离，一条 owner/tenant 字段不证明隔离；找每条 read/write/query/key/path/policy 的实际谓词，检查 cache/search/export 等派生副本与删除、撤销、恢复后的状态。隔离或生命周期承诺必须有具体 unauthorized reader 或后续动作才能形成边界结果；外部 storage/CDN/backup policy 未知就标待验证。来源：C7。

## 先尝试推翻，再作最终判定

新 verifier 获得候选、必要架构与当前相关源，独立重读所有关键位置；不让它只看候选作者结论，也不提供另一个 verifier 的判定作锚。先重建最强 identity、权限、normalization、framework 与 containment 控制，核实入口真实可达、前提可成立、结果跨越实质边界。来源：C4。

| 状态 | 证据要求 | 保留字段或事项 |
| --- | --- | --- |
| `confirmed` | 完整源链、有边界的观察结果、全部条件及独立复核 | root cause、intended behavior、execution、remediation、severity、confidence；overall severity 不超过 demonstrated impact。 |
| `needs_validation` | 有具体源链的边界假设；一个决定性事实尚未取得，且没有源反证 | claimed root cause、blockers、至少一个适用 local 或 owner-observed deployment plan；无 severity / execution / remediation。 |
| `rejected` | 当前源、可见控制或最小观察推翻该主张 | 同一 fingerprint、原 claimed root cause、trace/evidence、准确 reason；不要把已反驳候选放进待验证队列。 |

候选尚未经过独立验证时，不放入 `findings.json`；若执行条件或预算不能完成验证，留 ledger candidate 并注明 incomplete。对状态变强或根因/trace/输入/结果/影响/severity 实质改变的最终替代记录，另找未参与先前判定的 verifier。quick profile 可以合并候选与最终记录复核，但仍须是候选作者之外的 reviewer。来源：C1、C4。

## Coverage ledger 记录事实而非进度口号

coverage unit 对应 surface × boundary × subsystem × attack class，生命周期显著时另加 lifecycle。canonical refs 由当前源对象稳定身份组成，不能含 wave、agent、verdict、severity 或行号。按上游的 NFC / RFC3986 编码产生 `coverage_id`，不要自行缩写或 slug 相同边界。来源：C2。

`planned` / `in_progress` 是待做/在做；`covered` 需要负责者、非空 reviewed paths 与 checks，且无 unresolved 或 candidate；`blocked` 是已有部分证据但还有明确 blocker；`candidate` 才携带 result fingerprints。`deferred` / `out_of_scope` 是有原因的空覆盖，不算已审过。unit 的 reviewed paths 必须是各 check 的 union；source-only check 的 artifact 为 null。来源：C2、C3。

沿用历史记录前复核当前相关源及条件。旧 confirmed 必须重验证，changed-source、needs-validation、blocked、deferred、out-of-scope 均继续作为当前工作；旧 rejected 只排除同源且未变的失败主张，不排除整条 coverage unit。重开已有证据的 unit 时保留旧 attempts，新的 owner 开始空 live evidence，不能把旧 owner 的结果冒充本轮。来源：C1、C2。

父协调者唯一写共享 ledger / findings；各 worker 的 scratch 与 retained artifacts 隔离。执行后的 scratch 视为目标控制，只有可信父侧按原 no-follow、regular-file、link-count、身份与字节上限流程提升预声明文件。无法做到时保留阻塞，不把复制到另一个目录当成可信提升。来源：C1、C3、C4。

## 执行和修复回归

上游目标执行需要 OS enforce：无外网（需要网络时只有隔离 loopback namespace）、从空 allowlist 环境启动、target/toolchain 只读、scratch-only 可写、显式 CPU/memory/process/file-size/disk/wall-clock 限制。本机未提供这些保证，不能据此执行真实目标代码或宣称有完整安全沙箱；依赖只使用已经在本地的版本。结构 JSON 实验不建立这些能力。来源：C1、C4。

最小修复针对最后可信决策点的那个不变量。按实际示例保留修复前错误结果和修复后正确拒绝/隔离，同时复核正向合法操作，以及候选涉及的状态切换或 sibling 路径。没有执行回归就写“回归方案”，不能写“修复通过”；本技能审查默认只描述修复，修改目标源须属于当前用户任务。来源：C1、C4。

## 完整审计的按需入口

用户明确要求完整代码库审计或完整报告时，读 [固定上游 SKILL.md](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/security-20261013/cloudflare--security-audit-skill/upstream/skills/security-audit/SKILL.md)：reconnaissance → coverage-led hunting → candidate validation → structured output → independent final verification → report。再按阶段读 [RECONNAISSANCE.md](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/security-20261013/cloudflare--security-audit-skill/upstream/skills/security-audit/RECONNAISSANCE.md)、[HUNTING.md](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/security-20261013/cloudflare--security-audit-skill/upstream/skills/security-audit/HUNTING.md) 和 [VALIDATION-AND-REPORTING.md](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/security-20261013/cloudflare--security-audit-skill/upstream/skills/security-audit/VALIDATION-AND-REPORTING.md)。

这次保留的是 11 文件研究子集；例如原流程的 `ATTACK-CLASSES.md` 及其它未选 companion 没有本地副本。完整请求开始前按已选 domain 从 [固定官方 tree](https://github.com/cloudflare/security-audit-skill/tree/c1c8a8c1471069fb0e188eeaff69b8e8db6564a8/skills/security-audit) 补齐必要原文并核许可/版本，不盲目运行 README 的安装命令。完整模式要保留原 setup、write isolation、预算 gate、validator 和最终 incomplete 状态要求；本技能当前没有做完整 run，也没有覆盖 ledger 运行验收。
