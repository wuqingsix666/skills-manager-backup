# 离线证据链练习

这是本项目原创的 Python 标准库教学合同，用于训练“对象字节、来源位置、解释层级和未解决问题”之间的对应关系。它不是 REA parser、provider、MCP 服务或官方 Evidence 格式；生成的 `lab_ev_`、`state`、`finding` 和 `support_ids` 不能送入 REA 当作 canonical Evidence。

## 运行

在 `E:/AI-Workspace/Projects/DSH-Skills-Lab` 运行。命令使用已有完整 Python 3.12.14 runtime，避免 WindowsApps 的别名；路径失效时先确认真实 Python 的路径。

```powershell
$env:PYTHONUTF8 = '1'
& 'C:/Users/Administrator/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -B 'skills/sec-rea/scripts/offline_evidence_lab.py' --demo
& 'C:/Users/Administrator/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -B 'skills/sec-rea/scripts/test_offline_evidence_lab.py' -v
```

`--demo` 在 `research/rea-20261013/lab/demo-<随机名>/` 新建一组自制 `main.js`、`package.json` 和虚构参考文档，再保存记录、摘要和 `fixture-manifest.json`。重复运行产生新的目录，不覆盖前一组。单元测试也使用该 E 盘目录下的独立临时子目录，结束后只清除自己的临时副本。实验不会读取真实应用对象、执行目标 JavaScript、联网、启动子进程或监听器、启动原生分析引擎，也不会注册 MCP。脚本 CLI 只接受 `--demo`，没有真实目标入口。

## 本次要理解的判断

| 层级 | 本地例子 | 能证明什么 |
| --- | --- | --- |
| observation | `main.js` 第 2 行出现字符串 `"/local-ok"`，保存完整行引用及文件 SHA-256 | 当前选中文件字节中存在这个文本；不证明路由、调用或请求成功 |
| inference | 解释“这个字面值可能是一个路由”，关联原观察的精确 `lab_id` | 有支持材料的分析者解释；仍需保留静态局限 |
| unknown | “实际请求是否返回 HTTP 200”，记录未运行和所需后续证据 | 明确未解决问题；写出解决标准不会自动完成验收 |
| historical-reference | 虚构说明书写“返回 HTTP 200” | 文档写了这段文字；不是应用运行成功记录 |

目标 JS 的首行包含会抛错的教学语句，它只作为 UTF-8 文本读取。实验不是 JavaScript 语义分析：注释、字符串和不可达代码里的文本也可能被找到；没有找到一个文本不证明运行时行为不存在。`static-text` 验收只接受 self-authored fixture 的精确文本观察；`runtime-response` 在此实验中始终为 unknown，因为实验没有采集执行证据。

## 摘要绑定和改动实验

- 每条记录绑定完整 artifact 的 SHA-256、相对路径、UTF-8 格式、完整匹配行与语义 ID。校验重新读取当前文件并核对引用，因此代码有任何字节变化，旧记录都必须重新采集；即使选中文字没变，旧摘要也不能继续假装对应新对象。
- 物理根目录换名、文件字节和相对路径保持一致，不改变教学记录 ID。此教学 ID 仍包含相对路径；这与 REA 的 display-subject 排除规则并不完全相同。
- 比较报告分别展示 `bytes_changed` 和 `selected_literal_changed`。只增加注释会改变前者，不改变后者；两者都不能推成 runtime behavior change。比较要求相对文件路径一致；同字节对象换一个查询文本不能当成源码变化。不同字节下由调用者选择的两个 literal 也只是文本对照，不声称是 parser 证明的同一字段或控制流变化。
- demo 主动拒绝三类错误：内容被改却保留旧 ID、相同证据被写成有变化、对象已经改变却使用旧 digest。重新计算一个伪造记录的 ID 也不能绕过完整行引用对真实 fixture 字节的检查。
- 哈希不是数字签名，也不认证来源或分析者诚实。此工具仅对教学合同的一致性负责，不提供对抗恶意同用户并发写入的安全快照、完整 parser 校验或通用证据认证。生成 manifest 保存实际字节和摘要，便于独立复核，不是发行签名。

