# radare2 知识与判断规则

## 核心概念

- flags 与符号用于地址命名；seek 决定当前分析位置。
- 函数分析和反汇编不是同一过程，数据区域也可能被误解释为指令。
- 命令 j 后缀常表示 JSON，但须查该命令是否支持；cmdj 解析 JSON 不是任意字符串转 JSON。
- 基础 r2、r2pipe 和反编译插件有不同依赖/许可证与版本。

## 决策规则

- 先用 rabin2 取事实，再按需求开启 r2 深度分析。
- 批处理使用 JSON，避免脆弱解析彩色终端输出。
- 只读需求排除 -w/-d 与 oo+/w；分析过程改变内存状态但不应修改输入文件。

## 本地上游地图

- [README.md](https://github.com/radareorg/radare2/blob/c75d8ade429ac3999a59681a0d7989cf56c88a96/README.md)
- [USAGE.md](https://github.com/radareorg/radare2/blob/c75d8ade429ac3999a59681a0d7989cf56c88a96/USAGE.md)
- [INSTALL.md](https://github.com/radareorg/radare2/blob/c75d8ade429ac3999a59681a0d7989cf56c88a96/INSTALL.md)
- [DEVELOPERS.md](https://github.com/radareorg/radare2/blob/c75d8ade429ac3999a59681a0d7989cf56c88a96/DEVELOPERS.md)

先在 [upstream-index.md](upstream-index.md) 检查提取文件与归档范围。未被提取到 references/upstream 的源文件仍可通过 scripts/read_upstream.py 从本技能 upstream 归档按路径读取；子模块或外链内容未必包含在归档中。调用原始参数与版本差异见 [tool-calls.md](tool-calls.md)。

## 交付质量

保留输入标识、工具版本、参数/界面步骤、实际观察和未确认事项。将工具报错、未匹配/未找到结果与成功证据区分；仅阅读文档不能报告分析工具已运行。

