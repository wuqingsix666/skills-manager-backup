# Ghidra 知识与判断规则

## 核心概念

- Language ID / compiler spec 决定反汇编与调用约定；裸文件尤其要锁定。
- 地址必须同时标明基址、RVA/VA 和对应模块，避免 ASLR 混淆。
- Decompiler 的类型传播与函数边界依赖分析数据库；冲突时回到指令证据。
- Headless -import 创建/导入数据；-process 处理工程内程序；-preScript/-postScript 决定脚本时序。

## 决策规则

- 只需查看单个样本逻辑时用 GUI；同构样本批量提取才用 headless。
- 错误伪代码先检查架构、边界、调用约定和类型，再考虑换反编译选项。
- 无法确认的间接调用保留候选与条件，不补写看似完整的源码。

## 本地上游地图

- [README.md](https://github.com/NationalSecurityAgency/ghidra/blob/c7bc89dd29ee7f56b753b29a8bbabcb36ad3cae7/README.md)
- [GhidraDocs/GettingStarted.md](https://github.com/NationalSecurityAgency/ghidra/blob/c7bc89dd29ee7f56b753b29a8bbabcb36ad3cae7/GhidraDocs/GettingStarted.md)
- [Ghidra/Features/Base/src/main/help/help/topics/HeadlessAnalyzer/HeadlessAnalyzer.htm](https://github.com/NationalSecurityAgency/ghidra/blob/c7bc89dd29ee7f56b753b29a8bbabcb36ad3cae7/Ghidra/Features/Base/src/main/help/help/topics/HeadlessAnalyzer/HeadlessAnalyzer.htm)
- [Ghidra/Features/PyGhidra/README.md](https://github.com/NationalSecurityAgency/ghidra/blob/c7bc89dd29ee7f56b753b29a8bbabcb36ad3cae7/Ghidra/Features/PyGhidra/README.md)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件可通过本技能 [read_upstream.py](../scripts/read_upstream.py)，按项目 [knowledge-archives.json](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/catalog/knowledge-archives.json) 白名单从原 E 盘固定归档读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

