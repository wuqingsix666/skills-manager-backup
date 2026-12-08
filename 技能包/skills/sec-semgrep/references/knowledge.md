# Semgrep 知识与判断规则

## 核心概念

- pattern/metavariable 描述结构；taint 模式的源、汇和净化器决定流路径。
- 规则命中不独立证明漏洞可利用；缺失命中不证明无漏洞。
- 本地规则、Registry规则、Pro引擎与平台扫描要分开记录。
- MCP local code_files 是绝对路径，remote code_files 是 path/content；传输选择决定数据出境。

## 决策规则

- 问题可局部表达时写最小规则；需跨文件证据时补人工调用链或有明确能力的引擎。
- 规则先做正负例和真实上下文复核，再作为 CI 阻断。
- 本地读取需求用本地配置与 --metrics=off，不主动切换登录/云模式。

## 本地上游地图

- [README.md](https://github.com/semgrep/semgrep/blob/38a67a7eaf724fc266bf96e5705742bff8589775/README.md)
- [cli/src/semgrep/mcp/README.md](https://github.com/semgrep/semgrep/blob/38a67a7eaf724fc266bf96e5705742bff8589775/cli/src/semgrep/mcp/README.md)
- [cli/src/semgrep/mcp/server.py](https://github.com/semgrep/semgrep/blob/38a67a7eaf724fc266bf96e5705742bff8589775/cli/src/semgrep/mcp/server.py)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件仍可通过 scripts/read_upstream.py 从本技能 upstream 归档按路径读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

