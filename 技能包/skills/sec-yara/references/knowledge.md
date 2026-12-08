# YARA 知识与判断规则

## 核心概念

- strings描述特征，condition决定组合；一条常见字符串不足以支撑家族结论。
- ASCII/wide/nocase/regex/hex的语义影响字节匹配与开销。
- namespace避免规则名冲突，tag用于筛选；metadata不是检测条件。
- YARA 3.9+须用-C显式加载编译规则；不可信编译规则有执行风险。

## 决策规则

- 从可信源码规则开始，不把未知编译规则当纯数据。
- 正样本命中和负样本不命中都要检查，尤其短串和宽松通配。
- 文件扫描优先；仅在任务明确时扩展到进程内存或递归目录。

## 本地上游地图

- [README.md](https://github.com/VirusTotal/yara/blob/5e8a8ea41f73e4e24ec91382b7e6a697097b48aa/README.md)
- [docs/commandline.rst](https://github.com/VirusTotal/yara/blob/5e8a8ea41f73e4e24ec91382b7e6a697097b48aa/docs/commandline.rst)
- [cli/yara.c](https://github.com/VirusTotal/yara/blob/5e8a8ea41f73e4e24ec91382b7e6a697097b48aa/cli/yara.c)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件可通过本技能 [read_upstream.py](../scripts/read_upstream.py)，按项目 [knowledge-archives.json](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/catalog/knowledge-archives.json) 白名单从原 E 盘固定归档读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

