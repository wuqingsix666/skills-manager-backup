# CyberChef 知识与判断规则

## 核心概念

- Recipe 顺序决定字节流解释，From Hex 后的输出可能是 bytes 而非 UTF-8 文本。
- 断点和单步能定位哪一步产生错误，优于一次尝试大量操作。
- Base64/hex 是编码，哈希通常不可逆；加密需算法/模式/密钥/IV 等条件。
- Magic 输出是候选解释，必须用业务或格式约束复核。

## 决策规则

- 已知格式直接选 operation；只有未知编码才考虑 Magic。
- 加密问题先确认参数完整性，不把乱码解读成“破解失败可继续暴力试”。
- 分享 recipe 时移除真实输入、密钥与令牌，保留合成样例。

## 本地上游地图

- [README.md](https://github.com/gchq/CyberChef/blob/609951ac13967da6d497e0600c922f56bfd0b7af/README.md)
- [SECURITY.md](https://github.com/gchq/CyberChef/blob/609951ac13967da6d497e0600c922f56bfd0b7af/SECURITY.md)
- [package.json](https://github.com/gchq/CyberChef/blob/609951ac13967da6d497e0600c922f56bfd0b7af/package.json)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件可通过本技能 [read_upstream.py](../scripts/read_upstream.py)，按项目 [knowledge-archives.json](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/catalog/knowledge-archives.json) 白名单从原 E 盘固定归档读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

