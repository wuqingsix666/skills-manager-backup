# RsaCtfTool 知识与判断规则

## 核心概念

- RSA 参数 n/e、p/q、d 与 CRT 参数各自有一致性关系，应校验而非只保存输出。
- 小 e 并不单独意味着弱；广播/无填充等具体条件决定方法。
- Fermat 适合接近因子，共享因子适合相关密钥，不能互换前提。
- 教材 RSA、OAEP/PKCS#1 封装和多素数 RSA 是不同适用范围。

## 决策规则

- 仅持公钥先查参数与数学条件，不盲选全算法运行。
- 本地研究默认不把材料提交到在线因子服务。
- 输出私钥/明文仅限任务所需，验证用合成案例和回代关系优先。

## 本地上游地图

- [README.md](https://github.com/RsaCtfTool/RsaCtfTool/blob/c107d86e6aa87f029ce77244debb895da20522d1/README.md)
- [pyproject.toml](https://github.com/RsaCtfTool/RsaCtfTool/blob/c107d86e6aa87f029ce77244debb895da20522d1/pyproject.toml)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件仍可通过 scripts/read_upstream.py 从本技能 upstream 归档按路径读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

