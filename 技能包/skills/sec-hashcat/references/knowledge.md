# hashcat 知识与判断规则

## 核心概念

- hash mode 是算法/格式，不由摘要长度单独确定。
- 候选空间和单位成本决定预算；慢 KDF 与快哈希性能不能横向照搬。
- potfile 保存已恢复结果；日志、输出和会话可能间接包含秘密。
- 受支持桥接/插件是执行代码，不能把未知脚本作为无害词典。

## 决策规则

- 先用模式信息与格式示例核对；不为识别而直接开启恢复。
- 只读环境检查用帮助、版本和 backend-info，不以 benchmark 代替读取。
- 报告尝试覆盖范围和退出原因，区别成功、耗尽、取消与错误。

## 本地上游地图

- [README.md](https://github.com/hashcat/hashcat/blob/1d25df16cc46d67a2a8207ac285338bced263150/README.md)
- [docs/hashcat-help.md](https://github.com/hashcat/hashcat/blob/1d25df16cc46d67a2a8207ac285338bced263150/docs/hashcat-help.md)
- [docs/hashcat-example-hashes.md](https://github.com/hashcat/hashcat/blob/1d25df16cc46d67a2a8207ac285338bced263150/docs/hashcat-example-hashes.md)
- [docs/hashcat-plugin-development-guide.md](https://github.com/hashcat/hashcat/blob/1d25df16cc46d67a2a8207ac285338bced263150/docs/hashcat-plugin-development-guide.md)
- [docs/hashcat-assimilation-bridge.md](https://github.com/hashcat/hashcat/blob/1d25df16cc46d67a2a8207ac285338bced263150/docs/hashcat-assimilation-bridge.md)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件仍可通过 scripts/read_upstream.py 从本技能 upstream 归档按路径读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

