# 来源、版本与许可

2026-10-15 核验 `morluto/rea` 与官方 npm `rea-agents`。本技能的中文摘要为项目维护内容，上游原文按实际字节保存；不把文档收录或包下载当作运行验收。

## 三条版本线

| 版本线 | 固定身份与本地证据 | 可以说明什么 |
| --- | --- | --- |
| 最新正式发布 | npm `6.5.0`；GitHub tag `rea-agents-6.5.0` → `3b79af28e80785afce9f5998d8f03289402a1847`；2026-10-14 发布 | 本次技能与知识基线。npm 公开元数据没有 `gitHead`；取得的 npm provenance 声明同一 source commit，但未独立验证 Sigstore 签名链。 |
| 实际 npm skill | [原文入口及全部六份指南](../../../research/rea-20261015/npm-upstream/skills/reverse-engineer-anything/SKILL.md)；[成员清单](../../../research/rea-20261015/npm-source-manifest.json)；[包核验](../../../research/rea-20261015/npm-package-verification.json) | 7 文件、70,160 字节。下载的官方 `.tgz` 实核 npm SHA512 integrity 与 SHA1 shasum；逐成员 SHA256、Git blob 摘要留存。 |
| 同期 main | `b3b5c8b1334cae6b5c0644e4c5750a1e075646cd`，2026-10-15T12:23:43Z；[版本元数据](../../../research/rea-20261015/metadata.json)及[compare](../../../research/rea-20261015/release-to-main.json) | 相对发布 tag 已领先 172 commits；没有将该 main 的新增功能归入 6.5.0 或冒充已发布能力。 |

实际 npm 的 `SKILL.md` 比 tag 原文多 `tool_count: 207`，并由发布构建将 `@latest` 替换为 `@6.5.0`；六份 references 均与 tag 字节相同。[完整 diff](../../../research/rea-20261015/release-skill-to-npm.diff)保留。207 是包内元数据，未在本轮连接服务器或对 207 个工具作功能验收。

完整知识正文保存在 [upstream](../../../research/rea-20261015/upstream/README.md)，共 113 文件、3,634,535 字节，包含上游 skill 完整目录、`docs/` 全部文本、README、package 元数据、许可/第三方 notices 及五份证据合同源码。逐文件 `path/localPath/Git blob SHA/SHA256/bytes` 在 [source-manifest.json](../../../research/rea-20261015/source-manifest.json)。仅排除两张文档 PNG（共 1,404,553 字节），未复制完整运行时代码、依赖或分析引擎。

官方工具包独立保存在 [rea-agents-6.5.0.tgz](../../../research/rea-20261015/package/rea-agents-6.5.0.tgz)，5,634,033 字节，SHA256 `531717a06e92ca651aab52691190f916fac044272c01f875e22c5e293218e699`。这是离线分发文件，不是已安装或已启动的运行时；原知识库目录中的实体归档与客户端资料副本由各自同步清单记录。

## 按问题定位原文

下表保留中文摘要使用的 S1–S12 编号；全部文件均固定于上述正式发布 tag，实际发布 skill 另有 npm 成员来源。

| 编号 | 本地知识文件 | 支持范围 |
| --- | --- | --- |
| S1 | [实际 npm skill](../../../research/rea-20261015/npm-upstream/skills/reverse-engineer-anything/SKILL.md)及其六份 references | 目标路由、调查规划、连接恢复、分页、证据处理。 |
| S2 | [MCP contracts](../../../research/rea-20261015/upstream/docs/mcp-contracts.md) | 规范结果、错误、retained lifetime、availability、请求效果与范围。 |
| S3 | [JS artifact reconstruction](../../../research/rea-20261015/upstream/docs/javascript-artifact-reconstruction.md) | 静态 JS/ASAR、选定来源、summary、integrity 与 partial。 |
| S4 | [JS workflows](../../../research/rea-20261015/upstream/docs/javascript-application-workflows.md)及[Application Graph](../../../research/rea-20261015/upstream/docs/javascript-application-graph.md) | 功能链、semantic trace、native handoff、跨版本配对与歧义。 |
| S5 | [Managed analysis](../../../research/rea-20261015/upstream/docs/managed-code-analysis.md) | PE/CLI/CIL、MVID/token、P/Invoke 与 native 边界。 |
| S6 | [Android analysis](../../../research/rea-20261015/upstream/docs/android-analysis.md) | JADX/JDK、APK 身份、overload、静态引用与覆盖限制。 |
| S7 | [Windows Ghidra P0](../../../research/rea-20261015/upstream/docs/windows-ghidra-p0.md)及[Ghidra provider](../../../research/rea-20261015/upstream/docs/ghidra-provider.md) | 平台与 provider 条件，不能迁移上游测试数字为本机结果。 |
| S8 | [CLI](../../../research/rea-20261015/upstream/docs/cli.md)及[installation](../../../research/rea-20261015/upstream/docs/installation.md) | 独立 CLI、provider、输出/退出码、setup 与实际连接边界。 |
| S9 | [evidence.ts](../../../research/rea-20261015/upstream/src/domain/evidence.ts)及[evidenceInputContracts.ts](../../../research/rea-20261015/upstream/src/contracts/evidenceInputContracts.ts) | 原生 Evidence 字段、authority、identity 与输入合同；仅作静态源码知识。 |
| S10 | [package.json](../../../research/rea-20261015/upstream/package.json)、[npm 元数据](../../../research/rea-20261015/npm-latest.json)、[GitHub release](../../../research/rea-20261015/github-release.json) | 正式版本、Node 范围与来源对应。 |
| S11 | [Tool design](../../../research/rea-20261015/upstream/docs/tool-design.md) | 观察/推导/推断、关系覆盖与真实引擎评估。 |
| S12 | [EvidenceLedger](../../../research/rea-20261015/upstream/src/application/investigation/EvidenceLedger.ts)及[UnknownEvidence](../../../research/rea-20261015/upstream/src/application/investigation/UnknownEvidence.ts) | 冲突拒绝、import 与未知修订；没有执行这些代码。 |

## 许可与历史

REA 发布快照的 [LICENSE](../../../research/rea-20261015/upstream/LICENSE) 为 MIT，`Copyright (c) 2026 morluto`；技能根 [LICENSE](../LICENSE) 保留原文。[THIRD_PARTY_NOTICES.md](../../../research/rea-20261015/upstream/THIRD_PARTY_NOTICES.md) 原件随知识集保存。官方包保持原压缩字节，不剥离包内许可证。

MIT 不重新许可可选引擎、native binaries 或商业工具。后续实际安装/分发引擎需按对应组件许可处理。中文摘要和旧原创 Python 合成练习不是官方 Evidence schema 或工具实现。

2026-10-13 的 main `18d56f5321c3c5d5be40c19bcb0a0f2b25c2d459` 和 npm 6.4.0 核验记录保留在 [旧研究快照](../../../research/rea-20261013/metadata.json)。它们是历史事实，不能代替本次 6.5.0 基线；[旧离线练习](offline-lab.md)仍明确标注其教学合同与历史来源。
