# Binwalk 知识与判断规则

## 核心概念

- 绝对文件 offset 与被提取子文件的相对 offset 要分别记录。
- signature match 不等于有效完整文件，须检查大小与格式一致性。
- carve 保存字节范围，extract 可能解码格式；两者不等价。
- 熵图提示数据特性，不独立识别加密算法。

## 决策规则

- 先不提取扫描，再决定哪些命中值得提取。
- 只需类型列表时使用 --list；只需机器结果时用 --log 而不是截图解析。
- --entropy 与 --extract 在该快照声明冲突，应分别运行。

## 本地上游地图

- [README.md](https://github.com/ReFirmLabs/binwalk/blob/26713972e3f9f52dc37d4a421c4554b0bd9e82ef/README.md)
- [src/cliparser.rs](https://github.com/ReFirmLabs/binwalk/blob/26713972e3f9f52dc37d4a421c4554b0bd9e82ef/src/cliparser.rs)
- [src/main.rs](https://github.com/ReFirmLabs/binwalk/blob/26713972e3f9f52dc37d4a421c4554b0bd9e82ef/src/main.rs)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件可通过本技能 [read_upstream.py](../scripts/read_upstream.py)，按项目 [knowledge-archives.json](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/catalog/knowledge-archives.json) 白名单从原 E 盘固定归档读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

