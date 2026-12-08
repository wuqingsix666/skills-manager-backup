# ImHex 知识与判断规则

## 核心概念

- offset/length/endianness 是结构结论的基础；标注 file offset 与虚拟地址区别。
- pattern 的条件、数组长度和指针需受文件边界约束，错误字段会连锁错位。
- Data Information 与 entropy 是线索，格式结论需签名和结构校验。
- Data processor 改变显示输入，原始文件和显示结果必须区分。

## 决策规则

- 已知格式先验证 pattern；未知格式先观察再建模。
- 同一字段至少在多个样本上验证，避免把偶然字节当常量。
- 仅阅读时不要自动保存补丁或使用 content updater 下载未审阅扩展。

## 本地上游地图

- [README.md](https://github.com/WerWolv/ImHex/blob/34483cb90527cd71c92049ef3b1b2cc27936a1d4/README.md)
- [PLUGINS.md](https://github.com/WerWolv/ImHex/blob/34483cb90527cd71c92049ef3b1b2cc27936a1d4/PLUGINS.md)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件仍可通过 scripts/read_upstream.py 从本技能 upstream 归档按路径读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

