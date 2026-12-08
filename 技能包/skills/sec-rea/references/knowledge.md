# REA 知识与目标路由

当前基线为 2026-10-15 实查的正式发布 `rea-agents 6.5.0`。完整官方 skill 与六份指南来自实际 npm 包，知识文档固定于 release tag `3b79af28e80785afce9f5998d8f03289402a1847`；原文和版本差异见 [sources.md](sources.md)。下面是检索导航，不是本机全部工具可用性的承诺。

## 先识别目标和问题

| 目标/问题 | 优先方向 | 先读的本地知识 |
| --- | --- | --- |
| ASAR、JS/Electron 制品；模块、IPC、路由、版本差异 | `analyze_javascript_application`，再按返回身份选择 view/trace | [实际发布 JS 指南](../../../research/rea-20261015/npm-upstream/skills/reverse-engineer-anything/references/javascript-applications.md)、[reconstruction](../../../research/rea-20261015/upstream/docs/javascript-artifact-reconstruction.md)、[workflow](../../../research/rea-20261015/upstream/docs/javascript-application-workflows.md) |
| .NET PE/CLI 的类型、CIL、声明原生调用 | `inspect_managed_artifact` 及 focused member/boundary 工具 | [managed-code-analysis](../../../research/rea-20261015/upstream/docs/managed-code-analysis.md)；NativeAOT 需另读 [Ghidra NativeAOT](../../../research/rea-20261015/upstream/docs/ghidra-nativeaot.md) |
| APK 代码、manifest、类/方法、incoming references | `inspect_android_package`，再选具体对象 | [实际发布 Android 指南](../../../research/rea-20261015/npm-upstream/skills/reverse-engineer-anything/references/android-applications.md)、[Android](../../../research/rea-20261015/upstream/docs/android-analysis.md)、[资源](../../../research/rea-20261015/upstream/docs/apktool-resource-analysis.md) |
| Native executable/library、archive inventory 或提取 | 对 active-target 工具先 `open_binary`；target-free 工具按明确路径输入 | [实际发布 native 指南](../../../research/rea-20261015/npm-upstream/skills/reverse-engineer-anything/references/native-and-artifacts.md)、[native investigation](../../../research/rea-20261015/upstream/docs/native-investigation.md)、[IDA](../../../research/rea-20261015/upstream/docs/ida-provider.md)、[Ghidra](../../../research/rea-20261015/upstream/docs/ghidra-provider.md) |
| 固件镜像、区域分析或请求的解包 | `inspect_firmware_regions` / `extract_firmware`；读取 Linux/Binwalk/Unblob 条件 | [firmware-analysis](../../../research/rea-20261015/upstream/docs/firmware-analysis.md) |
| 用户选定浏览器/Electron 页面、已请求的运行观察 | 根据任务选 inventory、被动捕获或声明 actions 的 scenario | [实际发布 runtime 指南](../../../research/rea-20261015/npm-upstream/skills/reverse-engineer-anything/references/runtime-observation.md)、[browser](../../../research/rea-20261015/upstream/docs/browser-observation.md)、[Electron](../../../research/rea-20261015/upstream/docs/electron-observation.md)、[fuses](../../../research/rea-20261015/upstream/docs/electron-fuses.md) |
| 保存的 HAR/SAZ/mitmproxy/qlog/PCAP、逻辑信号 | 先按格式与工具 schema 选择离线 capture/decoder 检索 | [web captures](../../../research/rea-20261015/upstream/docs/web-network-captures.md)、[packet captures](../../../research/rea-20261015/upstream/docs/packet-captures.md)、[PCAP summaries](../../../research/rea-20261015/upstream/docs/pcap-analysis.md)、[signals](../../../research/rea-20261015/upstream/docs/signal-recordings.md) |
| 明确的 WASM/EVM 字节或 Go/Rust 元数据 | 选相应 target-free inspection；保持 decoded/static/inferred 边界 | [WASM](../../../research/rea-20261015/upstream/docs/wasm-artifacts.md)、[EVM](../../../research/rea-20261015/upstream/docs/evm-bytecode.md)、[Go](../../../research/rea-20261015/upstream/docs/go-binaries.md)、[Rust](../../../research/rea-20261015/upstream/docs/rust-binaries.md) |
| 明确的 SQLite 静止快照、ELF 布局或历史 core | schema/selected rows、离线静态布局、已记录 crash 证据 | [SQLite](../../../research/rea-20261015/upstream/docs/sqlite-databases.md)、[binary diagnostics](../../../research/rea-20261015/upstream/docs/binary-diagnostics.md)、[recorded crash](../../../research/rea-20261015/upstream/docs/recorded-crashes.md) |