18 项行为测试覆盖可定位观察、内容篡改、重新哈希假引用、过时摘要、相同字节副本、真实字面值变化、只变注释、捏造变化、查询范围变动、引用类型、推断支持丢失或改变、未知解决标准、文档不能充当行为验收、缺失文本、越界路径及禁止网络/进程 API。测试通过表示这个本地教学合同的行为通过；不表示 REA CLI/MCP、真实应用、Ghidra、Hopper、Android 或 Windows 原生运行已经验收。

## 与上游字段的区别及来源

研究固定到 `morluto/rea` 的 main commit `18d56f5321c3c5d5be40c19bcb0a0f2b25c2d459`，2026-10-13 获取。它是研究快照，不冒称已安装的发行版本。逐文件字节/SHA/来源在 [source-manifest.json](../../../research/rea-20261013/source-manifest.json)，原许可和 notices 保存在该 research upstream 中；本实验没有搬运 REA 实现代码。

| 本实验 | 固定上游合同 | 解释 |
| --- | --- | --- |
| `lab_id` | `evidence_id`，`ev_<digest>` | 本实验 JSON 哈希不实现 REA canonical digest；不可互换 |
| `artifact.sha256`、`path` | `subject.digest.sha256`、`subject.local_path` 等 | 学习同一对象身份绑定；本实验只处理合成 UTF-8 文件 |
| `state: observation/inference/unknown` | Evidence `confidence: observed/derived/inferred`；未知另有 residual-unknown registry | unknown 不是官方 confidence 值；本实验未实现 derived 层、未知修订或官方 ledger |
| `finding`、`support_ids` | `normalized_result`、`evidence_links` | 教学 payload 与官方 schema 名称不同，不可直接导入 |
| 行号与完整引用 | `locations` 包括 address、artifact-path、file-offset 等 | 本实验行号不是 canonical `EvidenceLocation` 变体 |
| `synthetic-fixture`、`unresolved` | `authority` 有 shipped-artifact、controlled-replay、historical-reference、external-service、analyst-inference | 自制材料不是 shipped-artifact；无执行记录也不是 controlled-replay |

阅读来源时按问题定位：

- [官方 evidence.ts 固定源码](https://github.com/morluto/rea/blob/18d56f5321c3c5d5be40c19bcb0a0f2b25c2d459/src/domain/evidence.ts)：`subjectSchema`、`evidenceLocationSchema`、`evidenceBaseSchema`、`semanticProjection`、`parseEvidence` 明确字段、位置、置信层级、语义身份及篡改检查。
- [官方 UnknownEvidence.ts 固定源码](https://github.com/morluto/rea/blob/18d56f5321c3c5d5be40c19bcb0a0f2b25c2d459/src/application/investigation/UnknownEvidence.ts)：未知登记变更记录分析者意图，不证明答案。
- [官方 tool-design.md](https://github.com/morluto/rea/blob/18d56f5321c3c5d5be40c19bcb0a0f2b25c2d459/docs/tool-design.md) 的 Define the contract / Implement and evaluate：区分 observed、derived、inferred 与 coverage；计划和来源资料不替代执行与对应 provider lane。
- [官方 CLI 文档](https://github.com/morluto/rea/blob/18d56f5321c3c5d5be40c19bcb0a0f2b25c2d459/docs/cli.md) 的 Run a command：静态 JavaScript application 的目标是目录或 ASAR。本实验单文件 lexical 观察不是同一个 workflow。
- [官方 MCP 合同](https://github.com/morluto/rea/blob/18d56f5321c3c5d5be40c19bcb0a0f2b25c2d459/docs/mcp-contracts.md) 的 Tool results / Request scope and local effects：canonical Evidence、成功与失败、未知覆盖、请求效果与连接状态的区别。
- [官方 JavaScript reconstruction](https://github.com/morluto/rea/blob/18d56f5321c3c5d5be40c19bcb0a0f2b25c2d459/docs/javascript-artifact-reconstruction.md) 的 Public workflow / Select sources before analysis：静态读取不执行目标；未选中和未观察关系保留 unknown；summary 只缩小 delivery，不提供额外分析覆盖。
