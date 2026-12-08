# John the Ripper 知识与判断规则

## 核心概念

- format 决定验证算法和记录解析；容器提取格式与原始容器不同。
- single、wordlist、incremental、external 等模式是候选生成策略，不是加密算法。
- --status 读取会话状态，--restore 恢复计算，不能混用。
- jumbo 文档与实际编译 formats 列表必须同时核对。

## 决策规则

- 只做选型/读取使用 --list，不以运行真实哈希验证安装。
- 提取器输出保留工具版本和原文件关系，不公开无关敏感字段。
- 错误模式和损坏记录先修正数据，不用扩大候选空间掩盖输入问题。

## 本地上游地图

- [README.md](https://github.com/openwall/john/blob/302f527093210d46b8d0de5c75245765f17d4806/README.md)
- [doc/OPTIONS](https://github.com/openwall/john/blob/302f527093210d46b8d0de5c75245765f17d4806/doc/OPTIONS)
- [doc/MODES](https://github.com/openwall/john/blob/302f527093210d46b8d0de5c75245765f17d4806/doc/MODES)
- [doc/RULES](https://github.com/openwall/john/blob/302f527093210d46b8d0de5c75245765f17d4806/doc/RULES)
- [doc/CONFIG](https://github.com/openwall/john/blob/302f527093210d46b8d0de5c75245765f17d4806/doc/CONFIG)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件仍可通过 scripts/read_upstream.py 从本技能 upstream 归档按路径读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

