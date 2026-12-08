# Trivy 知识与判断规则

## 核心概念

- target 决定输入处理，scanner 决定检查类别，两个维度不能替代。
- 镜像 digest 比 tag 更适合复现；fs 与 image 的包元数据完整性不同。
- DB时间和忽略策略影响结果，报告必须随附。
- SBOM是组件清单，CVE命中是已知映射，不是利用证据。

## 决策规则

- 本地源码优先 fs/config，镜像检查用可复现 digest，不为方便盲拉 latest。
- 只需某类检查明确 --scanners，避免误以为运行一次覆盖所有能力。
- 无数据库/网络时报告覆盖不足，不把扫描错误或空结果当通过。

## 本地上游地图

- [README.md](https://github.com/aquasecurity/trivy/blob/3f664e55b7b3f636f29d82f38340fd899c96fedc/README.md)
- [pkg/commands/app.go](https://github.com/aquasecurity/trivy/blob/3f664e55b7b3f636f29d82f38340fd899c96fedc/pkg/commands/app.go)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件仍可通过 scripts/read_upstream.py 从本技能 upstream 归档按路径读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

