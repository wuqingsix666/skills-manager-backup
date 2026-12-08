# Trail of Bits Skills：核心知识与原始资料地图

- `README.md:59-80`：代码审计入口。`audit-context-building` 建立语义背景；`differential-review` 看变更；`fp-check` 做候选反证；`variant-analysis` 找类似问题。
- `plugins/static-analysis/`：CodeQL、Semgrep 与 SARIF 分支；先确认语言、编译需求及数据库是否完整。
- `plugins/testing-handbook-skills/`：模糊测试、sanitizer、覆盖率；覆盖率高不等于安全属性已经证明。
- `plugins/constant-time-analysis/` 与 `plugins/zeroize-audit/`：编译行为可能改变时间侧信道与敏感数据清除效果，必须结合目标编译器和优化设置。
- `plugins/post-patch-validation/`：检查遗漏变体、回归及可复现失败；`spec-to-code-compliance` 将规格约束与代码对应。
- `plugins/trailmark/`：代码图与审计切片；图中可达性和污点传播不是同一证明。
- `plugins/dwarf-expert/`、`plugins/yara-authoring/`、`plugins/firebase-apk-scanner/`：分别用于调试信息、检测规则和 Firebase APK 配置专题。
- 完整 marketplace 与插件树保留在归档中；通过索引定位后按需阅读，不扁平合并全部 SKILL.md。

## 继续查阅

完整固定提交源码和可读资料路径见 [上游文件索引](upstream-index.md)，来源与校验见 [provenance](../upstream/provenance.json)。离线列举、检索、读取与导出方法统一见 [工具调用说明](tool-calls.md)。外部链接、子模块或发行附件若未入档，只有指针，不能视为已镜像。
