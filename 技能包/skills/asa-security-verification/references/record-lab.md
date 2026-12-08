# 本地 findings 记录结构实验

这是对原 validator 的 JSON 合同验收，未执行被审计应用、未证实漏洞，也未验证 coverage ledger、完整审计或 OS 沙箱。输入源 [report.ts](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/security-20261013/validation-lab/fixture/src/report.ts) 为自制只读展示材料；[valid-needs-validation.json](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/security-20261013/validation-lab/valid-needs-validation.json) 是教学记录，不是实际产品 finding。

实际原文件：Cloudflare `c1c8a8c1471069fb0e188eeaff69b8e8db6564a8` 的 `validate-findings.cjs` 与 `report-schema.json`。运行前全文审阅：仅 fs/path/util 与 JSON/schema 逻辑，没有网络、child process、dependency acquisition 或写文件操作。自制 [run-findings-lab.cjs](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/research/security-20261013/validation-lab/run-findings-lab.cjs) 只读取固定本地 validator/schema 和 4KiB 内的自制 JSON，调用原 `exports.validateDocument`；不改原代码或其 OS 安全常量。

从项目根可复跑：

```powershell
Set-Location -LiteralPath 'E:/AI-Workspace/Projects/DSH-Skills-Lab'
& 'C:/Program Files/nodejs/node.exe' 'research/security-20261013/validation-lab/run-findings-lab.cjs'
```

结果为 stdout JSON；`passed: true` 仅表示下面五个接受/拒绝预期都满足，不能作发现有效性的结论。

| 案例 | 原函数实际结果 | 检查的合同 |
| --- | --- | --- |
| 合法 `needs_validation` | 接受，0 errors | 独立 branch、有 trace/evidence/blockers 与适用 plan，无 severity |
| `needs_validation` 附 severity | 拒绝 | 待验证记录禁止 severity；strict schema 不接额外字段 |
| 缺 `blockers` | 拒绝 | 决定性的缺失事实不能省略 |
| source path 为 `../outside.ts` | 拒绝 | source path 需安全的 repository-relative 表示 |
| 多段 trace 第一项为 propagation | 拒绝 | trace 应由 entrypoint 到 sink，中间才是 propagation |

回执 [security-verification-lab.json](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/qa/security-verification-lab.json) 保存实际结果和原 validator / schema / fixture SHA-256。原 validator 只查字段、paths/lines 的格式及有限记录语义；不会读 trace 引用文件去确认源事实或复现边界结果。合法的记录可以描述错误主张，仍须独立源复核。

## 原 CLI 的 Windows 阻塞

原 CLI 被实际调用过：

```powershell
& 'C:/Program Files/nodejs/node.exe' 'research/security-20261013/cloudflare--security-audit-skill/upstream/skills/security-audit/validate-findings.cjs' 'research/security-20261013/validation-lab/valid-needs-validation.json'
```

本机原生 Windows 返回 exit 1：`OS no-follow and nonblocking input protection is unavailable`。因此原 CLI 文件准入路径未验收；exported function 的内存模式不证明该路径可用，也不替代它的文件保护。没有 monkeypatch flags、删检查或让失败改成成功。要验收原 CLI，需其支持这些文件保护的实际环境再运行，仍只处理合成记录。

schema 区分 `blockers`（needs-validation finding）和 `unresolved`（coverage ledger）；不能把二者互换。原 CLI 的 input/file/resource 防线与纯内存 `validateDocument` 校验是不同层，本实验仅建立后一层的五个行为结果。