## 影响结论的关键区别

先用实际可用工具与 schema。`binary_session` 的分组 availability 区分当前 target/provider/host/client 条件；`tools/list` 的完整目录不保证每个操作可调用。现成工具可用时直接完成用户调查，只有真实阻塞才读 [connection-and-recovery](../../../research/rea-20261015/npm-upstream/skills/reverse-engineer-anything/references/connection-and-recovery.md)。新增技能或离线工具包不会注册 MCP，也不会更换正在运行的 server。

对大 JS 应用先 summary，再用返回的 `parent_evidence_id` 与 `node_id` 取有限 view；不要因 transport 超限或客户端 preview 截断重复 producer。retained Evidence 属于当前连接，`close_binary` 会清空；需要跨会话复用时先 export 完整 bundle。详见 [MCP 合同](../../../research/rea-20261015/upstream/docs/mcp-contracts.md)和[实际发布 Evidence 指南](../../../research/rea-20261015/npm-upstream/skills/reverse-engineer-anything/references/evidence-workflows.md)。

静态可达、执行观察与因果证明分别记录。跨 native 链接要匹配制品 digest；跨版本保留匹配歧义与两侧覆盖边界。ASAR integrity 失败、partial、unknown、unavailable 和截断不能转换为“已完成”或“不存在”。不要把 inventory、反编译文本或推断接口当成运行时效果。

Node 通用范围为 `^22.19.0 || ^24.11.0 || >=26.0.0`，而 SQLite inspection 另需提供 native SQLite limits 的 Node 24.x >=24.15 或 26+。Android、native、firmware、PCAP 等分别读取对应引擎、宿主和匹配 native controls 条件；不能从一个平台工具成功推论所有工具可用。平台特定前提以对应原文和当前 schema 为准。

发布文档说明 `dsh` setup client 从 6.5.0 加入。此事实不说明我们的 DSH 3.2.x/3.3.0 已注册 REA、API 已连通或引擎已验收；客户端普通技能/知识资料同步是另一个交付项。当前 main 领先正式发布 172 commits，本次不据它宣称发布包新增能力。

## 离线读取与检索

在技能目录所在完整资料包中使用已有 Python，reader 按自己的位置解析根目录，迁移到新的 E 盘快照后仍可读取。它只读 manifest 白名单，逐文件校验字节数、SHA256 与 Git blob，不联网、不执行上游代码。

```powershell
python -B skills/sec-rea/scripts/read_knowledge.py --list
python -B skills/sec-rea/scripts/read_knowledge.py --search NativeAOT --limit 8
python -B skills/sec-rea/scripts/read_knowledge.py --read docs/sqlite-databases.md --max-lines 100
python -B skills/sec-rea/scripts/read_knowledge.py --source npm --read skills/reverse-engineer-anything/SKILL.md --max-lines 80
python -B skills/sec-rea/scripts/read_knowledge.py --verify
python -B skills/sec-rea/scripts/read_knowledge.py --source npm --verify
```

`python` 应指向可用完整解释器，不能把 WindowsApps 占位别名当成功运行；本机本轮实际使用 `C:/Users/Administrator/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`。文件读取支持 `--start-line` 和 1–500 行窗口；搜索结果上限 1–100，命中上限会明确标记，有限搜索不能证明完整 REA 功能不存在。
